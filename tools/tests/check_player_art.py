#!/usr/bin/env python3
"""The character in every picture of the player (2026-12-26, src/player_art.asm), on the ROM bytes. System python.

  * every hook site: the base ROM has the bytes the hook replaces, the shipping ROM the call to its routine, the control
    build (-DCM_NO_PLAYERART) the base bytes again
  * the control differs from the shipping ROM only at the sites, in the three stub areas and in the art banks
  * all 113 offered characters have a row, everyone else none; read through the ROM's own table, each row's back picture
    and portrait unpack to the committed art, its colours are the art's, and its hair masks are the ones its walking
    sheet gives; the walking sheet too is read through the ROM's table
  * the arm masks are the ones the base ROM's frames give
usage: check_player_art.py [rom] [--tamper site|row|colour|mask|arm|back|front|stray]   (a tamper must FAIL)
"""
import json
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "tools/character_mode")]
import build_player_art as P  # noqa: E402
import gblz  # noqa: E402

BASE, SHIP, CTL = P.BASE, ROOT / "build/prism_cm.gbc", ROOT / "build/prism_cm_noplayerart.gbc"
OFFERED = 113
CALL = lambda s: lambda S: "cd" + struct.pack("<H", S[s][1]).hex()
FAR = lambda s, b=None: lambda S: "cf" + bytes((S[b or s][0],)).hex() + struct.pack("<H", S[s][1]).hex()
# (bank, addr, base bytes, new bytes, what)
SITES = [
    (0x05, 0x42F2, "cd250d", CALL("CM_LoadSheetStub"), "sprite loader: unpack a sheet; bike / surf then get the character's head"),
    (0x14, 0x4FF7, "fad7df", CALL("CM_FishHome"), "fishing sheet: ld a,[wOutfit]"),
    (0x2C, 0x5710, "fad7df", CALL("CM_LiftHome"), "field-move pose: ld a,[wOutfit]"),
    (0x3C, 0x4B82, "fad7df", CALL("CM_BackHome"), "battle back picture: ld a,[wOutfit]"),
    (0x3C, 0x4B3B, "cd544b", CALL("CM_HOFHome"), "Hall of Fame front picture: call $4B54"),
    (0x3C, 0x4B46, "cd544b", CALL("CM_FrontHome"), "intro picture: call $4B54"),
    (0x09, 0x49F0, "cf3c624b", FAR("CM_CardPic"), "trainer card picture: farcall 3C:4B62"),
    (0x02, 0x4856, "cd6a48", CALL("CM_PalBack"), "battle palette: call $486A"),
    (0x02, 0x4760, "cd6a48", CALL("CM_PalBack"), "Hall of Fame palette: call $486A"),
    (0x02, 0x44C3, "cd6a48", CALL("CM_PalFront"), "trainer card palette: call $486A"),
    (0x02, 0x4797, "cdb148", CALL("CM_PalIntro"), "intro palette: call $48B1"),
    (0x02, 0x4231, "cd6a48", CALL("CM_PalIcon"), "map icon palette: call $486A"),
    (0x04, 0x54DD, "cf026e48", FAR("CM_PalNaming"), "naming screen icon palette: farcall 02:486E"),
    (0x02, 0x55DA, "1142d0", CALL("CM_OWSkin"), "overworld OBJ palette 0, skin: ld de,$D042"),
    (0x02, 0x55E5, "1144d0", CALL("CM_OWCloth"), "overworld OBJ palette 0, clothes: ld de,$D044"),
    (0x00, 0x22BC, "fad7df", CALL("CM_IconHome"), "GetPlayerIcon: ld a,[wOutfit]"),
]
STUBS = [(0x05, 0x7F80, 0x80), (0x02, 0x7F00, 0x100), (0x00, 0x3E00, 0x200)]
# the sprite hook of 2026-11-04 reads the player state differently in the control (src/ow_sprite.asm)
ALSO = [(0x05, 0x7F00, 0x80), (0x05, 0x4184, 3)] + [(b, 0x4000, 0x4000) for b in (0x7B, 0x7C, 0x7D, 0x7E)]


def off(b, a):
    return a if b == 0 else b * 0x4000 + a - 0x4000


def syms(path):
    S = {}
    for l in open(path):
        p = l.split(";")[0].split()
        if len(p) == 2 and ":" in p[0]:
            S[p[1]] = tuple(int(v, 16) for v in p[0].split(":"))
    return S


def row(rom, S, c):
    """a character's row, read the way PA_GetRow does"""
    n = rom[off(*S["PAIndex"]) + c]
    if n == 0xFF:
        return None
    r = rom[off(*S["PARows"]) + n * 19:][:19]
    b, a, fb, fa, *col, s = struct.unpack("<BHBH6HB", r)
    return dict(back=(b, a), front=(fb, fa), back_col=col[:2], front_col=col[2:4], icon=col[4:], set=s)


