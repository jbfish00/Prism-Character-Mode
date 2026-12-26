#!/usr/bin/env python3
"""Byte-delta check: the built ROM may differ from the untouched base ROM ONLY at the documented
hook sites, the home-bank filler we claim, bank 56's text filler, and banks 118/119 (which the base
ROM leaves entirely $FF). Also pins the ORIGINAL bytes at every hook (a wrong ROM revision or a
mis-sized hook shows up here before it shows up as a crash).
Negative control (--tamper): change one extra byte of a copy and the check must FAIL.
"""
import os, sys

BASE = "rom/Pokemon Prism (v0.95 build 254 Hotfix 5).gbc"
BUILT = "build/prism_cm.gbc"

# (bank, addr, original hex, what it is). Lengths are the number of bytes the hook rewrites.
HOOKS = [
    (1, 0x5B86, "218d5dc3572f", "intro: ld hl,$5D8D / jp $2F57  -> jp CharSelectHook + 3 nops"),
    (0x3C, 0x48D7, "ea5fcfcd0040", "GivePoke: ld [$CF5F],a / call TryAddMonToParty -> GiveGate + 2 nops"),
    (0x3F, 0x4092, "3e00cd9f43", "NPCTrade: ld a,0 / call PrintTradeText -> TradeGate (4 bytes) + 1 dead byte"),
    (0x38, 0x6DA7, "cd5763d781", "PC withdraw: call $6357 / rst $10 $81 -> WithdrawGate (4 bytes) + 1 dead byte"),
    (3, 0x788C, "21b3ff2a", "PokeBallEffect: ld hl,$FFB3 / ld a,[hl+] -> CatchBoost"),
    (3, 0x78CA, "e71e fa4ec6".replace(" ", ""), "PokeBallEffect: rst $20 $1E / ld a,[$C64E] -> CatchGate + nop"),
    (0x0F, 0x6C3A, "fad7dc47", "IsAnyMonHoldingExpShare entry -> ExpShareHolders"),
    (0x2C, 0x5924, "1e00afea09d1", "CheckPartyMove entry -> CheckPartyMoveCM (4 bytes; 09 d1 dead)"),
    (9, 0x4707, "3e0fcd7347", "GetMonSubmenuItems: ld a,$0F / call AddMonMenuItem -> MonSubmenuCM (Fly/Flash rows)"),
    (0x25, 0x658B, "cf3c3246", "script giveegg: rst $08 / db $3C / dw GiveEgg -> GiveEggGate (makes the same call)"),
    (0x0A, 0x4AA5, "faa9cf3d", "LinkTrade confirm: ld a,[wMenuCursorY] / dec a -> LinkTradeGate (veto off-roster offers)"),
    (4, 0x60E0, "2197cf2a", "START menu item lookup -> GetMenuItemCM"),
    (0x71, 0x423D, "ea2ed2c9", "wild grass/water species write -> stub"),
    (0x14, 0x4F73, "2aea2ed2", "wild tree/rock species write -> stub"),
    (0x2C, 0x59A3, "ea2ed27b", "wild fishing species write -> stub"),
    (0x45, 0x6E8A, "2102d011f1d0", "ReadMart: ld hl,$D002 / ld de,$D0F1 -> MartEvoAppend + 2 nops (QoL A1)"),
    (0x0F, 0x6894, "f0b6ea87d0", "GiveExperiencePoints: ldh a,[$FFB6] / ld [$D087],a -> ExpRateApply + nop (Exp. rate, 2026-10-29)"),
    (0x0F, 0x5A91, "cd744c0e00", "StartBattle: call BattleIntro / ld c,0 -> rst $08 CMS_BeginHook + nop (Solo Mode battle lock)"),
    (0x0F, 0x5A9D, "21bbcfcb86cdba6c", "StartBattle: ld hl,$CFBB / res 0,[hl] / call ExitBattle -> rst $08 CMS_EndHook + 4 nops (Solo Mode)"),
    (0x0F, 0x769D, "e5cf0b0040e1c3b807", "BattleStartMessage tail: push hl / farcall 0B:4000 / pop hl / jp StdBattleTextbox -> far jump CM_IntroTail + 5 nops (B9 intro hint)"),
    (0x3F, 0x40D9, "cdbe053e03", "NPCTrade: call RestartMapMusic / ld a,3 -> rst $08 CMS_TradeHook + nop (Solo gifts tier, 2026-12-08)"),
    (0x30, 0x7A97, "cd8e7b21f5de", "DayCareManOutside: call DayCare_GiveEgg / ld hl,wDayCareMan -> rst $08 CMS_DayCareEggHook + 2 nops (Solo gifts tier)"),
]
# the bytes each hook actually rewrites (4 for rst $08, 6 or 5 where noted)
HOOK_LEN = {(1, 0x5B86): 6, (0x3C, 0x48D7): 6, (0x3F, 0x4092): 4, (0x38, 0x6DA7): 4,
            (3, 0x788C): 4, (3, 0x78CA): 5, (0x0F, 0x6C3A): 4, (0x2C, 0x5924): 4, (9, 0x4707): 5, (0x25, 0x658B): 4, (0x0A, 0x4AA5): 4,
            (4, 0x60E0): 4, (0x71, 0x423D): 4, (0x14, 0x4F73): 4, (0x2C, 0x59A3): 4, (0x45, 0x6E8A): 6, (0x0F, 0x6894): 5, (0x0F, 0x769D): 9, (0x0F, 0x5A91): 5, (0x0F, 0x5A9D): 8, (0x3F, 0x40D9): 5, (0x30, 0x7A97): 6}
