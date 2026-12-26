#!/usr/bin/env python3
"""Static check of Solo Mode on the compiled ROMs (2026-12-06, src/solo.asm, tools/solo_dex.py).

  1. the CM_NO_SOLO build (build/prism_cm_nosolo.gbc, every post-link step applied) is the previous release byte for byte
     (PREV_RELEASE, the sha1 of build/prism_cm.gbc before Solo Mode)
  2. build/prism_cm.gbc differs from it ONLY in the two StartBattle hooks (0F:5A91, 0F:5A9D), the Solo gifts hooks
     (3F:40D9 NPCTrade, 30:7A97 Day-Care egg; 2026-12-08) and banks 118 / 119
  3. both hooks are `rst $08` into CMS_BeginHook / CMS_EndHook with the displaced bytes pinned from the BASE ROM
  4. CMS_NatTable and CMS_Family read back from the ROM equal the generator's tables, and the numbers are re-derived
     independently here from the ROM's own species names; every evolution edge of the ROM stays inside one family
  5. the picker's strings and the row label are in the ROM
--tamper N (1..5) breaks one thing and the check must FAIL.
"""
import hashlib, json, re, struct, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools")); sys.path.insert(0, str(ROOT / "tools/character_mode"))
import solo_dex  # noqa: E402
import emit_mart_evo as em  # noqa: E402

PREV_RELEASE = "47b0b1340cbfb40663f71b0be6bfe6824e7a334f"  # 2026-12-26 own colours + Steven, Lt. Surge (was 5301344e); 2026-12-26 player art (was 68ee8193; 2026-12-23 art, before that be974e5c) = release 95aa2b66 with the base Flail / Reversal bands (6 bytes, 2026-12-21)
BASE = ROOT / "rom/Pokemon Prism (v0.95 build 254 Hotfix 5).gbc"
BUILT = ROOT / "build/prism_cm.gbc"
CTL = ROOT / "build/prism_cm_nosolo.gbc"
SYM = ROOT / "build/prism_cm.sym"
HOOKS = [(0x0F, 0x5A91, "cd744c0e00", 5), (0x0F, 0x5A9D, "21bbcfcb86cdba6c", 8),
         (0x3F, 0x40D9, "cdbe053e03", 5), (0x30, 0x7A97, "cd8e7b21f5de", 6)]   # + Solo gifts tier (2026-12-08): NPCTrade, Day-Care egg
fails = 0


def check(ok, msg):
    global fails
    print(("[PASS] " if ok else "[FAIL] ") + msg)
    fails += (not ok)


def off(bank, addr):
    return bank * 0x4000 + addr - 0x4000


def syms():
    d = {}
    for line in open(SYM):
        p = line.split(";")[0].split()
        if len(p) == 2 and ":" in p[0]:
            b, a = p[0].split(":")
            d[p[1]] = (int(b, 16), int(a, 16))
    return d


