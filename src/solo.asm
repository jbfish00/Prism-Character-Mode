; Solo Mode for Prism (user rulings 2026-11-27, game_plans/SOLO_MODE_PLAN.md section 0; design: docs/SOLO_MODE.md, ported from
; Crystal Inheritance's). A third New Game choice beside "Normal game" and the characters: pick ONE Pokemon by national dex number,
; get it at Lv5 as the first Pokemon, only its evolution family fights. Character Mode stays OFF in a Solo save (wCharMode = 0),
; so every Character Mode rule is off by construction. Everything here is behind IF !DEF(CM_NO_SOLO): that build is the release
; before (build/prism_cm_nosolo.gbc, pinned by tests/check_solo.py).
;
; Saved state (Crystal's `ds 22` padding after wPhoneList, $DC87-$DC9C; Prism uses $DC96/$DC97 (Character Mode), $DC98 (EXP rate),
; $DC9A/$DC9B (roster screen scratch); tools/tests/soak_padding.py watches the whole block):
;   $DC87 species   $DC88 check (species ^ $5C)         the pick; a vanilla / Character Mode save never passes the check
;   $DC89..$DC94    6 x (HP hi, HP lo)                   a battle's lock: the HP of the party mons outside the family
;   $DC95           the pick's family number (scratch)
; The picker borrows $DC89.. as scratch before the first battle.
;
; Battle lock (rule 7): StartBattle's BattleIntro call is hooked (0F:5A91): every party mon outside the family has its HP stashed
; and zeroed, so the engine's own "fit to fight" tests do everything (only the family is sent out or switched in, only it gets
; EXP, the player blacks out when the family has fainted). ExitBattle's call is hooked (0F:5A9D): the stashed HP goes back
; (a mon whose HP is no longer 0, e.g. revived in battle, keeps what it has). Link battles and the Battle Tower are not locked
; (ruling 13).

DEF wSoloSpecies EQU $DC87
DEF wSoloCheck   EQU $DC88
DEF wSoloStash   EQU $DC89
DEF wSoloFam     EQU $DC95
DEF wSoloNum     EQU $DC89            ; picker scratch (2 bytes, little-endian) while no battle runs
DEF wSoloAsk     EQU $DC8B            ; 1 = waiting for the confirm
DEF wSoloDelta   EQU $DC8C            ; 2 bytes
DEF CMS_XOR      EQU $5C
DEF CMS_LEVEL    EQU 5
DEF wLinkMode    EQU $C2DC
DEF wInBattleTowerBattle EQU $CFC0
DEF wCurPartyLevel EQU $D143
DEF BATTLEINTRO_ADDR EQU $4C74
DEF EXITBATTLE_ADDR  EQU $6CBA
DEF BATTLE_BANK  EQU $0F
DEF SPECIES_NAMES_BANK EQU 5
DEF SPECIES_NAMES_ADDR EQU $55E5     ; 10-byte records, species id 1 first

; ---------------------------------------------------------------------------------------------- hooks in bank 0F
; StartBattle (0F:5A88): ... call BattleIntro (5A91) / ld c,0 (5A94) ... call DoBattle ... ld hl,$CFBB / res 0,[hl] (5A9D) / call ExitBattle (5AA2)
SECTION "SoloHookBegin", ROMX[$5A91], BANK[BATTLE_BANK]
	; overwrites: call BattleIntro / ld c,0 (5 bytes)
	rst $08
	db BANK(CMS_BeginHook)
	dw CMS_BeginHook
	nop

SECTION "SoloHookEnd", ROMX[$5A9D], BANK[BATTLE_BANK]
	; overwrites: ld hl,$CFBB / res 0,[hl] / call ExitBattle (8 bytes)
	rst $08
	db BANK(CMS_EndHook)
	dw CMS_EndHook
	nop
	nop
	nop
	nop

SECTION "SoloCode", ROMX[$43B8], BANK[118]

; out: carry = this save is a Solo save; b = species. Clobbers a, hl. Preserves c, d, e.
CMS_Get::
	call CM_GetChar
	jr nz, .no                  ; Character Mode on: never Solo
	ld a, [wSoloSpecies]
	ld b, a
	ld a, [wSoloCheck]
	xor b
	xor CMS_XOR
	jr nz, .no
	ld a, b
	and a
	jr z, .no
	cp 253                      ; Egg
	jr z, .no
	cp 255                      ; Debug
	jr z, .no
	scf
	ret