# (bank, addr, original hex, patched hex, what it is)
RELEARNER_PATCHES = [
    (2, 0x750F, "d25975", "000000", "relearner: jp nc,<no Heart Scale> -> 3 nops"),
    (2, 0x7590, "cddb12210576cd572fcdb813", "00" * 12, "relearner: toss Heart Scale + message -> nops"),
    (2, 0x76FB, "78ea02d0", "cd207d00", "relearner list end: ld a,b / ld [$D002],a -> call RelearnerEggAppend + nop"),
    (2, 0x769F, "3e1fcd6729", "3e64000000", "relearner level: ld a,MON_LEVEL / call GetPartyParam -> ld a,100 + 3 nops (QoL A2)"),
    (5, 0x5093, "21", "a1", "DefaultOptions wOptions: + BATTLE_SCENE (bit 7) -> new games start with animations off (QoL A3)"),
    (0x40, 0x40BA, "79a720", "231836", "HPBarAnim_UpdateVariables: ld a,c / and a / jr nz -> inc hl / jr .animdone (instant HP bar, QoL A3)"),
    # Exp. rate Options row (src/exp_rate.asm, 2026-10-29)
    (0x18, 0x44FD, "fb45", "e87f", "Options row 6 (Page) reads its entry at 18:7FE8 (moved out of page 2's 5th slot)"),
    (0x18, 0x45FB, "650f01c2c6d646", "981c04efffb345", "page 2 row 5 entry: wExpRate $DC98 bits 0-2, max 4, draw stub 18:7FEF"),
    (0x18, 0x478B, "03", "04", "page 2 has rows 0..4 (was 0..3)"),
    (0x18, 0x4701, "cd4532", "cda03d", "Options label loop: call PlaceCompressed -> ExpRateLabelHome ($3DA0)"),
    # player overworld sprite (src/ow_sprite.asm, 2026-11-04)
    (5, 0x405D, "faa0d9", "cd007f", "GetPlayerSprite: ld a,[wPlayerState] -> call CM_PlayerSpriteHook (05:7F00)"),
    (5, 0x4184, "21dc45", "cd157f", "GetSprite: ld hl,OverworldSprites -> call CM_GetSpriteHook (05:7F15)"),
    (0x0B, 0x6B72, "fa4cd8cb4f3e802814", "cd007f2818" + "00" * 4,
     "SpawnPlayer: ld a,[$D84C] / bit 1,a / ld a,$80 / jr z -> call CM_PlayerPalHook (0B:7F00) / jr z,$6B8F / 4 nops"),
]


def off(bank, addr):
    return addr if bank == 0 else bank * 0x4000 + addr - 0x4000


