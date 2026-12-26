#!/usr/bin/env python3
"""Pokemon Legacy MOVE EFFECTS tier (user ruling 2026-11-30), compiled check on a GBC build (same file in Prism and
Crystal Inheritance; tools/apply_legacy_effects.py writes the rows).

usage: python3 -I tools/tests/check_legacy_effects.py [--tamper]
1. the control (the build without the tier: build/<rom>_noeffects.gbc) is the previous release byte for byte (PREVIOUS);
2. the shipping ROM differs from it in exactly one byte per row, each at that row's record field;
3. every row reads its 'to' (apply_legacy_effects --check logic, with the record identity);
4. controls (each must FAIL 3, or 2): an effect row put back, a chance row put back, every row read one record over (the
   identity check catches it), the control ROM itself.
--tamper: run only a tampered copy (a row put back) and exit with its result (run_tests' expected-fail control)."""
import hashlib, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import apply_legacy_effects as A   # noqa: E402

# prev (Prism, 2026-12-06): the Solo-on build minus the effect rows; the Solo-off chain = the release 95aa2b66 is pinned by check_solo.py
# prev (Prism, 2026-12-08): + the Solo gifts tier code; the chain without it (= the release cfc38b14) is pinned by run_tests.sh
# prev (Prism, 2026-12-21): Flail / Reversal back on the base HP bands (6 bytes; was b6c60a05)
# prev (Prism, 2026-12-26): own colours + Steven, Lt. Surge, Ash (was 9b8c490a; old and new release differ only in the art banks and the two art hooks)
CFG = {"Prism-Character-Mode": dict(rom="build/prism_cm.gbc", ctl="build/prism_cm_noeffects.gbc", prev="5e20c060"),
       "CrystalInheritance-Character-Mode": dict(rom="build/ci_cm.gbc", ctl="build/ci_cm_noeffects.gbc", prev="9a095cc5")}[ROOT.name]
EXPECT_CONTROLS = 4


def main(argv):
    rows = json.loads(A.SLICE.read_text())["rows"]
    rom_p = ROOT / CFG["rom"]
    ship, ctl = bytearray(rom_p.read_bytes()), bytes((ROOT / CFG["ctl"]).read_bytes())
    t = A.table(rom_p)
    off = lambda c, shift=0: t + A.LAYOUT["stride"] * (c["hack_move_id"] - 1 + shift) + A.FIELD[c["field"]]
    if "--tamper" in argv:
        c = rows[0]; ship[off(c)] = c["from"]
        bad = A.problems(ship, t, rows, "to")
        print("tamper (%s %s put back): %d problems" % (c["move"], c["field"], len(bad)))
        return 1 if bad else 0
    fails = []
    sha = hashlib.sha1(ctl).hexdigest()
    if not sha.startswith(CFG["prev"]):
        fails.append("the control is %s, not the previous release %s" % (sha[:8], CFG["prev"]))
    diff = [i for i in range(len(ctl)) if ctl[i] != ship[i]]
    if sorted(diff) != sorted(off(c) for c in rows):
        fails.append("%d bytes differ from the control, want exactly the %d row bytes" % (len(diff), len(rows)))
    fails += A.problems(ship, t, rows, "to")
    for f in fails:
        print("FAIL " + f)
    print("legacy effects: %d rows, control %s, %d bytes differ" % (len(rows), sha[:8], len(diff)))
    T = []
    ce = next(c for c in rows if c["field"] == "effect")
    cc = next(c for c in rows if c["field"] == "chance")
    x = bytearray(ship); x[off(ce)] = ce["from"]; T.append(("an effect row put back (%s)" % ce["move"], x, rows))
    x = bytearray(ship); x[off(cc)] = cc["from"]; T.append(("a chance row put back (%s)" % cc["move"], x, rows))
    T.append(("every row read one record over", ship, [dict(c, hack_move_id=c["hack_move_id"] + 1) for c in rows]))
    T.append(("the control ROM", bytearray(ctl), rows))
    ok = 0
    for name, rom, rs in T:
        caught = bool(A.problems(rom, t, rs, "to"))
        print(("caught " if caught else "MISSED ") + name)
        ok += caught
    print("negative controls: %d/%d (want %d)" % (ok, len(T), EXPECT_CONTROLS))
    good = not fails and ok == len(T) == EXPECT_CONTROLS
    print("check_legacy_effects: %s" % ("PASS" if good else "FAIL"))
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
