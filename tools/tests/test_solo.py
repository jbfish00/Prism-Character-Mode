#!/usr/bin/env python3
"""Solo Mode (2026-12-06, src/solo.asm). Every layer has a control; --tamper flips one expectation and must FAIL.

  picker    the real New Game intro -> picker -> Solo Mode row: number entry (Up/Down 1, Left/Right 10, SELECT 100, wrap),
            a Prism-only X id, "not in game" refused, B back to the list, the confirm step, and the pick surviving the
            rest of the intro (the intro saves / clears / restores WRAM)
  state     CMS_Get: only a valid pick on a Character-Mode-off save is Solo
  gift      GiveGate: first Pokemon = the pick at Lv5 whatever the script gave; with a party every gift is boxed
            (control: the CM_NO_SOLO image gives the script's own species and adds it to the party)
  mart      ReadMart: a Solo family gets its Razor Claw / Fang, nobody else does (control image: stock)
  hm        CheckPartyMoveCM answers "found" for Surf with no learner (control image: not found)
  battle    a REAL wild battle: the non-family lead is zeroed in the party and the pick is sent out, exp goes to the
            family only, the HP comes back after the battle (control image: the non-family lead fights, nothing changes)
  catch     a REAL Poke Ball at a level-100 wild: caught every time (control image: never)
"""
import io, os, sys
sys.path.insert(0, "tools"); sys.path.insert(0, "tools/tests")
from cmlib import CM
from live_battle import give_mon, start_wild, wait_battle, make_party
from test_live_catch import text, STATE

TAMPER = "--tamper" in sys.argv
ROM, SYM = "build/prism_cm.gbc", "build/prism_cm.sym"
CTL, CTLSYM = "build/prism_cm_nosolo.gbc", "build/prism_cm_nosolo.sym"
SPECIES, CHECK = 0xDC87, 0xDC88
NUM = 0xDC89
PARTY = 0xDCDF
fails = 0


def check(ok, msg):
    global fails
    print(("[PASS] " if ok else "[FAIL] ") + msg)
    fails += (not ok)


def set_solo(cm, sp):
    cm.wb(SPECIES, sp)
    cm.wb(CHECK, (sp ^ 0x5C) if sp else 0)


