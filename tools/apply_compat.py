#!/usr/bin/env python3
"""Pokemon Legacy TM / HM / tutor compatibility + egg moves (user rulings 2026-11-28, 1 + 2) on linked Prism ROMs.
Add-only: a bit is only ever set, an egg move only ever appended. Runs after tools/apply_legacy.py (tools/build.sh).

usage: python3 -I tools/apply_compat.py ROM.gbc [ROM2.gbc ...]
       python3 -I tools/apply_compat.py --check BUILT CONTROL [--tamper KIND]
Rows: tools/character_mode/legacy_compat.json (= game_plans/legacy_balance_2026-11-26/LEGACY_COMPAT_MANIFEST.json "prism").
CONTROL = build/prism_cm_nocompat.gbc (the build before this step = the previous release byte for byte).

Tables (measured 2026-11-28 in the Prism 0.95 ROM; every run re-validates them):
- CanLearnTMHMMove (04:535C): `ld a,[$D108] / dec a / ld hl,$4A1E / ld bc,13 / rst $18 / ld a,$0B / ... call FarCopyBytes`,
  then the index of the move in TMHMMoves (04:53A4, 101 move ids, 0-terminated) is the bit number (CHECK_FLAG). So the
  per-species bits are 13 bytes at 0B:4A1E + 13 * (species - 1). A teachable row sets the bit of every slot of TMHMMoves
  that holds its move (TMs, HMs and Prism's tutor moves share the list); a move not in the list is not written (ruling 1).
- Egg moves: EggMovePointers 08:4100 (254 bank-local pointers, species - 1), $FF-terminated lists in bank 8. Readers: the
  daycare's GetEggMove (14:7A3D, a membership test) and the free relearner (src/free_tutors.asm RelearnerEggAppend: walks
  to the base species, appends until its list holds 32 moves). A changed species' list = its old list, then the adds (row
  order). The new lists need 528 B (distinct lists), more than bank 8's $FF tail (08:7E6B-08:8000, 405 B, $FF in the base
  ROM and the control: asserted), so ALL lists are repacked: identical lists share one copy, packed first into the old list
  block 08:42FC-08:441D (asserted to be exactly the bytes the 254 pointers reach, nothing else), then into the tail; every
  pointer is rewritten. Each species' list is unchanged or gains only its rows (asserted on the built ROM)."""
import json, struct, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROWS = ROOT / "tools/character_mode/legacy_compat.json"
TMHM_FN, TMHM_MOVES, NUM_SLOTS = 0x1135C, 0x113A4, 101
TMHM_TABLE, TMHM_SIZE = 0xB * 0x4000 + 0x0A1E, 13
EGG_BANK, EGG_PTRS, N_SPECIES = 8, 0x4100, 254
TAIL0, TAIL_END = 0x7E6B, 0x8000
OLD0, OLD_END = 0x42FC, 0x441D
FN_BYTES = bytes.fromhex("fa08d13d211e4a010d00df3e0b010d00")
EXPECT = dict(teach_set=119, teach_present=124, teach_untaught=29, egg_add=187, egg_present=8, egg_species=83)   # measured 2026-11-29


def eoff(local):
    return EGG_BANK * 0x4000 + local - 0x4000


def validate(rom):
    assert rom[TMHM_FN:TMHM_FN + len(FN_BYTES)] == FN_BYTES, "CanLearnTMHMMove: %s" % rom[TMHM_FN:TMHM_FN + 16].hex()
    assert rom[TMHM_FN + 0x20:TMHM_FN + 0x23] == bytes([0x21, TMHM_MOVES & 0xFF, (TMHM_MOVES - 0x10000 + 0x4000) >> 8]), "TMHMMoves pointer"
    lst = list(rom[TMHM_MOVES:TMHM_MOVES + NUM_SLOTS + 1])
    assert lst[-1] == 0 and 0 not in lst[:-1], "TMHMMoves is not %d moves" % NUM_SLOTS
    egg = bytes.fromhex("fa7bdf3d4f0600210041090" + "93e08cdff0b")
    assert rom[0x53A3E:0x53A3E + len(egg)] == egg, "GetEggMove (14:7A3E)"
    return lst[:-1]


def egg_ptr(rom, s):
    return struct.unpack_from("<H", rom, eoff(EGG_PTRS) + 2 * (s - 1))[0]