def main():
    tamper = "--tamper" in sys.argv
    base = open(BASE, "rb").read()
    built = bytearray(open(BUILT, "rb").read())
    if tamper:
        built[off(0x20, 0x5000)] ^= 0x55          # an unrelated byte in a vanilla bank
    fails = 0

    def check(ok, msg):
        nonlocal fails
        print(("[PASS] " if ok else "[FAIL] ") + msg)
        fails += (not ok)

    check(len(base) == len(built), f"ROM size unchanged ({len(built)} bytes)")
    allowed = []
    for bank, addr, orig, what in HOOKS:
        o = off(bank, addr)
        want = bytes.fromhex(orig)
        check(base[o:o + len(want)] == want, f"base bytes at {bank:02X}:{addr:04X} are {orig} ({what})")
        n = HOOK_LEN[(bank, addr)]
        first = 0xC3 if (bank, addr) == (1, 0x5B86) else 0xCF
        check(built[o] == first, f"{bank:02X}:{addr:04X} now starts with "
              f"{'jp (C3)' if first == 0xC3 else 'rst $08 (CF)'}")
        allowed.append((o, n))
    # filler the overlay owns: banks 118/119 whole, home bank free run, bank 56 text filler
    allowed.append((118 * 0x4000, 0x4000))
    allowed.append((119 * 0x4000, 0x4000))
    allowed.append((120 * 0x4000, 0x4000))      # the roster bitmaps
    for b in range(0x79, 0x80):                 # picker portraits (2026-10-28)
        allowed.append((b * 0x4000, 0x4000))
    allowed.append((0x3CC7, 0x3FFF - 0x3CC7 + 1))
    allowed.append((off(0x38, 0x7FC3), 20))
    # free relearner + egg moves (src/free_tutors.asm, 2026-10-17): in-place patches, not rst hooks
    for bank, addr, orig, new, what in RELEARNER_PATCHES:
        o = off(bank, addr)
        check(base[o:o + len(orig) // 2] == bytes.fromhex(orig), f"base bytes at {bank:02X}:{addr:04X} are {orig} ({what})")
        check(built[o:o + len(new) // 2] == bytes.fromhex(new), f"{bank:02X}:{addr:04X} now reads {new}")
        allowed.append((o, len(orig) // 2))
    allowed.append((off(2, 0x7D20), 0x8000 - 0x7D20))   # RelearnerEggAppend in bank 2's $FF tail
    allowed.append((off(0x18, 0x7FE8), 0x8000 - 0x7FE8))   # moved Page entry + Exp. rate draw stub (bank $18's $FF tail)
    check(set(base[off(0x18, 0x7FE8):off(0x18, 0x8000)]) == {0xFF}, "base bank $18 $7FE8-$7FFF is $FF")
    check(built[off(0x18, 0x7FE8):off(0x18, 0x7FEF)] == base[off(0x18, 0x45FB):off(0x18, 0x4602)],
          "18:7FE8 holds the shipped Page entry byte for byte")
    for b in (5, 0x0B):                                   # the overworld-sprite stubs in banks 5 / $0B's $FF tails
        allowed.append((off(b, 0x7F00), 0x100))
        check(set(base[off(b, 0x7F00):off(b, 0x8000)]) == {0xFF}, f"base bank {b:02X} $7F00-$7FFF is $FF")
    t2 = base[off(2, 0x7D20):off(2, 0x8000)]
    check(set(t2) == {0xFF}, "base bank 2 $7D20-$7FFF is $FF")
    # move best-version (2026-11-23, tools/apply_move_best.py): exactly the bytes each applied move_changes.json row
    # touches in the Moves table (apply_move_best.py --check pins the values; this only allows the bytes)
    import json as _j
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    import movepatch
    _sl = _j.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "character_mode", "move_changes.json")))
    for _c in movepatch.plan(_sl, "gbc7")[0]:
        for _o in movepatch.touched_bytes("gbc7", 0x41263 - 7, _c["hack_move_id"], _c["field"], {}):
            allowed.append((_o, 1))
    # crit +2 (2026-11-24, tools/apply_move_best.py): 8 bytes in BattleCommand_Critical, pinned there
    check(base[0x2795F:0x27967] == bytes.fromhex("c5cd9f03c130010c"), "base crit bytes at 09:795F are the release's")
    allowed.append((0x2795F, 8))
    # behaviour cards batch 1 (2026-11-25, src/behaviour.asm): the sites + bank $0D's tail; check_behaviour.py pins the
    # new bytes, here the base bytes are pinned and the bytes allowed
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import check_behaviour as _cb
    for _n, _b, _a, _old, _new in _cb.SITES:
        _o = off(_b, _a)
        check(base[_o:_o + len(_old) // 2] == bytes.fromhex(_old), f"base bytes at {_b:02X}:{_a:04X} are {_old} (behaviour card {_n})")
        allowed.append((_o, len(_old) // 2))
    _t = off(*_cb.TAIL[:2])
    check(set(base[_t:_t + _cb.TAIL[2]]) == {0xFF}, "base bank $0D $7F80-$7FFF is $FF (behaviour card routines)")
    allowed.append((_t, _cb.TAIL[2]))
    # the character in every picture of the player (2026-12-26, src/player_art.asm): the sites; check_player_art.py pins
    # the new bytes, here the base bytes are pinned and the bytes allowed (its stubs sit in the tails allowed above)
    import check_player_art as _pa
    for _b, _a, _old, _new, _what in _pa.SITES:
        _o = off(_b, _a)
        check(base[_o:_o + len(_old) // 2] == bytes.fromhex(_old), f"base bytes at {_b:02X}:{_a:04X} are {_old} (player art: {_what})")
        allowed.append((_o, len(_old) // 2))
    # Pokemon Legacy (2026-11-28, tools/apply_legacy.py --check pins every value): its move bytes, the stat bytes of its
    # rows, and bank $10's EvosAttacks pointer table + data (10:5DEF-10:7FFF; 10:7F87.. was $FF)
    import apply_legacy as _al
    _ls = _j.load(open(_al.SLICE))
    for _c in _ls["moves"]:
        for _o in movepatch.touched_bytes("gbc7", 0x41263 - 7, _c["hack_move_id"], _c["field"], {}):
            allowed.append((_o, 1))
    for _c in _ls["stats"]:
        allowed.append((_al.STATS + _al.STRIDE * (_c["hack_id"] - 1) + 1 + _al.STAT_KEYS.index(_c["field"]), 1))
    allowed.append((_al.PTRS, _al.off(_al.DATA_END) - _al.PTRS))
    check(set(base[off(0x10, 0x7F87):off(0x10, 0x8000)]) == {0xFF}, "base bank $10 $7F87-$7FFF is $FF (Legacy room)")
    # Legacy TM/HM/tutor compat + egg moves (2026-11-29, tools/apply_compat.py --check pins every bit and list): the TMHM
    # bit table 0B:4A1E (13 B x 254), EggMovePointers 08:4100 (2 x 254), the old egg block 08:42FC-08:441D, bank 8's tail
    import apply_compat as _ac
    allowed.append((_ac.TMHM_TABLE, _ac.TMHM_SIZE * _ac.N_SPECIES))
    allowed.append((_ac.eoff(_ac.EGG_PTRS), 2 * _ac.N_SPECIES))
    allowed.append((_ac.eoff(_ac.OLD0), _ac.OLD_END - _ac.OLD0))
    allowed.append((_ac.eoff(_ac.TAIL0), _ac.TAIL_END - _ac.TAIL0))
    check(set(base[_ac.eoff(_ac.TAIL0):_ac.eoff(_ac.TAIL_END)]) == {0xFF}, "base bank 8 $7E6B-$7FFF is $FF (compat egg room)")
    # Legacy move effects (2026-11-30, tools/apply_legacy_effects.py; tools/tests/check_legacy_effects.py pins the values):
    # one byte per row, the record's effect (+1) or chance (+6)
    import apply_legacy_effects as _ae
    for _c in _j.load(open(_ae.SLICE))["rows"]:
        allowed.append((0x41263 + 7 * (_c["hack_move_id"] - 1) + _ae.FIELD[_c["field"]], 1))
    # the START-menu / jp hook for home filler already covered; collect real diffs
    diffs = [i for i in range(len(base)) if base[i] != built[i]]
    out = []
    for i in diffs:
        if not any(a <= i < a + n for a, n in allowed):
            out.append(i)
    check(not out, f"every changed byte is inside a documented region ({len(diffs)} changed; stray: "
          f"{[hex(i) for i in out[:6]]})")
    # banks 118/119 must have been $FF in the base ROM (we may only write into emptiness)
    for b in (118, 119, 120) + tuple(range(0x79, 0x80)):
        seg = base[b * 0x4000:(b + 1) * 0x4000]
        check(set(seg) == {0xFF}, f"base bank {b} ($76/$77) is entirely $FF")
    home = base[0x3CC7:0x4000]
    check(set(home) == {0xFF}, "base home-bank run $3CC7-$3FFF is entirely $FF")
    t = base[off(0x38, 0x7FC3):off(0x38, 0x7FC3) + 20]
    check(set(t) == {0xFF}, "base bank 56 $7FC3.. (20 bytes) is $FF")
    print("RESULT:", "FAIL" if fails else "ALL PASS", f"({fails} failed)")
    sys.exit(1 if fails else 0)


main()