# ------------------------------------------------------------------------------------------------ picker
def picker():
    cm = CM()
    pb = cm.pb
    seen = {}
    bank, addr = cm.sym["CharSelect"]
    def at_entry(c=None):
        if "entry" not in seen:
            seen["entry"] = cm.snapshot()                # CharSelect's very first instruction is next
    pb.hook_register(bank, addr, at_entry, None)
    for f in range(8000):
        if "entry" in seen:
            break
        if f % 20 == 5: pb.button_press("a")
        if f % 20 == 9: pb.button_release("a")
        if f % 200 == 150: pb.button_press("start")
        if f % 200 == 154: pb.button_release("start")
        pb.tick()
    assert "entry" in seen, "never reached CharSelect"
    cm.tick(40)
    snap = cm.snapshot()

    def tap(b):
        cm.tap(b, 4, 16)                         # redraws take frames: a tap during one is dropped

    def num():
        return cm.rb(NUM) | cm.rb(NUM + 1) << 8

    def open_solo():
        cm.restore(snap)
        cm.tick(40)
        tap("up")                                # Up from the top wraps to the last row = Solo Mode
        tap("a")
        cm.tick(30)

    def goto(n):
        # read the number back instead of counting presses
        for step, btn in ((100, "select"), (10, "right"), (1, "up")):
            while n - num() >= step and num() + step <= 1030:
                tap(btn)
        assert num() == n, (num(), n)

    open_solo()
    check(num() == 1 and cm.rb(CM_ASK) == 0, "Up from the top reaches the Solo Mode row; A opens the number entry at 1")
    tap("up"); tap("up")
    check(num() == 3, f"Up adds 1 (now {num()})")
    tap("down")
    check(num() == 2, f"Down subtracts 1 (now {num()})")
    tap("right")
    check(num() == 12, f"Right adds 10 (now {num()})")
    tap("select")
    check(num() == 112, f"SELECT adds 100 (now {num()})")
    tap("left")
    check(num() == 102, f"Left subtracts 10 (now {num()})")
    open_solo()
    tap("down")
    check(num() == 1030, f"Down from 1 wraps to the last number X005 ({num()})")
    tap("up")
    check(num() == 1, f"Up from the last number wraps to 1 ({num()})")
    open_solo()
    goto(1000)                                   # Gholdengo: not in this game
    tap("a")
    cm.tick(20)
    check(cm.rb(CM_ASK) == 0 and cm.rb(SPECIES) == 0, "a number with no species in this game is refused")
    tap("b")
    cm.tick(20)
    check(cm.rb(SPECIES) == 0 and cm.rb(0xDC96) == 0 and cm.rb(CM_ASK) == 0, "B cancels: nothing picked, Character Mode off")
    # B lands back on the list with the Solo row selected: A again re-opens the picker
    tap("a")
    cm.tick(30)
    check(num() == 1, "after B the list is back and A on the Solo row re-opens the picker")

    def pick(n, sp, ok=True):
        open_solo()
        goto(n)
        tap("a")
        cm.tick(10)
        asked = cm.rb(CM_ASK) == 1
        tap("b")                                 # B at the confirm = back to the number
        back = cm.rb(CM_ASK) == 0 and cm.rb(SPECIES) == 0
        tap("a"); tap("a")                       # open the confirm again, then confirm it
        cm.tick(40)
        return asked, back, cm.rb(SPECIES), cm.rb(CHECK), cm.rb(0xDC96), cm.rb(0xDC97)

    for n, sp, nm in ((25, 25, "Pikachu"), (1026, 138, "X001 Varaneous"), (1030, 254, "X005 Libabeel"), (6, 6, "Charizard")):
        asked, back, got, chk, cmode, ccheck = pick(n, sp)
        want = sp + (1 if TAMPER and n == 25 else 0)
        check(asked and back, f"{nm}: A asks to confirm, B at the confirm goes back to the number")
        check(got == want and chk == sp ^ 0x5C and cmode == 0 and ccheck == 0xA5,
              f"{nm}: confirmed -> species {got} (want {want}), check {chk:#x}, Character Mode off ({cmode}, {ccheck:#x})")
    # the pick survives the rest of the intro (it saves / clears / restores WRAM several times)
    maps = set()
    for f in range(30000):
        if f % 20 == 3: pb.button_press("a")
        if f % 20 == 7: pb.button_release("a")
        pb.tick()
        maps.add((cm.rb(0xDCB5), cm.rb(0xDCB6)))
    check((1, 1) in maps and cm.rb(SPECIES) == 6 and cm.rb(CHECK) == 6 ^ 0x5C and cm.rb(0xDC96) == 0,
          f"after the intro the pick is intact (species {cm.rb(SPECIES)}, map 1,1 reached {(1, 1) in maps})")
    # a normal pick clears a stale Solo block
    cm.restore(seen["entry"], settle=0)          # CharSelect's entry: its first lines run next
    set_solo(cm, 6)
    cm.tick(40)
    check(cm.rb(SPECIES) == 0 and cm.rb(CHECK) == 0, "the picker clears a stale Solo pick when it opens")
    set_solo(cm, 6)
    tap("a")                                     # entry 0 = Normal game; a pick made by hand afterwards would still be Solo
    cm.tick(60)
    check(cm.rb(0xDC96) == 0 and cm.rb(0xDC97) == 0xA5, "Normal game: Character Mode off")
    cm.stop()


CM_ASK = 0xDC8B


