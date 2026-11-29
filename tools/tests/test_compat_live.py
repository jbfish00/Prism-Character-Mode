"""Live layer of the Legacy TM/HM/tutor compat step (2026-11-29, tools/apply_compat.py): the game's OWN CanLearnTMHMMove
(04:535C; in: [$D108] = species, [$D262] = move; out: c != 0 = can learn) is called in PyBoy.
Cases: three rows whose bit the step sets (first, middle, last of the plan) must answer YES on build/prism_cm.gbc and NO
on build/prism_cm_nocompat.gbc (the build without the step); one bit already set in the control must answer YES on both
(the routine and the index mapping are read right). Egg moves are live in test_relearner.py (it reads the ROM's lists).

Run: tools/emu_venv/bin/python3 tools/tests/test_compat_live.py [--tamper]   (--tamper: the control stands in -> FAIL)
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from cmlib import CM
import apply_compat as AC

TAMPER = "--tamper" in sys.argv
STATE = "tools/emu_states/ck9.state"
BUILT, CONTROL = "build/prism_cm.gbc", "build/prism_cm_nocompat.gbc"


def can_learn(path, species, move):
    cm = CM(path)
    cm.load(STATE)
    cm.wb(0xD108, species)
    cm.wb(0xD262, move)
    r = cm.call((4, 0x535C))
    return r["C"] != 0


def main():
    ctl = open(CONTROL, "rb").read()
    bits, _, _ = AC.plan(ctl)
    tm = AC.validate(ctl)
    new = [bits[0], bits[len(bits) // 2], bits[-1]]
    cases = [(s, tm[i], True, False) for _, _, s, i in new]
    o = next(o for o in range(AC.TMHM_TABLE, AC.TMHM_TABLE + AC.TMHM_SIZE * 30) if ctl[o])
    s0, k = divmod(o - AC.TMHM_TABLE, AC.TMHM_SIZE)
    b = next(b for b in range(8) if ctl[o] >> b & 1)
    cases.append((s0 + 1, tm[8 * k + b], True, True))
    fails = 0
    for sp, mv, want_b, want_c in cases:
        got_b = can_learn(CONTROL if TAMPER else BUILT, sp, mv)
        got_c = can_learn(CONTROL, sp, mv)
        ok = got_b == want_b and got_c == want_c
        fails += not ok
        print("[%s] species %d move %d: built %s (want %s), control %s (want %s)"
              % ("PASS" if ok else "FAIL", sp, mv, got_b, want_b, got_c, want_c))
    print("RESULT:", "FAIL" if fails else "ALL PASS", "(%d cases, want 4)" % len(cases))
    sys.exit(1 if fails or len(cases) != 4 else 0)


main()
