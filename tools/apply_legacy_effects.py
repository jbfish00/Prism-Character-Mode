#!/usr/bin/env python3
"""Pokemon Legacy MOVE EFFECTS tier (user ruling 2026-11-30: "For all hacks use your recommendations for the moves"),
post-link on a GBC build, after the Legacy / compat steps. Same file in Prism-Character-Mode and
CrystalInheritance-Character-Mode; the repo it sits in picks the move-table layout.

usage: python3 -I tools/apply_legacy_effects.py ROM.gbc [ROM2.gbc ...]      (tools/build.sh)
       python3 -I tools/apply_legacy_effects.py --check ROM.gbc            (every row reads its 'to'; exit 1 otherwise)
Rows: tools/character_mode/legacy_effects.json (= game_plans/legacy_balance_2026-11-26/slices/effects_<hack>.json, written
by move_effects_d9.py): one byte each, the record's effect (+1) or chance (+6). Every row is checked first: the record's
power and type byte must equal the row's 'ident' (a shifted table fails) and the byte its 'from'; nothing is written
otherwise. Effect ids are the ROM's own (Prism numbers its effects its own way: they were read off Prism's own moves).
The crit +2 list keys on move ids, so a one-turn Sky Attack keeps its crit."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SLICE = ROOT / "tools/character_mode/legacy_effects.json"
FIELD = {"effect": 1, "chance": 6}
LAYOUT = {"Prism-Character-Mode": dict(stride=7, expect=5),
          "CrystalInheritance-Character-Mode": dict(stride=8, expect=4)}[ROOT.name]


def table(rom_path):
    """file offset of move 1's record"""
    if ROOT.name == "Prism-Character-Mode":
        return 0x41263                      # Moves (tools/apply_move_best.py TABLE + 7)
    sym = Path(rom_path).with_suffix(".sym")
    for line in open(sym):
        p = line.split()
        if len(p) == 2 and p[1] == "Moves":
            b, a = p[0].split(":")
            return int(b, 16) * 0x4000 + int(a, 16) - (0x4000 if int(b, 16) else 0)
    raise SystemExit("no Moves in %s" % sym)


def problems(rom, t, rows, want):
    bad = []
    for c in rows:
        r = t + LAYOUT["stride"] * (c["hack_move_id"] - 1)
        if [rom[r + 2], rom[r + 3]] != c["ident"]:
            bad.append("%s #%d: power/type %s, row says %s (wrong table?)" % (c["move"], c["hack_move_id"], [rom[r + 2], rom[r + 3]], c["ident"]))
        elif rom[r + FIELD[c["field"]]] != c[want]:
            bad.append("%s %s: ROM %d, row %s %d" % (c["move"], c["field"], rom[r + FIELD[c["field"]]], want, c[want]))
    return bad


def main(argv):
    rows = json.loads(SLICE.read_text())["rows"]
    if len(rows) != LAYOUT["expect"]:
        raise SystemExit("legacy effects: %d rows, want %d" % (len(rows), LAYOUT["expect"]))
    check = "--check" in argv
    rc = 0
    for path in [a for a in argv if not a.startswith("--")]:
        rom = bytearray(Path(path).read_bytes())
        t = table(path)
        bad = problems(rom, t, rows, "to" if check else "from")
        for b in bad:
            print("FAIL %s: %s" % (Path(path).name, b))
        if bad:
            rc = 1
            continue
        if not check:
            for c in rows:
                rom[t + LAYOUT["stride"] * (c["hack_move_id"] - 1) + FIELD[c["field"]]] = c["to"]
            Path(path).write_bytes(rom)
        print("legacy effects %s: %s %d rows" % ("check" if check else "apply", Path(path).name, len(rows)))
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