# ------------------------------------------------------------------------------------------------ units
def units():
    cm = CM()
    cm.load(STATE)
    base = cm.snapshot()
    ctl = CM(CTL, CTLSYM)
    ctl.load(STATE)
    cbase = ctl.snapshot()

    def get(c, sp, chk=None, char=None, snap=None):
        c.restore(snap)
        c.set_char(char)
        c.wb(SPECIES, sp)
        c.wb(CHECK, (sp ^ 0x5C) if chk is None else chk)
        r = c.call("CMS_Get")
        return bool(r["F"] & 0x10), r["B"]

    carry, b = get(cm, 25, snap=base)
    check(carry and b == 25, f"CMS_Get: a valid pick is Solo (carry {carry}, species {b})")
    check(not get(cm, 0, 0, snap=base)[0], "CMS_Get: no pick is not Solo")
    check(not get(cm, 25, 0x00, snap=base)[0], "CMS_Get: a wrong check byte is not Solo")
    check(not get(cm, 253, snap=base)[0] and not get(cm, 255, snap=base)[0], "CMS_Get: Egg / Debug are not Solo")
    check(not get(cm, 25, char=9, snap=base)[0], "CMS_Get: a Character Mode save is never Solo")
    check(get(cm, 254, snap=base)[0], "CMS_Get: species 254 (Libabeel, X005) is a valid pick")

    # ---- gift
    def gift(c, snap, species, party=(), pick=25):
        c.restore(snap)
        c.set_char(None)
        set_solo(c, pick)
        c.wb(0xDCD7, len(party))
        for i, s in enumerate(party):
            c.wb(0xDCD8 + i, s)
        c.wb(0xDCD8 + len(party), 0xFF)
        for a, v in ((0xD108, species), (0xD143, 40), (0xD106, 0), (0xCF5F, 7)):
            c.wb(a, v)
        r = c.call("GiveGate", a=0, frames=90)
        return c.party(), bool(r["F"] & 0x10), c.rb(PARTY + 0x1F)

    p, c, lv = gift(cm, base, 16)
    want = 25 + (1 if TAMPER else 0)
    check(p == [want] and c and lv == 5, f"gift, party empty: the pick at Lv5 replaces the script's Pidgey (party {p}, level {lv})")
    p, c, _ = gift(cm, base, 16, party=(25,))
    check(p == [25] and not c and cm.rb(0xDCD7) == 1, f"gift with a party: not added -> the engine boxes it (party {p}, carry {c})")
    p, c, lv = gift(ctl, cbase, 16)
    check(p == [16] and c and lv == 40, f"control image: the script's own Pidgey, Lv40 (party {p}, level {lv})")
    p, c, _ = gift(ctl, cbase, 16, party=(25,))
    check(p == [25, 16] and c, f"control image: with a party the gift is added to it ({p})")

    # ---- Mart
    def mart(c, snap, pick, char=None):
        c.restore(snap)
        c.set_char(char)
        set_solo(c, pick)
        import struct
        rom = open(CTL if c is ctl else ROM, "rb").read()
        o = 0x45 * 0x4000 + 0x7DE0 - 0x4000
        a = struct.unpack_from("<H", rom, o)[0]
        for k, v in ((0xD03F, 0x45), (0xD040, a & 0xFF), (0xD041, a >> 8)):
            c.wb(k, v)
        c.call((0x45, 0x6E78))
        n = c.rb(0xD0F0)
        return list(c.rd(0xD0F1, n))
    stock = mart(ctl, cbase, 0)
    claw, fang = 0xE4, 0xE5
    items = mart(cm, base, 235)                    # Weavile is in the Sneasel family
    check(items == stock + [claw], f"Mart: a Sneasel-family pick gets the Razor Claw ({items[-2:]}, stock {len(stock)} items)")
    items = mart(cm, base, 209)                    # Gliscor
    check(items == stock + [fang], f"Mart: a Gligar-family pick gets the Razor Fang ({items[-2:]})")
    items = mart(cm, base, 25)
    check((items == stock) != TAMPER, "Mart: a Pikachu pick gets the stock list")
    items = mart(cm, base, 0)
    check(items == stock, "Mart: no pick (Character Mode off) gets the stock list")
    items = mart(ctl, cbase, 235)
    check(items == stock, "Mart control image: a Weavile pick still gets the stock list")

    # ---- HM rows: CheckPartyMoveCM, Surf with no learner (empty party: vanilla = not found)
    def surf(c, snap, pick, char=None):
        c.restore(snap)
        c.set_char(char)
        set_solo(c, pick)
        c.wb(0xDCD7, 0); c.wb(0xDCD8, 0xFF)
        r = c.call("CheckPartyMoveCM", d=0x39, frames=200)
        return not (r["F"] & 0x10)
    check(surf(cm, base, 25), "HM: Solo, Surf with no learner -> found (any party Pokemon)")
    check(not surf(cm, base, 0), "HM: no Solo, no Character Mode, Surf with no learner -> not found (vanilla)")
    check(surf(cm, base, 0, char=9) != TAMPER, "HM: Character Mode still answers found")
    check(not surf(ctl, cbase, 25), "HM control image: a pick is ignored, not found")
    cm.stop(); ctl.stop()