def main():
    tamper = 0
    if "--tamper" in sys.argv:
        tamper = int(sys.argv[sys.argv.index("--tamper") + 1])
    base = BASE.read_bytes()
    built = bytearray(BUILT.read_bytes())
    ctl = bytearray(CTL.read_bytes())
    sym = syms()
    if tamper == 1:
        ctl[off(0x20, 0x5000)] ^= 1                     # the control is no longer the release
    if tamper == 2:
        built[off(0x20, 0x5000)] ^= 1                   # a stray byte outside the Solo regions
    if tamper == 3:
        built[off(0x0F, 0x5A91)] = 0xCD                 # a hook turned back into a call
    if tamper == 4:
        a = off(*sym["CMS_Family"]) + 24                # Raichu's family number (species 26)
        built[a] ^= 1
    if tamper == 5:
        a = off(*sym["CMS_NatTable"]) + 2 * 24          # Pikachu's picker number
        built[a] ^= 1

    # 1. control = previous release
    sha = hashlib.sha1(ctl).hexdigest()
    check(sha == PREV_RELEASE, f"CM_NO_SOLO build is the previous release byte for byte ({sha[:8]})")
    check(len(base) == len(built) == len(ctl), "ROM sizes unchanged")
    # 2. the difference is confined
    allowed = [(off(b, a), n) for b, a, _, n in HOOKS] + [(118 * 0x4000, 0x4000), (119 * 0x4000, 0x4000)]
    ok = [False] * len(built)
    for o, n in allowed:
        for k in range(n):
            ok[o + k] = True
    stray = [i for i in range(len(built)) if built[i] != ctl[i] and not ok[i]]
    check(not stray, f"the Solo build differs from the control only at the hooks + banks 118/119 (stray bytes: {[hex(i) for i in stray[:4]]})")
    check(any(built[off(b, a):off(b, a) + n] != ctl[off(b, a):off(b, a) + n] for b, a, _, n in HOOKS), "...and the hooks really differ")
    # 3. hooks
    for (b, a, orig, n), tgt in zip(HOOKS, ("CMS_BeginHook", "CMS_EndHook")):
        o = off(b, a)
        check(base[o:o + n] == bytes.fromhex(orig), f"base bytes at {b:02X}:{a:04X} are {orig}")
        tb, ta = sym[tgt]
        want = bytes([0xCF, tb, ta & 0xFF, ta >> 8]) + b"\0" * (n - 4)
        check(bytes(built[o:o + n]) == want, f"{b:02X}:{a:04X} = rst $08 -> {tgt} ({tb:02X}:{ta:04X}) + nops")
        check(bytes(ctl[o:o + n]) == bytes.fromhex(orig), f"control keeps the original bytes at {b:02X}:{a:04X}")
    # 4. tables
    d = solo_dex.build()
    nb, na = sym["CMS_NatTable"]
    fb, fa = sym["CMS_Family"]
    nat = [struct.unpack_from("<H", built, off(nb, na) + 2 * i)[0] for i in range(255)]
    fam = [built[off(fb, fa) + i] for i in range(255)]
    check(nat == [d["num_of"].get(s, 0) for s in range(1, 256)], "CMS_NatTable in the ROM = the generator's numbers")
    check(fam == [d["fam"][s] for s in range(1, 256)], "CMS_Family in the ROM = the generator's families")
    # independent derivation of the numbers from the ROM's own name records (05:55E5, 10 bytes each)
    canon = json.loads((ROOT / "tools/character_mode/natdex_canon.json").read_text())
    byname = {solo_dex.norm(v): int(k) for k, v in canon.items()}
    def name(s):
        raw = base[off(5, 0x55E5) + 10 * (s - 1):off(5, 0x55E5) + 10 * s]
        out = ""
        for c in raw:
            if c == 0x50:
                break
            out += chr(65 + c - 0x80) if 0x80 <= c < 0x9A else chr(97 + c - 0xA0) if 0xA0 <= c < 0xBA else "-" if c == 0xE3 else chr(48 + c - 0xF6) if 0xF6 <= c <= 0xFF else "?"
        return out
    bad = []
    x = 0
    for s in range(1, 256):
        if s in (253, 255):
            if nat[s - 1]:
                bad.append((s, "egg/debug pickable"))
            continue
        k = solo_dex.norm(name(s))
        want = byname.get(k)
        if want is None:
            x += 1
            want = 1025 + x
        if nat[s - 1] != want:
            bad.append((s, name(s), nat[s - 1], want))
    check(not bad, f"every picker number matches the ROM's own species name (bad: {bad[:3]})")
    check(nat[25 - 1] == 25 and nat[6 - 1] == 6 and nat[138 - 1] == 1026 and nat[254 - 1] == 1030,
          "spot checks: Pikachu 25, Charizard 6, Varaneous X001 (1026), Libabeel X005 (1030)")
    edges, _ = em.evolutions(base)
    check(all(fam[s - 1] == fam[t - 1] for s, _, _, t in edges), f"all {len(edges)} evolution edges of the ROM stay inside one family")
    check(fam[133 - 1] == fam[241 - 1] == fam[195 - 1] and fam[25 - 1] == fam[26 - 1] and fam[25 - 1] != fam[4 - 1],
          "Eevee / Sylveon / Leafeon share a family, Pikachu / Raichu do, Pikachu and Charmander do not")
    check(len(set(nat) - {0}) == 253, "253 distinct pickable numbers")
    # 5. strings
    for label, text in solo_dex.STRINGS:
        b, a = sym[label]
        want = bytes(solo_dex.enc(text)) + b"\x50"
        check(bytes(built[off(b, a):off(b, a) + len(want)]) == want, f"string {label} = \"{text}\"")
    print("RESULT:", "FAIL" if fails else "ALL PASS", f"({fails} failed)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