.no
	and a
	ret

; out: NZ = Character Mode on or Solo, Z = neither. Preserves bc, de, hl. (HM rows: any party Pokemon, ruling 12)
CMS_OnOrSolo::
	call CM_GetChar
	ret nz
	push bc
	push hl
	call CMS_Get
	pop hl
	pop bc
	jr c, .yes
	xor a
	ret
.yes
	or 1
	ret

; in: a = species. out: a = its family number. Clobbers hl only.
CMS_FamilyOf:
	push de
	ld e, a
	ld d, 0
	ld hl, CMS_Family - 1
	add hl, de
	ld a, [hl]
	pop de
	ret

; ---------------------------------------------------------------------------------------------- hooks
; Gift gate (via GiveGate): out carry = Solo. The first Pokemon is the pick at Lv5; once the party has a Pokemon every gift
; is boxed (ruling 9). The caller does the rest.
;   a = 0 not Solo; a = 1 swapped (party empty); a = 2 box it
CMS_GiftCheck::
	call CMS_Get
	jr nc, .not
	ld a, [wPartyCount]
	and a
	jr nz, .box
	ld a, b
	ld [wCurPartySpecies], a
	ld a, CMS_LEVEL
	ld [wCurPartyLevel], a
	ld a, 1
	ret
.box
	ld a, 2
	ret
.not
	xor a
	ret

; Mart (via MartEvoAppend): append each MartEvoPairs item whose evolved species is in the pick's family.
; in: nothing. out: carry = Solo (the list is handled).
CMS_MartCheck::
	call CMS_Get
	ret nc
	ld a, b
	call CMS_FamilyOf
	ld [wSoloFam], a            ; (scratch: no battle is running in a Mart)
	ld hl, MartEvoPairs
.next
	ld a, [hli]
	and a
	jr z, .done
	push hl
	call CMS_FamilyOf
	ld hl, wSoloFam
	cp [hl]
	pop hl
	ld a, [hli]                 ; item (flags untouched by the load)
	jr nz, .next
	call MartAddItem
	jr .next
.done
	xor a
	ld [wSoloFam], a
	scf
	ret

; ---------------------------------------------------------------------------------------------- battle lock
; StartBattle: hooked `call BattleIntro / ld c,0`.
CMS_BeginHook::
	call CMS_Get
	jr nc, .go
	ld a, [wLinkMode]
	and a
	jr nz, .go
	ld a, [wInBattleTowerBattle]
	and a
	jr nz, .go
	ld a, [wBattleType]
	cp 3                        ; BATTLETYPE_TUTORIAL
	jr z, .go
	call CMS_Lock
.go
	rst $08
	db BATTLE_BANK
	dw BATTLEINTRO_ADDR
	ld c, 0                     ; displaced
	ret

; ExitBattle: hooked `ld hl,$CFBB / res 0,[hl] / call ExitBattle`.
CMS_EndHook::
	ld hl, $CFBB                ; displaced
	res 0, [hl]
	call CMS_Restore
	rst $08
	db BATTLE_BANK
	dw EXITBATTLE_ADDR
	ret

CMS_ClearStash:
	ld hl, wSoloStash
	ld b, 12
	xor a
.clear
	ld [hli], a
	dec b
	jr nz, .clear
	ret

; b = the pick's species. Stashes + zeroes the HP of every party mon outside the family.
CMS_Lock:
	push bc
	call CMS_ClearStash
	pop bc
	ld a, b
	call CMS_FamilyOf
	ld [wSoloFam], a
	ld a, [wPartyCount]
	and a
	ret z
	ld c, a                     ; c = mons left
	ld b, 0                     ; b = index
	ld hl, wPartyMons
.loop
	ld a, [hl]                  ; species
	push hl
	call CMS_FamilyOf
	ld hl, wSoloFam
	cp [hl]
	pop hl
	jr z, .next                 ; in the family: untouched
	push hl
	ld de, MON_HP_OFS
	add hl, de                  ; -> HP hi
	ld a, b
	add a
	add LOW(wSoloStash)
	ld e, a
	ld d, HIGH(wSoloStash)
	ld a, [hli]
	ld [de], a
	inc de
	ld a, [hl]
	ld [de], a
	xor a
	ld [hl-], a
	ld [hl], a
	pop hl
.next
	ld de, PARTYMON_LEN
	add hl, de
	inc b
	dec c
	jr nz, .loop
	ret

