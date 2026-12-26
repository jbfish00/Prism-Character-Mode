#!/usr/bin/env python3
"""The player pictures Prism draws outside walking (2026-12-26): battle back pictures, their colours, and what
src/player_art.asm needs to put a character's head on Prism's bike, surf, fishing and field-move frames.

in   sprites/donors/cm2026_back/<key>.png  48x48, 4 colours (white, two own colours, black); artists in sources.json
     art/overworld/<id>.2bpp, manifest     the walking sheets (build_ow_sprites.py)
     art/portraits/<id>.pal, portraits.asm the picker portraits (build_portraits.py): trainer card, Hall of Fame, intro
     the base ROM                          Prism's own frames, for the masks of the raised arms
out  art/player/<id>_back.2bpp / .lz / .pal, art/player/manifest.json, tools/character_mode/player_art.asm
Run after build_ow_sprites.py and build_portraits.py."""
import json
import re
import struct
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
sys.path.insert(0, str(REPO / "tools"))
import gblz  # noqa: E402

OUT = REPO / "art/player"
SRC = REPO / "sprites/donors/cm2026_back"
ASM = HERE / "player_art.asm"
BASE = REPO / "rom/Pokemon Prism (v0.95 build 254 Hotfix 5).gbc"
NUM_CHARS = 152
PACK = [(0x7C, 0x4000, 0x8000), (0x7D, 0x4000, 0x8000), (0x7B, 0x7000, 0x8000), (0x7E, 0x7C00, 0x8000)]
CODE_END = 0x5A00            # bank $7E: src/player_art.asm + the tables end below this (asserted by rgblink's fixed sections)
FISH, LIFT = 0x5BB2, 0x6F72  # bank $28: 12 outfits, 0x180 / 0x80 bytes each
VIEW = (0, 1, 2, 0, 1, 2)
SKIN = 31 | 19 << 5 | 10 << 10            # Prism's day OBJ palettes 1..7: colour 1, and colour 2 per palette
OBJ = {k: r | g << 5 | b << 10 for k, (r, g, b) in dict(blue=(10, 9, 31), green=(7, 23, 3), brown=(15, 10, 3), red=(31, 7, 0),
                                                       silver=(14, 14, 10), yellow=(31, 28, 0), purple=(26, 0, 26)).items()}


def icon_colours(e):
    """colours 1 and 2 of the walking sheet: the character's own (palette "own"), else Prism's NPC palette"""
    return tuple(r | g << 5 | b << 10 for r, g, b in e["colours"]) if e["palette"] == "own" else (SKIN, OBJ[e["palette"]])


def key(n):
    return n.lower().replace(" ", "_").replace(".", "").replace("'", "")