def egg_list(rom, p):
    o, out = eoff(p), []
    while rom[o] != 0xFF:
        out.append(rom[o]); o += 1
        assert o < eoff(TAIL_END), "egg list runs off bank 8"
    return out


def plan(rom):
    rows = json.loads(ROWS.read_text())
    tm = validate(rom)
    rep = dict(teach_set=0, teach_present=0, teach_untaught=0, egg_add=0, egg_present=0, egg_species=0)
    bits, untaught = [], {}
    for c in rows["teachable"]:
        assert 1 <= c["hack_id"] <= N_SPECIES and 0 < c["move_id"] < 256, c
        slots = [i for i, m in enumerate(tm) if m == c["move_id"]]
        if not slots:
            rep["teach_untaught"] += 1; untaught[c["move"]] = untaught.get(c["move"], 0) + 1
        for i in slots:
            o = TMHM_TABLE + TMHM_SIZE * (c["hack_id"] - 1) + i // 8
            if rom[o] >> (i % 8) & 1:
                rep["teach_present"] += 1
            else:
                bits.append((o, i % 8, c["hack_id"], i)); rep["teach_set"] += 1
    assert len(set((o, b) for o, b, _, _ in bits)) == len(bits), "a bit asked twice"
    rep["untaught_moves"] = sorted(untaught.items(), key=lambda kv: -kv[1])
    lists = {}
    for c in rows["egg"]:
        s = c["hack_id"]
        lst = lists.setdefault(s, egg_list(rom, egg_ptr(rom, s)))
        if c["move_id"] in lst:
            rep["egg_present"] += 1; continue
        lst.append(c["move_id"]); rep["egg_add"] += 1
    old = {s: egg_list(rom, egg_ptr(rom, s)) for s in range(1, N_SPECIES + 1)}
    reach = set()
    for s in old:
        p = egg_ptr(rom, s)
        assert OLD0 <= p < OLD_END, "species %d egg pointer %04X outside the old block" % (s, p)
        reach |= set(range(p, p + len(old[s]) + 1))
    assert reach == set(range(OLD0, OLD_END)), "old egg block %04X-%04X is not exactly the listed bytes" % (OLD0, OLD_END)
    lists = {s: l for s, l in lists.items() if l != old[s]}
    rep["egg_species"] = len(lists)
    rep["final"] = {s: lists.get(s, old[s]) for s in old}
    for k, v in EXPECT.items():
        if v is not None:
            assert rep[k] == v, "%s = %d, want %d" % (k, rep[k], v)
    return bits, lists, rep


def write(rom, bits, final):
    assert set(rom[eoff(TAIL0):eoff(TAIL_END)]) == {0xFF}, "bank 8 tail is not erased"
    regions, k, at, ends = [[OLD0, OLD_END], [TAIL0, TAIL_END]], 0, {}, []
    rom[eoff(OLD0):eoff(OLD_END)] = b"\xff" * (OLD_END - OLD0)
    for s in sorted(final):
        key = tuple(final[s])
        if key not in at:
            b = bytes(key) + b"\xff"
            while regions[k][0] + len(b) > regions[k][1]:
                k += 1
                assert k < len(regions), "egg lists do not fit bank 8"
            at[key] = regions[k][0]
            rom[eoff(at[key]):eoff(at[key]) + len(b)] = b
            regions[k][0] += len(b)
        struct.pack_into("<H", rom, eoff(EGG_PTRS) + 2 * (s - 1), at[key])
    for o, b, _, _ in bits:
        rom[o] |= 1 << b
    return regions


def apply(path):
    rom = bytearray(Path(path).read_bytes())
    base = (ROOT / "rom/Pokemon Prism (v0.95 build 254 Hotfix 5).gbc").read_bytes()
    assert set(base[eoff(TAIL0):eoff(TAIL_END)]) == {0xFF}, "bank 8 tail is not erased in the base ROM"
    bits, lists, rep = plan(rom)
    reg = write(rom, bits, rep["final"])
    Path(path).write_bytes(rom)
    print("%s: compat bits +%d (present %d, untaught %d rows), egg +%d (present %d) on %d species; free after: old block %d B, "
          "tail %d B" % (Path(path).name, rep["teach_set"], rep["teach_present"], rep["teach_untaught"], rep["egg_add"],
                         rep["egg_present"], rep["egg_species"], OLD_END - reg[0][0], TAIL_END - reg[1][0]))