# ------------------------------------------------------------------------------------------------ Solo gifts tier
SGCTL, SGCTLSYM = "build/prism_cm_nosologifts.gbc", "build/prism_cm_nosologifts.sym"
EGG = 0xFD


def sologifts():
    """Solo gifts tier (user 2026-12-08): an NPC trade's Pokemon, a scripted egg and the Day-Care egg go to the PC in Solo
    Mode (CMS_LastToPC: the PC's own deposit on the last party slot). Each case enters the game at the REAL hook site
    (3F:40D9 in NPCTrade, 25:658B in Script_giveegg, 30:7A97 in DayCareManOutside) and reads the party and SRAM box 1
    (sBoxCount 1:AD10, species list after it); the control image is the CM_NO_SOLOGIFTS build (= the previous release)."""
    cm = CM(); cm.load(STATE); base = cm.snapshot()
    ctl = CM(SGCTL, SGCTLSYM); ctl.load(STATE); cbase = ctl.snapshot()

    def box(c):
        # SRAM bank 1 read with the latch held and no frame run in between (cmlib's sram() ticks a frame after the bank
        # switch, and the game's own code can switch the RAM bank in it: the first version read box 1 as empty that way)
        m = c.pb.memory
        m[0x0000] = 0x0A; m[0x4000] = 1
        n = m[0xAD10]
        out = [m[0xAD11 + i] for i in range(n)] if n <= 20 else ["bad count %d" % n]
        m[0x0000] = 0x00
        return out

    def setup(c, snap, party, pick):
        c.restore(snap)
        c.set_char(None)
        set_solo(c, pick)
        c.wb(0xDCD7, len(party))
        for i, sp in enumerate(party):
            c.wb(0xDCD8 + i, sp)
        c.wb(0xDCD8 + len(party), 0xFF)
        return box(c)

    def trade(c, snap, party, pick=25):
        b0 = setup(c, snap, party, pick)
        c.call((0x3F, 0x40D9), buttons=("a",), frames=1500)      # hook site .. jp PrintTradeText (COMPLETE)
        return c.party(), box(c)[len(b0):]

    def egg(c, snap, party, pick=25):
        b0 = setup(c, snap, party, pick)
        c.wb(0xD108, 16); c.wb(0xD143, 5)                       # giveegg PIDGEY, 5
        c.call((0x25, 0x658B), frames=600)                       # rst $08 GiveEggGate / sbc a / and 2 / ldh [$85] / ret
        return c.party(), box(c)[len(b0):]

    def daycare(c, snap, party, pick=25):
        b0 = setup(c, snap, party, pick)
        c.wb(0xDEF5, c.rb(0xDEF5) | 0x40)                        # wDayCareMan: has an egg
        c.call((0x30, 0x7A97), buttons=("a",), frames=1500)      # hook site .. the egg texts and SFX
        return c.party(), box(c)[len(b0):]

    p, nb = trade(cm, base, (25, 16))
    check(p == [25] and nb == ([16] if not TAMPER else []), f"NPC trade, Solo: the traded Pidgey goes to the PC (party {p}, new in box {nb})")
    p, nb = trade(cm, base, (25, 16), pick=0)
    check(p == [25, 16] and nb == [], f"NPC trade, no Solo: stays in the party ({p}, {nb})")
    p, nb = trade(cm, base, (16,))
    check(p == [16] and nb == [], f"NPC trade, Solo, only Pokemon: stays in the party ({p}, {nb})")
    p, nb = trade(ctl, cbase, (25, 16))
    check(p == [25, 16] and nb == [], f"control image: the trade stays in the party ({p}, {nb})")

    p, nb = egg(cm, base, (25,))
    check(p == [25] and nb == [EGG], f"scripted egg, Solo: the egg goes to the PC (party {p}, new in box {nb})")
    p, nb = egg(cm, base, (25,), pick=0)
    check(p == [25, EGG] and nb == [], f"scripted egg, no Solo: joins the party ({p}, {nb})")
    p, nb = egg(ctl, cbase, (25,))
    check(p == [25, EGG] and nb == [], f"control image: the scripted egg joins the party ({p}, {nb})")

    p, nb = daycare(cm, base, (25,))
    check(p == [25] and nb == [EGG], f"Day-Care egg, Solo: goes to the PC (party {p}, new in box {nb})")
    p, nb = daycare(cm, base, (25,), pick=0)
    check(p == [25, EGG] and nb == [], f"Day-Care egg, no Solo: joins the party ({p}, {nb})")
    p, nb = daycare(ctl, cbase, (25,))
    check(p == [25, EGG] and nb == [], f"control image: the Day-Care egg joins the party ({p}, {nb})")
    cm.stop(); ctl.stop()


