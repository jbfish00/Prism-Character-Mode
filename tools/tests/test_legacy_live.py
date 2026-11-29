"""Live layer of the Pokemon Legacy pass (2026-11-28): the game's OWN TryAddMonToParty (3C:4000, the gift path) fills a
new mon's moves from bank $10's rewritten EvosAttacks. For each case the four moves must be the last four distinct moves
at or below the level in the BUILT ROM's list (read from the ROM with tools/apply_legacy.py's parser), and differ from
what the same call gives on build/prism_cm_nolegacy.gbc (the build without the pass), which must match ITS list.
Cases (pinned, each moved by a Legacy row): Bulbasaur Lv11 ('earlier' Sleep Powder 29 -> 11, Vine Whip 10 -> 9) and a
written add (picked from the plan: the lowest-id species whose written add is at or below Lv20 and changes the 4 moves).

Run: tools/emu_venv/bin/python3 tools/tests/test_legacy_live.py [--tamper]   (--tamper: the control stands in -> FAIL)
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from cmlib import CM
from live_battle import give_mon
import apply_legacy as AL

TAMPER = "--tamper" in sys.argv
STATE = "tools/emu_states/ck9.state"
BUILT, CONTROL = "build/prism_cm.gbc", "build/prism_cm_nolegacy.gbc"


def expected(rom, species, level):
    _, L, _ = AL.parse(rom, AL.ptrs(rom)[species - 1])
    out = []
    for lv, mv in L:
        if lv > level:
            break
        if mv in out:
            continue
        out.append(mv)
    out = out[-4:]
    return out + [0] * (4 - len(out))


def live(path, species, level):
    cm = CM(path)
    cm.load(STATE)
    cm.wb(0xDCD7, 0); cm.wb(0xDCD8, 0xFF)
    give_mon(cm, species, level)
    assert cm.rb(0xDCD7) == 1 and cm.rb(0xDCD8) == species, "no mon added"
    return [cm.rb(0xDCDF + 2 + k) for k in range(4)]


def main():
    built = open(BUILT, "rb").read()
    ctl = open(CONTROL, "rb").read()
    pl = AL.plan(ctl)
    cases = [(1, 11)]
    for (o, mv), lv in sorted(pl["written"].items()):
        if lv <= 20 and o not in AL.SHARES.values():
            lvl = max(lv, 5)
            if expected(built, o, lvl) != expected(ctl, o, lvl):
                cases.append((o, lvl))
                break
    assert len(cases) == 2, "no add case found"
    fails = 0
    for sp, lv in cases:
        got = live(CONTROL if TAMPER else BUILT, sp, lv)
        want = expected(built, sp, lv)
        got_c = live(CONTROL, sp, lv)
        want_c = expected(ctl, sp, lv)
        ok = got == want and got_c == want_c and want != want_c
        fails += not ok
        print("[%s] species %d Lv%d: moves %s (want %s); control %s (want %s)"
              % ("PASS" if ok else "FAIL", sp, lv, got, want, got_c, want_c))
    print("RESULT:", "FAIL" if fails else "ALL PASS", "(%d cases, want 2)" % len(cases))
    sys.exit(1 if fails else 0)


main()