def tamper(rom, kind, bits, lists):
    if kind == "tmbit":
        o, b, _, _ = bits[0]; rom[o] &= ~(1 << b) & 0xFF
    elif kind == "oldbit":
        o = next(o for o in range(TMHM_TABLE, TMHM_TABLE + TMHM_SIZE * N_SPECIES) if rom[o])
        rom[o] &= rom[o] - 1                       # clear its lowest set bit
    elif kind == "extrabit":
        want = {(o, b) for o, b, _, _ in bits}
        o, b = next((o, b) for o in range(TMHM_TABLE, TMHM_TABLE + TMHM_SIZE * N_SPECIES) for b in range(8)
                    if not rom[o] >> b & 1 and (o, b) not in want and (o - TMHM_TABLE) % TMHM_SIZE * 8 + b < NUM_SLOTS)
        rom[o] |= 1 << b
    elif kind == "eggptr":                         # a changed species pointed at another species' (unchanged) list
        s = sorted(lists)[0]; s2 = next(x for x in range(1, N_SPECIES + 1) if x not in lists and egg_list(rom, egg_ptr(rom, x)) != egg_list(rom, egg_ptr(rom, s)))
        struct.pack_into("<H", rom, eoff(EGG_PTRS) + 2 * (s - 1), egg_ptr(rom, s2))
    elif kind == "eggmove":
        s = sorted(lists)[0]; p = egg_ptr(rom, s); rom[eoff(p) + len(egg_list(rom, p)) - 1] = 0x01   # last (an add) -> Pound
    elif kind == "otherptr":                       # an unchanged species pointed at a changed one's list
        s = next(s for s in range(1, N_SPECIES + 1) if s not in lists)
        struct.pack_into("<H", rom, eoff(EGG_PTRS) + 2 * (s - 1), egg_ptr(rom, sorted(lists)[0]))
    else:
        raise SystemExit("unknown tamper " + kind)


KINDS = ["tmbit", "oldbit", "extrabit", "eggptr", "eggmove", "otherptr"]


def check(built, control, kind=None):
    ctl = Path(control).read_bytes()
    rom = bytearray(Path(built).read_bytes())
    bits, lists, rep = plan(ctl)
    if kind:
        tamper(rom, kind, bits, lists)
    bad = []
    validate(rom)
    want = {(o, b) for o, b, _, _ in bits}
    for o in range(TMHM_TABLE, TMHM_TABLE + TMHM_SIZE * N_SPECIES):
        for b in range(8):
            x, y = ctl[o] >> b & 1, rom[o] >> b & 1
            if x and not y:
                bad.append("old bit %05X.%d cleared" % (o, b))
            elif y and not x and (o, b) not in want:
                bad.append("bit %05X.%d set outside the rows" % (o, b))
            elif (o, b) in want and not y:
                bad.append("row bit %05X.%d clear" % (o, b))
    for s in range(1, N_SPECIES + 1):
        p = egg_ptr(rom, s)
        if not (OLD0 <= p < OLD_END or TAIL0 <= p < TAIL_END):
            bad.append("species %d egg pointer %04X outside the two blocks" % (s, p)); continue
        got = egg_list(rom, p)
        if got != rep["final"][s]:
            bad.append("species %d egg list %s, want %s" % (s, got, rep["final"][s]))
        if got[:len(egg_list(ctl, egg_ptr(ctl, s)))] != egg_list(ctl, egg_ptr(ctl, s)):
            bad.append("species %d lost an old egg move" % s)
    allowed = set(o for o in range(TMHM_TABLE, TMHM_TABLE + TMHM_SIZE * N_SPECIES))
    allowed |= set(range(eoff(EGG_PTRS), eoff(EGG_PTRS) + 2 * N_SPECIES)) | set(range(eoff(TAIL0), eoff(TAIL_END)))
    allowed |= set(range(eoff(OLD0), eoff(OLD_END)))
    stray = [i for i in range(len(ctl)) if rom[i] != ctl[i] and i not in allowed]
    if stray:
        bad.append("%d bytes differ outside the compat tables, first %05X" % (len(stray), stray[0]))
    for b in bad[:12]:
        print("FAIL", b)
    print("compat check (%s): %d bits, %d egg species, %d failures%s" % (
        Path(built).name, len(bits), len(lists), len(bad), ", tamper %s" % kind if kind else ""))
    return 1 if bad else 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "--check":
        sys.exit(check(a[1], a[2], a[4] if len(a) > 4 and a[3] == "--tamper" else None))
    for p in a:
        apply(p)