# ------------------------------------------------------------------------------------------------ live battle
def battle_menu(cm, pick, lead_first=True):
    cm.load(STATE)
    cm.wb(0xDCD7, 0); cm.wb(0xDCD8, 0xFF)
    give_mon(cm, 25, 30)                                  # Pikachu (not in Charmander's family) leads, Charmander second
    give_mon(cm, 4, 10)
    for slot in (0, 1):                                   # both know Tackle
        for i, mv in enumerate((33, 0, 0, 0)):
            cm.wb(PARTY + slot * 0x30 + 2 + i, mv); cm.wb(PARTY + slot * 0x30 + 23 + i, 25)
    cm.set_char(None)
    set_solo(cm, pick)
    orig = hp(cm, 0)
    start_wild(cm, 19, 10)
    assert wait_battle(cm), "battle did not start"
    for _ in range(60):
        if "Fight" in text(cm):
            break
        cm.tap("a", 4, 40)
    cm.tick(30)
    return orig


def hp(cm, slot):
    return cm.rb(PARTY + slot * 0x30 + 0x22) << 8 | cm.rb(PARTY + slot * 0x30 + 0x23)


def expd(cm, slot):
    o = PARTY + slot * 0x30 + 8
    return cm.rb(o) << 16 | cm.rb(o + 1) << 8 | cm.rb(o + 2)


def battle():
    cm = CM()
    ctl = CM(CTL, CTLSYM)
    for c, solo in ((cm, True), (ctl, False)):
        orig = battle_menu(c, 4)
        lead = c.rb(0xC62C)                               # wBattleMonSpecies
        during = (hp(c, 0), hp(c, 1), c.rb(0xDC89), c.rb(0xDC8A))
        if solo:
            check(lead == (5 if TAMPER else 4), f"Solo pick Charmander: Charmander is sent out, not the Pikachu lead (battle mon {lead})")
            check(during[0] == 0 and during[1] > 0, f"...the Pikachu's party HP is zeroed for the battle ({during[0]}), Charmander's is not ({during[1]})")
            check(during[2] << 8 | during[3] == orig, f"...and its HP is stashed (stash {during[2] << 8 | during[3]}, was {orig})")
        else:
            check(lead == 25 and during[0] == orig, f"control image: the Pikachu lead fights with its HP ({lead}, {during[0]})")
        before = (expd(c, 0), expd(c, 1))
        c.wb(0xD216, 0); c.wb(0xD217, 1)                  # wild mon at 1 HP
        c.tap("a", 4, 60)                                 # Fight
        c.tap("a", 4, 60)                                 # move 1
        for _ in range(40):
            c.tap("a", 4, 40)
        c.tick(150)
        after = (expd(c, 0), expd(c, 1))
        if solo:
            check(after[1] > before[1] and after[0] == before[0],
                  f"Solo: only the family mon gained exp (Charmander {before[1]} -> {after[1]}, Pikachu {before[0]} -> {after[0]})")
            check(hp(c, 0) == orig and hp(c, 1) > 0, f"Solo: after the battle the Pikachu's HP is back ({hp(c, 0)})")
            check(all(c.rb(0xDC89 + k) == 0 for k in range(12)), "Solo: the stash is cleared after the battle")
        else:
            check(after[0] > before[0], f"control image: the Pikachu lead gained exp ({before[0]} -> {after[0]})")
        c.stop()