def grids(raw):
    """2x2-tile frames -> 16x16 lists of 0..3"""
    out = []
    for f in range(len(raw) // 64):
        g = [[0] * 16 for _ in range(16)]
        for t in range(4):
            for y in range(8):
                a, b = raw[f * 64 + t * 16 + 2 * y], raw[f * 64 + t * 16 + 2 * y + 1]
                for x in range(8):
                    g[t // 2 * 8 + y][t % 2 * 8 + x] = (a >> (7 - x) & 1) | (b >> (7 - x) & 1) << 1
        out.append(g)
    return out


def raw2bpp(frames):
    o = bytearray()
    for g in frames:
        for t in range(4):
            for y in range(8):
                r = g[t // 2 * 8 + y][t % 2 * 8:t % 2 * 8 + 8]
                o += bytes((sum((v & 1) << (7 - i) for i, v in enumerate(r)), sum((v >> 1) << (7 - i) for i, v in enumerate(r))))
    return bytes(o)


def hair_masks(walk):
    """3 views x rows 9..12 x 16 bits: which pixels of the standing frame lie over the body (the chin row of the
    front view, and hair hanging below the head)."""
    out = []
    for v in range(3):
        h, rows = walk[v], [set() for _ in range(13)]
        first = 10 if v == 0 else 9
        if v == 0:
            rows[9] = set(range(16))
        if v == 1:
            for y in range(first, 13):
                if sum(h[y][x] == 2 for x in range(4, 12)) >= 5 and h[y - 1][7] == 2:
                    rows[y] = {x for x in range(16) if h[y][x]}
                else:
                    break
        else:
            for side in ((range(0, 4), range(12, 16)) if v == 0 else (range(9, 16),)):
                for y in range(first, 13):
                    r = [x for x in side if h[y][x] == 2]
                    if len(r) >= (1 if v == 0 else 2) and any(h[y - 1][x] == 2 for x in r):
                        rows[y] |= {x for x in side if h[y][x] in (2, 3)}
                    else:
                        break
        out += [sum(1 << (15 - x) for x in rows[y]) for y in range(9, 13)]
    return out


def outfits(rom, addr, size):
    return [grids(rom[0x28 * 0x4000 + addr - 0x4000 + i * size:][:size]) for i in range(12)]


def arm_masks(sets, where, down):
    """per frame, rows 0..12: pixels of outfit 0 that at least 9 of the 12 outfits share, in the arm area.
    Rows count on the character's side (frame row - down)."""
    out = []
    for f in range(len(sets[0])):
        m = [0] * 13
        for y in range(16):
            for x in range(16):
                v, n = Counter(o[f][y][x] for o in sets).most_common(1)[0]
                if where(f, x, y) and v and n >= 9 and sets[0][f][y][x] == v and 0 <= y - down < 13:
                    m[y - down] |= 1 << (15 - x)
        out.append(m)
    return out


def fish_arm(f, x, y):
    if y >= 12:
        return False
    if f < 2:
        return (x <= 3 or x >= 12) and y >= 2 or y < 2 and 6 <= x <= 9
    return 6 <= x <= 9 and y <= 8 if f == 2 else f == 5 and x <= 2 and y >= 7


def lift_arm(f, x, y):
    return 4 <= y < 12 and (x <= (3 if f else 1) or x >= 13)


def compose(template, walk, masks, prog, arms=None):
    """what src/player_art.asm must produce. prog = (view, left, down, hair) per frame; masks = hair_masks(walk)."""
    out = []
    for f, (v, left, down, hair) in enumerate(prog):
        g = [r[:] for r in template[f]]
        if down:
            g[0] = [0] * 16
        for y in range(13):
            m = 0xFFFF if y < 9 else masks[v * 4 + y - 9]
            if y >= 9 and not hair:
                m = 0xFFFF if v == 0 and y == 9 else 0
            src = walk[v][y][:]
            if left:
                src = src[1:] + [0]
                m = (m << 1 | m & 1) & 0xFFFF
            if arms:
                m &= ~arms[f][y]
            for x in range(16):
                if m >> (15 - x) & 1:
                    g[y + down][x] = src[x]
        out.append(g)
    return out


BIKE = [(v, 0, 0, 1) for v in VIEW]
SURF = [(v, v == 2, f > 2, 1) for f, v in enumerate(VIEW)]
FISHP = [(v, 0, 0, f != 2) for f, v in enumerate(VIEW)]
LIFTP = [(0, 0, 1, 0)] * 2


def back_png(png):
    from PIL import Image
    im = Image.open(png)
    assert im.mode == "P" and im.size == (48, 48), png
    px, p = list(im.getdata()), im.getpalette()[:12]
    assert max(px) <= 3 and min(p[:3]) >= 248 and max(p[9:]) == 0, png
    raw = bytearray()
    for tx in range(6):                 # column-major
        for ty in range(6):
            for y in range(8):
                r = px[(ty * 8 + y) * 48 + tx * 8:][:8]
                raw += bytes((sum((v & 1) << (7 - i) for i, v in enumerate(r)), sum((v >> 1) << (7 - i) for i, v in enumerate(r))))
    return bytes(raw), [(p[i] >> 3) | (p[i + 1] >> 3) << 5 | (p[i + 2] >> 3) << 10 for i in (3, 6)]


def main():
    man = {int(k): v for k, v in json.loads((REPO / "art/overworld/manifest.json").read_text()).items()}
    por = {int(k) for k in json.loads((REPO / "art/portraits/manifest.json").read_text())}
    src = json.loads((SRC / "sources.json").read_text())
    ptr = [tuple(int(v, 16) for v in m) for m in re.findall(
        r"\tdb \$(\w\w)\n\tdw \$(\w{4})\n\tdb 0\n", (HERE / "portraits.asm").read_text().split("PortraitPals::")[0])]
    assert len(ptr) == NUM_CHARS, len(ptr)
    ids = sorted(man)
    assert set(ids) == por == {c for c in ids if man[c]["name"] in src}, "a character lacks its sheet, portrait or back picture"
    OUT.mkdir(parents=True, exist_ok=True)
    rom = BASE.read_bytes()
    cur, rows, sets, blobs, out = [list(p) for p in PACK], [], [], [], {}
    for c in ids:
        raw, col = back_png(SRC / src[man[c]["name"]]["file"])
        lz = gblz.compress(raw)
        assert gblz.decompress(lz)[0] == raw
        (OUT / f"{c}_back.2bpp").write_bytes(raw)
        (OUT / f"{c}_back.lz").write_bytes(lz)
        (OUT / f"{c}_back.pal").write_bytes(struct.pack("<4H", 0x7FFF, *col, 0))
        for p in cur:
            if p[1] + len(lz) <= p[2]:
                b, a = p[0], p[1]
                p[1] += len(lz)
                break
        else:
            raise SystemExit("out of room for back pictures")
        blobs.append((b, a, c))
        m = hair_masks(grids((REPO / f"art/overworld/{c}.2bpp").read_bytes()))
        if m not in sets:
            sets.append(m)
        front = struct.unpack("<4H", (REPO / f"art/portraits/{c}.pal").read_bytes())[1:3]
        assert ptr[c][0], c
        rows.append((c, b, a, *ptr[c], col, front, sets.index(m)))
        out[c] = dict(name=man[c]["name"], back=src[man[c]["name"]]["file"], mask_set=sets.index(m))
    fish = arm_masks(outfits(rom, FISH, 0x180), fish_arm, 0)
    lift = arm_masks(outfits(rom, LIFT, 0x80), lift_arm, 1)
    big = lambda v: "$%02X, $%02X" % (v >> 8, v & 255)
    L = ["; generated by tools/character_mode/build_player_art.py -- do not edit",
         "; row = back dba, front dba, back 2 x RGB555, front 2 x RGB555, icon 2 x RGB555 (day), mask set", "PAIndex::"]
    ix = [ids.index(c) if c in man else 0xFF for c in range(NUM_CHARS)]
    L += ["\tdb " + ", ".join("$%02X" % v for v in ix[i:i + 16]) for i in range(0, NUM_CHARS, 16)]
    L.append("PARows::")
    for c, b, a, pb, pa, col, front, s in rows:
        L += ["\tdb $%02X" % b, "\tdw $%04X" % a, "\tdb $%02X" % pb, "\tdw $%04X" % pa,
              "\tdw $%04X, $%04X, $%04X, $%04X" % (*col, *front), "\tdw $%04X, $%04X" % icon_colours(man[c]), "\tdb %d ; %s" % (s, man[c]["name"])]
    L.append("PAMasks:: ; per set: front, back, side; rows 9-12")
    L += ["\tdb " + ", ".join(big(v) for v in m) for m in sets]
    for lab, t in (("PAFishArms", fish), ("PALiftArms", lift)):
        L.append(lab + ":: ; per frame, rows 0-12")
        L += ["\tdb " + ", ".join(big(v) for v in m) for m in t]
    L.append("PATablesEnd::\n\tASSERT PATablesEnd <= $%04X" % CODE_END)
    for n, (b, a, c) in enumerate(blobs):
        L.append('SECTION "PABack%d", ROMX[$%04X], BANK[$%02X]' % (n, a, b))
        L.append('\tINCBIN "art/player/%d_back.lz" ; %s' % (c, man[c]["name"]))
    ASM.write_text("\n".join(L) + "\n")
    (OUT / "manifest.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    print("back pictures %d, %d mask sets, free after packing: %s" % (len(rows), len(sets), {hex(p[0]): p[2] - p[1] for p in cur}))


if __name__ == "__main__":
    main()