def sheet(rom, S, c):
    b, a, pal = struct.unpack("<BHB", rom[off(*S["OWArtTable"]) + 4 * c:][:4])
    return gblz.decompress(rom, off(b, a))[0], pal


def tampered(rom, S, kind):
    rom = bytearray(rom)
    o = {"site": off(0x3C, 0x4B83), "row": off(*S["PARows"]) + 19, "colour": off(*S["PARows"]) + 6, "mask": off(*S["PAMasks"]) + 1,
         "arm": off(*S["PAFishArms"]) + 5, "back": off(0x7C, 0x4000) + 3, "front": off(0x79, 0x4000) + 9, "stray": off(0x20, 0x5000)}[kind]
    rom[o] ^= 1 if kind != "row" else 0x03
    return bytes(rom)


def main():
    a = sys.argv[1:]
    t = a[a.index("--tamper") + 1] if "--tamper" in a else None
    a = [v for v in a if v not in ("--tamper", t)]
    base, ctl, rom, S = BASE.read_bytes(), CTL.read_bytes(), Path(a[0] if a else SHIP).read_bytes(), syms(str(SHIP)[:-4] + ".sym")
    if t:
        rom = tampered(rom, S, t)
    fails = 0

    def check(ok, msg):
        nonlocal fails
        print(("[PASS] " if ok else "[FAIL] ") + msg)
        fails += not ok

    for b, ad, old, new, what in SITES:
        o, n = off(b, ad), len(old) // 2
        check(base[o:o + n].hex() == old == ctl[o:o + n].hex() and rom[o:o + n].hex() == new(S), f"{b:02X}:{ad:04X} {what}: {old} -> {new(S)}")
    ok = set()
    for b, ad, n in STUBS + ALSO + [(b, ad, len(old) // 2) for b, ad, old, *_ in SITES]:
        ok.update(range(off(b, ad), off(b, ad) + n))
    stray = [i for i in range(len(rom)) if rom[i] != ctl[i] and i not in ok]
    check(not stray, f"the control build differs only at the sites, stubs and art banks (stray {[hex(i) for i in stray[:4]]})")
    man = {int(k): v for k, v in json.loads((ROOT / "art/overworld/manifest.json").read_text()).items()}
    rows = {c: row(rom, S, c) for c in range(P.NUM_CHARS)}
    have = {c for c, r in rows.items() if r}
    check(have == set(man) and len(have) == OFFERED, f"{len(have)} characters have a row (want {OFFERED}), exactly the offered ones")
    bad = {k: [] for k in ("walking sheet", "back picture", "portrait", "colours", "hair masks")}
    for c in sorted(have & set(man)):
        r, n = rows[c], man[c]["name"]
        walk, _ = sheet(rom, S, c)
        if walk != (ROOT / f"art/overworld/{c}.2bpp").read_bytes():
            bad["walking sheet"].append(n)
        for k, what, want in (("back", "back picture", (ROOT / f"art/player/{c}_back.2bpp").read_bytes()), ("front", "portrait", None)):
            try:
                got = gblz.decompress(rom, off(*r[k]))[0]
            except IndexError:
                got = b""
            if want is None:
                raw = (ROOT / f"art/portraits/{c}.2bpp").read_bytes()
                want = b"".join(raw[(y * 7 + x) * 16:][:16] for x in range(7) for y in range(7))
            if got != want:
                bad[what].append(n)
        pal = lambda f: list(struct.unpack("<4H", (ROOT / f).read_bytes())[1:3])
        if (r["back_col"], r["front_col"], r["icon"]) != (pal(f"art/player/{c}_back.pal"), pal(f"art/portraits/{c}.pal"), [P.SKIN, P.OBJ[man[c]["palette"]]]):
            bad["colours"].append(n)
        m = rom[off(*S["PAMasks"]) + 24 * r["set"]:][:24]
        if list(struct.unpack(">12H", m)) != P.hair_masks(P.grids((ROOT / f"art/overworld/{c}.2bpp").read_bytes())):
            bad["hair masks"].append(n)
    for k, v in bad.items():
        check(not v, f"{k}: {OFFERED - len(v)} of {OFFERED} right {v[:5]}")
    for lab, addr, size, where, down in (("PAFishArms", P.FISH, 0x180, P.fish_arm, 0), ("PALiftArms", P.LIFT, 0x80, P.lift_arm, 1)):
        want = [v for f in P.arm_masks(P.outfits(base, addr, size), where, down) for v in f]
        got = list(struct.unpack(f">{len(want)}H", rom[off(*S[lab]):][:2 * len(want)]))
        check(got == want and any(want), f"{lab}: {len(want)} rows as the base ROM's own frames give them")
    print("RESULT:", "FAIL" if fails else "ALL PASS", f"({fails} failed)")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