def whiteout():
    """The family faints: the non-family Pikachu must NOT be sent in, the player blacks out, nothing stays zeroed."""
    cm = CM()
    orig = battle_menu(cm, 4)
    lead_seen = {cm.rb(0xC62C)}
    cm.wb(0xD204 + 0, cm.rb(0xD204))                      # (enemy level is set by start_wild below; here make Charmander 1 HP)
    o = PARTY + 0x30
    cm.wb(o + 0x22, 0); cm.wb(o + 0x23, 1)                # Charmander (slot 1) at 1 HP; the battle mon copy too
    cm.wb(0xC63C, 0); cm.wb(0xC63D, 1)
    cm.wb(0xD216 - 0, 0xFF); cm.wb(0xD217, 0xFF)          # the wild mon is sturdy
    seen = ""
    for f in range(150):
        cm.tap("a", 4, 40)
        lead_seen.add(cm.rb(0xC62C))
        seen += " | " + text(cm)
        if "blacked out" in seen or "whited out" in seen:
            break
    for _ in range(40):                                   # through the blackout text, the warp and the Pokemon Center
        cm.tap("a", 4, 60)
    check(25 not in lead_seen, f"whiteout: the non-family Pikachu is never sent in (battle mon species seen {sorted(lead_seen)})")
    check("out" in seen and ("black" in seen or "white" in seen), "whiteout: the game says the player blacked out")
    check(hp(cm, 0) == orig and hp(cm, 1) > 0, f"whiteout: everyone is healed afterwards (Pikachu {hp(cm, 0)} of {orig}, Charmander {hp(cm, 1)})")
    check(all(cm.rb(0xDC89 + k) == 0 for k in range(12)), "whiteout: the stash is cleared")
    cm.stop()


def catch():
    cm = CM()
    ctl = CM(CTL, CTLSYM)

    def run(c, pick, lv=100):
        c.load(STATE)
        c.wb(0xDCD7, 0); c.wb(0xDCD8, 0xFF)
        give_mon(c, 25, 30)
        for i, v in enumerate((1, 5, 99, 0xFF)):
            c.wb(0xD8EC + i, v)
        for a in range(0xDE99, 0xDEB9):                   # veteran dex: the engine's own assist must not decide it
            c.wb(a, 0 if a == 0xDE99 else 0xFF)
        c.set_char(None)
        set_solo(c, pick)
        start_wild(c, 1, lv)
        assert wait_battle(c)
        for _ in range(60):
            if "Fight" in text(c):
                c.tick(30)
                break
            c.tap("a", 4, 40)
        snap = c.snapshot()
        out = []
        for i in range(4):
            c.restore(snap)
            c.tick(3 + 7 * i)
            set_solo(c, pick)
            c.tap("down", 4, 20); c.tap("a", 4, 90)
            c.tap("right", 4, 30); c.tap("a", 4, 40)
            c.tap("a", 4, 20)
            seen = ""
            for f in range(900):
                c.tick(6)
                t = text(c)
                seen += " | " + t
                if "Gotcha" in t or "broke free" in t or "dodged" in t or "missed" in t or "so close" in t or "Aww" in t or "Shoot" in t:
                    c.tick(30)
                    break
            out.append("Gotcha" in seen)
        c.stop()
        return out
    r = run(cm, 25)
    check((sum(r) == 4) != TAMPER, f"Solo: a level-100 wild Bulbasaur is caught by a plain ball every time ({sum(r)}/4)")
    r = run(ctl, 25)
    check(sum(r) == 0, f"control image: the same ball fails at level 100 ({sum(r)}/4)")


if __name__ == "__main__":
    which = [a for a in sys.argv[1:] if not a.startswith("--")] or ["picker", "units", "sologifts", "battle", "whiteout", "catch"]
    for w in which:
        print("==", w)
        globals()[w]()
    print("RESULT:", "FAIL" if fails else "ALL PASS", f"({fails} failed)")
    sys.exit(1 if fails else 0)