; Puts the stashed HP back where the HP is still 0, then clears the stash. Harmless when nothing was stashed.
CMS_Restore:
	ld a, [wPartyCount]
	and a
	jr z, .clear
	ld c, a
	ld b, 0
	ld hl, wPartyMons
.loop
	push hl
	push bc
	ld de, MON_HP_OFS
	add hl, de                  ; -> HP hi
	ld a, [hli]
	or [hl]
	jr nz, .skip                ; alive (family member, or revived in battle): keep it
	dec hl
	ld a, b
	add a
	add LOW(wSoloStash)
	ld e, a
	ld d, HIGH(wSoloStash)
	ld a, [de]
	ld [hli], a
	inc de
	ld a, [de]
	ld [hl], a
.skip
	pop bc
	pop hl
	ld de, PARTYMON_LEN
	add hl, de
	inc b
	dec c
	jr nz, .loop
.clear
	jp CMS_ClearStash

; ---------------------------------------------------------------------------------------------- picker
; Called (farcall) by CharSelect when the "Solo Mode" row is confirmed. Number entry: Up / Down +-1, Right / Left +-10,
; SELECT +100 (the GBC has no L/R), A picks, B goes back to the list. Numbers past 1025 are X001... (Prism's own species).
; A number with no species in this game says so and A is refused. A then asks to confirm (A again picks, B goes back).
; Leaves wSoloSpecies / wSoloCheck set when picked, both 0 when cancelled (and the list screen redrawn).
CMS_Pick::
	xor a
	ld [wSoloSpecies], a
	ld [wSoloCheck], a
	ld [wSoloAsk], a
	ld hl, wSoloNum
	ld a, 1
	ld [hli], a
	xor a
	ld [hl], a
.draw
	call CMS_DrawFrame
	call CMS_DrawNumber
	call CMS_DrawName
	call CMS_DrawHints
	call ROM_WaitBGMap2
.input
	call ROM_DelayFrame
	call ROM_GetJoypad
	ldh a, [hJoyPressed]
	and a
	jr z, .input
	ld b, a
	ld a, [wSoloAsk]
	and a
	jr nz, .asking
	bit 0, b
	jr nz, .a
	bit 1, b
	jp nz, .cancel
	ld hl, 1
	bit 6, b                    ; Up
	jr nz, .step
	ld hl, -1
	bit 7, b                    ; Down
	jr nz, .step
	ld hl, 10
	bit 4, b                    ; Right
	jr nz, .step
	ld hl, -10
	bit 5, b                    ; Left
	jr nz, .step
	ld hl, 100
	bit 2, b                    ; Select
	jr nz, .step
	jr .input
.step
	ld d, h
	ld e, l
	ld hl, wSoloNum
	ld a, [hli]
	ld h, [hl]
	ld l, a
	add hl, de
	bit 7, h
	jr z, .positive
	ld de, CMS_TOTAL
	add hl, de                  ; below 1: wrap to the end
	jr .store
.positive
	ld a, h
	or l
	jr nz, .over
	ld hl, CMS_TOTAL            ; 0 -> the last number
	jr .store
.over
	ld de, CMS_TOTAL + 1
	ld a, l
	sub e
	ld a, h
	sbc d
	jr c, .store                ; hl <= TOTAL
	ld de, CMS_TOTAL
	ld a, l
	sub e
	ld l, a
	ld a, h
	sbc d
	ld h, a                     ; wrapped past the end
.store
	ld a, l
	ld [wSoloNum], a
	ld a, h
	ld [wSoloNum + 1], a
	jp .draw
.a
	call CMS_NumToSpecies       ; a = species, 0 = none
	and a
	jr z, .input                ; not in this game: refused
	ld a, 1
	ld [wSoloAsk], a
	call CMS_DrawConfirm
	call ROM_WaitBGMap2
	jp .input
.asking
	bit 0, b
	jr nz, .commit
	bit 1, b
	jp z, .input
	xor a
	ld [wSoloAsk], a
	jp .draw
.commit
	call CMS_NumToSpecies
	ld [wSoloSpecies], a
	xor CMS_XOR
	ld [wSoloCheck], a
	call CMS_ClearStash
	xor a
	ld [wSoloAsk], a
	ret
.cancel
	xor a
	ld [wSoloAsk], a
	call CMS_ClearStash
	call CMS_DrawListFrame
	jp ROM_WaitBGMap2

; out: a = species id for the number in wSoloNum (0 = none)
CMS_NumToSpecies:
	ld a, [wSoloNum]
	ld e, a
	ld a, [wSoloNum + 1]
	ld d, a
	ld hl, CMS_NatTable
	ld b, 1
.loop
	ld a, [hli]
	cp e
	jr nz, .skip
	ld a, [hl]
	cp d
	jr z, .found
.skip
	inc hl
	inc b
	jr nz, .loop
	xor a
	ret
.found
	ld a, b
	ret

CMS_DrawFrame:
	ld hl, TILEMAP
	ld b, 16
	ld c, 18
	call ROM_Textbox
	ld de, CMS_TitleText
	ld hl, TILEMAP + 20 * 1 + 2
	jp ROM_PlaceString

; the character list's own frame (title + hint), redrawn when Solo is cancelled
CMS_DrawListFrame:
	ld hl, TILEMAP
	ld b, 16
	ld c, 18
	call ROM_Textbox
	ld de, CMS_ListTitleText
	ld hl, TILEMAP + 20 * 1 + 2
	call ROM_PlaceString
	ld de, CMS_ListHintText
	ld hl, TILEMAP + 20 * 16 + 2
	jp ROM_PlaceString

CMS_DrawHints:
	ld de, CMS_Hint1
	ld hl, TILEMAP + 20 * 9 + 2
	call ROM_PlaceString
	ld de, CMS_Hint2
	ld hl, TILEMAP + 20 * 11 + 2
	call ROM_PlaceString
	ld de, CMS_Hint3
	ld hl, TILEMAP + 20 * 13 + 2
	call ROM_PlaceString
	ld de, CMS_Hint4
	ld hl, TILEMAP + 20 * 15 + 2
	jp ROM_PlaceString

CMS_DrawConfirm:
	ld hl, TILEMAP + 20 * 8 + 1
	ld b, 18
	ld a, TILE_BLANK
.blank
	ld [hli], a
	dec b
	jr nz, .blank
	ld de, CMS_ConfirmText
	ld hl, TILEMAP + 20 * 8 + 2
	jp ROM_PlaceString

; Prints the number at (2, 4): "0025", or "X001" past 1025.
CMS_DrawNumber:
	ld hl, TILEMAP + 20 * 4 + 2
	ld a, [wSoloNum]
	ld e, a
	ld a, [wSoloNum + 1]
	ld d, a
	ld a, e
	sub LOW(CMS_X_FIRST)
	ld a, d
	sbc HIGH(CMS_X_FIRST)
	jr c, .digits4              ; number < 1026
	ld a, e
	sub LOW(CMS_X_FIRST - 1)
	ld e, a
	ld a, d
	sbc HIGH(CMS_X_FIRST - 1)
	ld d, a                     ; de = number - 1025
	ld [hl], $97                ; "X"
	inc hl
	ld bc, 100
	call .digit
	ld bc, 10
	call .digit
	ld bc, 1
	jr .digit
.digits4
	ld bc, 1000
	call .digit
	ld bc, 100
	call .digit
	ld bc, 10
	call .digit
	ld bc, 1
.digit                          ; hl = dest, de = value, bc = place: prints one digit, advances hl, de = remainder
	ld a, $F6
.sub
	push af
	ld a, e
	sub c
	ld e, a
	ld a, d
	sbc b
	ld d, a
	jr c, .under
	pop af
	inc a
	jr .sub
.under
	ld a, e
	add c
	ld e, a
	ld a, d
	adc b
	ld d, a
	pop af
	ld [hli], a
	ret

; Species name at (2, 6): the ROM's own 10-byte record, or "Not in game".
CMS_DrawName:
	ld hl, TILEMAP + 20 * 6 + 2
	ld b, 12
	ld a, TILE_BLANK
.blank
	ld [hli], a
	dec b
	jr nz, .blank
	call CMS_NumToSpecies
	and a
	jr nz, .have
	ld de, CMS_NoneText
	ld hl, TILEMAP + 20 * 6 + 2
	jp ROM_PlaceString
.have
	dec a
	ld l, a
	ld h, 0
	ld d, h
	ld e, l
	add hl, hl
	add hl, hl
	add hl, de
	add hl, hl                  ; 10 * (id - 1)
	ld de, SPECIES_NAMES_ADDR
	add hl, de
	ld de, TILEMAP + 20 * 6 + 2
	ld c, 10
.copy
	push bc
	push de
	push hl
	ld a, SPECIES_NAMES_BANK
	call ROM_GetFarByte
	pop hl
	pop de
	pop bc
	cp $50
	ret z
	ld [de], a
	inc de
	inc hl
	dec c
	jr nz, .copy
	ret

IF !DEF(CM_NO_SOLOGIFTS)
; ---------------------------------------------------------------------------------------------- Solo gifts tier
; User 2026-12-08 (game_plans/decisions_2026-12-08/RULINGS.md): in Solo Mode an NPC trade's Pokemon, a scripted egg and the
; Day-Care egg go to the PC like every other gift. Each acquisition leaves the new mon in the LAST party slot; CMS_LastToPC
; then runs the PC's own deposit on it. -DCM_NO_SOLOGIFTS = the previous release (Solo release cfc38b14) byte for byte.
DEF wPartySpeciesS  EQU $DCD8     ; wPartyCount + 1
DEF wDepositParam   EQU $D10B     ; wPokemonWithdrawDepositParameter (PC_DEPOSIT 1, REMOVE_PARTY 0)
DEF MOVEMON_BANK    EQU $3C
DEF SENDGETMON_ADDR EQU $425B     ; SendGetMonIntoFromBox (= the donor's 03:5B3F: ld a,[$D10B] / and a / jr z / cp 2 ...)
DEF REMOVEMON_ADDR  EQU $46C7     ; RemoveMonFromPartyOrBox (= the donor's 03:6039: ld hl,$DCD7 / ld a,[$D10B] / and a ...)
DEF RESTARTMAPMUSIC EQU $05BE     ; home: NPCTrade's `call RestartMapMusic`
DEF DAYCARE_BANK    EQU $30
DEF DAYCARE_GIVEEGG EQU $7B8E     ; DayCare_GiveEgg (DayCareManOutside's call, 30:7A97)
DEF wDayCareMan     EQU $DEF5

; NPCTrade (3F:4082), after the trade text: 3F:40D9 `call RestartMapMusic / ld a, TRADE_DIALOG_COMPLETE` (5 bytes)
SECTION "SoloTradeHook", ROMX[$40D9], BANK[$3F]
	rst $08
	db BANK(CMS_TradeHook)
	dw CMS_TradeHook
	nop

; DayCareManOutside's egg branch (30:7A90): 30:7A97 `call DayCare_GiveEgg / ld hl, wDayCareMan` (6 bytes)
SECTION "SoloDayCareHook", ROMX[$7A97], BANK[DAYCARE_BANK]
	rst $08
	db BANK(CMS_DayCareEggHook)
	dw CMS_DayCareEggHook
	nop
	nop

SECTION "SoloGiftsCode", ROMX[$4C00], BANK[118]
CMS_TradeHook::
	call RESTARTMAPMUSIC
	call CMS_LastToPC
	ld a, 3                     ; TRADE_DIALOG_COMPLETE (the far call hands a back)
	ret

CMS_DayCareEggHook::
	rst $08
	db DAYCARE_BANK
	dw DAYCARE_GIVEEGG
	call CMS_LastToPC
	ld hl, wDayCareMan          ; the far call hands hl back
	ret

; The last party mon -> the PC while another party mon remains (Solo Mode only). The PC's own deposit: SendGetMonIntoFromBox
; (PC_DEPOSIT; it writes wCurPartySpecies into the box's species list, so that is set from the party list: an egg's entry
; is EGG) then RemoveMonFromPartyOrBox (REMOVE_PARTY). Box full: carry, the mon stays in the party.
CMS_LastToPC::
	call CMS_Get
	ret nc
	ld a, [wPartyCount]
	cp 2
	ret c
	dec a
	ld [wCurPartyMon], a
	ld e, a
	ld d, 0
	ld hl, wPartySpeciesS
	add hl, de
	ld a, [hl]
	ld [wCurPartySpecies], a
	ld a, 1                     ; PC_DEPOSIT
	ld [wDepositParam], a
	rst $08
	db MOVEMON_BANK
	dw SENDGETMON_ADDR
	ret c                       ; box full: stays in the party
	xor a                       ; REMOVE_PARTY
	ld [wDepositParam], a
	rst $08
	db MOVEMON_BANK
	dw REMOVEMON_ADDR
	ret
ENDC

SECTION "SoloData", ROMX[$653C], BANK[118]
INCLUDE "src/solo_data.asm"
