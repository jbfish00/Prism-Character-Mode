; The character everywhere Prism draws the player (2026-12-26): bike, surf, fishing, field-move pose, battle back
; picture, Hall of Fame, trainer card, the intro's last picture.
;
; Data: tools/character_mode/build_player_art.py -> player_art.asm (bank $7E: PAIndex, PARows, PAMasks, PAFishArms,
; PALiftArms; LZ back pictures in banks $7B-$7E). Walking sheets and picker portraits are the ones the overworld
; sprite and the picker already use (portraits are LZ, column-major since this change).
;
; Field frames are not stored: they are composed when Prism loads them. Prism's own frame (outfit 0) is the template;
; the head rows of the character's standing frame, plus the hair that hangs lower (PAMasks), are laid over it. For
; fishing and the field-move pose the raised arms (PA*Arms) stay in front.
;   05:42F2  sprite loader's decompress call -> CM_LoadSheetStub: after bike (id 2) or surf ($69) was unpacked
;   (src/ow_sprite.asm: GetPlayerSprite takes the default outfit's ids for bike and surf too)
;   14:4FF7  fishing sheet     2C:5710  field-move pose     3C:4B82  back picture (battle, Hall of Fame)
;   3C:4B3B  Hall of Fame front picture     3C:4B46  the intro's     09:49F0  trainer card
;   02:4856 / 4760 / 4797 / 44C3  their palettes (battle, Hall of Fame, intro, trainer card)
;   00:22BC  the player's small icon (town map, Fly map, naming screen, magnet train, end of the intro)
;   02:4231, 04:54DD, 02:55DA, 02:55E5  the icon's colours: OBJ palette 0 on those screens and in the overworld
; Everything is inert with Character Mode off. -DCM_NO_PLAYERART = the hooks are not built (control).

DEF PA_BANK    EQU $7E
DEF hROMBank_  EQU $FF9D
DEF hUsedSprite EQU $FFBD
DEF wOutfit    EQU $DFD7
DEF wPicColours EQU $CFD8       ; Prism builds the player's two colours here
DEF PA_ROW     EQU 19           ; back dba, front dba, back 2 colours, front 2 colours, icon 2 colours, mask set
; WRAM bank 6 while composing: $D000 template / result, $D200 the character's walking sheet
DEF paChar  EQU $D200
DEF paBuf   EQU $D3C0           ; 4 bytes: left plane 0/1, right plane 0/1
DEF paProg  EQU $D3C4
DEF paArm   EQU $D3C6
DEF paHair  EQU $D3C8
DEF paSet   EQU $D3CA
DEF paDst   EQU $D3CC
DEF paSrc   EQU $D3CE
DEF paCount EQU $D3D0
DEF paFlags EQU $D3D1
DEF paRow   EQU $D3D2
; frame flags: bits 0-1 view (0 front, 1 back, 2 side), 5 no hanging hair, 6 one row lower, 7 one pixel to the left
DEF PAF_NOHAIR EQU 1 << 5
DEF PAF_DOWN   EQU 1 << 6
DEF PAF_LEFT   EQU 1 << 7

IF !DEF(CM_NO_PLAYERART)

SECTION "PAHookSheet", ROMX[$42F2], BANK[5]
	call CM_LoadSheetStub             ; was: call $0D25 (bank a:hl -> WRAM bank 6 $D000)

SECTION "PAHookFish", ROMX[$4FF7], BANK[$14]
	call CM_FishHome                  ; was: ld a,[$DFD7]

SECTION "PAHookLift", ROMX[$5710], BANK[$2C]
	call CM_LiftHome                  ; was: ld a,[$DFD7]

SECTION "PAHookBack", ROMX[$4B82], BANK[$3C]
	call CM_BackHome                  ; was: ld a,[$DFD7]

SECTION "PAHookHOF", ROMX[$4B3B], BANK[$3C]
	call CM_HOFHome                   ; was: call $4B54

SECTION "PAHookIntro", ROMX[$4B46], BANK[$3C]
	call CM_FrontHome                 ; was: call $4B54

SECTION "PAHookCard", ROMX[$49F0], BANK[9]
	rst $08                           ; was: farcall 3C:4B62
	db BANK(CM_CardPic)
	dw CM_CardPic

SECTION "PAHookPalBattle", ROMX[$4856], BANK[2]
	call CM_PalBack                   ; was: call $486A
SECTION "PAHookPalHOF", ROMX[$4760], BANK[2]
	call CM_PalBack
SECTION "PAHookPalCard", ROMX[$44C3], BANK[2]
	call CM_PalFront
SECTION "PAHookPalIntro", ROMX[$4797], BANK[2]
	call CM_PalIntro                  ; was: call $48B1

SECTION "PAHookPalMap", ROMX[$4231], BANK[2]
	call CM_PalIcon                   ; was: call $486A
SECTION "PAHookPalNaming", ROMX[$54DD], BANK[4]
	rst $08                           ; was: farcall 02:486E
	db BANK(CM_PalIcon)
	dw CM_PalNaming
SECTION "PAHookOWSkin", ROMX[$55DA], BANK[2]
	call CM_OWSkin                    ; was: ld de,$D042
SECTION "PAHookOWCloth", ROMX[$55E5], BANK[2]
	call CM_OWCloth                   ; was: ld de,$D044
SECTION "PAHookIcon", ROM0[$22BC]
	call CM_IconHome                  ; was: ld a,[$DFD7]

SECTION "PABank5Stub", ROMX[$7F80], BANK[5]
CM_LoadSheetStub:
	call $0D25
	ldh a, [hUsedSprite + 1]          ; its place in VRAM: 0 = the player, not another person with one of these ids
	and a
	ret nz
	ldh a, [hUsedSprite]
	cp 2
	jr z, .player
	cp $69
	ret nz
.player:
	rst $08
	db BANK(CM_ComposeSheet)
	dw CM_ComposeSheet
	ret

SECTION "PABank2Stubs", ROMX[$7F00], BANK[2]
; in: a = species (0 = the player), bc = personality. out: hl = the two colours.
CM_PalFront:
	push de
	ld e, 1
	jr CM_PalCommon
CM_PalIntro:
	push de
	and a
	jr nz, .stock
	ld a, [$D233]                     ; a trainer class here = not the player
	and a
	ld e, 1
	jr z, CM_PalCommon
	xor a
.stock:
	pop de
	jp $48B1
CM_PalNaming:
	xor a
CM_PalIcon:
	push de
	ld e, 2
	jr CM_PalCommon
; the overworld's OBJ palette 0: hl = the outfit's colour before the time-of-day shading, de = where it goes
CM_OWSkin:
	ld de, $D042
	jr CM_OWColour
CM_OWCloth:
	ld de, $D044
CM_OWColour:
	push bc
	push de
	push hl
	rst $08
	db BANK(CM_IconColour)
	dw CM_IconColour                  ; carry: hl = the character's colour
	jr nc, .stock
	pop bc
	jr .done
.stock:
	pop hl
.done:
	pop de
	pop bc
	ret
CM_PalBack:
	push de
	ld e, 0
CM_PalCommon:
	and a
	jr nz, .stock
	push bc
	rst $08
	db BANK(CM_PicColours)
	dw CM_PicColours                  ; carry: written to wPicColours
	pop bc
	ld hl, wPicColours
	ld a, 0
	jr nc, .stock
	pop de
	ret
.stock:
	pop de
	jp $486A

SECTION "PAHome", ROM0[$3E00]
CM_FishHome:
	rst $08
	db BANK(CM_FishSheet)
	dw CM_FishSheet
	ld a, [wOutfit]
	ret nc
	pop hl
	jp $5026                          ; bank $14: the rod tiles, then the end of the routine

CM_LiftHome:
	rst $08
	db BANK(CM_LiftSheet)
	dw CM_LiftSheet
	ld a, [wOutfit]
	ret nc
	pop hl
	jp $573E                          ; bank $2C: pop af / restore rVBK / ret

CM_IconHome:
	rst $08
	db BANK(PA_GetRow)
	dw PA_GetRow
	ld a, 0                           ; outfit 0 = sprite 1 = the character's sheet (src/ow_sprite.asm)
	ret c
	ld a, [wOutfit]
	ret

CM_BackHome:
	rst $08
	db BANK(CM_BackPic)
	dw CM_BackPic
	ld a, [wOutfit]
	ret nc
	pop hl
	ret

CM_HOFHome:
	call CM_FrontHome
	rst $08
	db BANK(CM_HOFColours)
	dw CM_HOFColours
	ret

CM_FrontHome:
	rst $08
	db BANK(CM_FrontPic)
	dw CM_FrontPic
	ret c
	jp $4B54                          ; bank $3C: the outfit's picture

SECTION "CMPlayerArt", ROMX[$4000], BANK[PA_BANK]

; out: carry set = the active character has art, hl = its row in PARows. Clobbers a, bc, de.
PA_GetRow::
	rst $08
	db BANK(CM_GetChar)
	dw CM_GetChar
	and a
	ret z                             ; carry clear
	dec a
	ld e, a
	ld d, 0
	ld hl, PAIndex
	add hl, de
	ld a, [hl]
	cp $FF
	ret z                             ; carry clear
	ld hl, PARows
	ld bc, PA_ROW
	rst $18                           ; AddNTimes
	scf
	ret

; e = 0 back, 1 front, 2 icon. out: carry set = the two colours are in wPicColours.
CM_PicColours::
	call PA_ColourPtr
	ret nc
	ld de, wPicColours
	ld b, 4
.loop:
	ld a, [hl+]
	ld [de], a
	inc de
	dec b
	jr nz, .loop
	scf
	ret

; e = as above. out: carry set = hl points to the two colours
PA_ColourPtr:
	push de
	call PA_GetRow
	pop de
	ret nc
	ld a, e
	add a
	add a
	add 6
	ld c, a
	ld b, 0
	add hl, bc                        ; the rows end far below $FFFF: carry clear
	scf
	ret

; e = $42 the skin, $44 the other colour. out: carry set = hl = the icon's colour
CM_IconColour::
	push de
	ld e, 2
	call PA_ColourPtr
	pop de
	ret nc
	bit 2, e
	jr z, .read
	inc hl
	inc hl
.read:
	ld a, [hl+]
	ld h, [hl]
	ld l, a
	scf
	ret

; carry set = the character's back picture is at $9310 (36 tiles, column-major).
CM_BackPic::
	call PA_GetRow
	ret nc
	ld de, $9310
	ld c, 6 * 6
	jr PA_LoadPic

; carry set = the character's portrait is at $9000 (49 tiles, column-major).
CM_FrontPic::
	call PA_GetRow
	ret nc
	inc hl
	inc hl
	inc hl
	ld a, [wOutfit]                   ; what the stock routine leaves behind
	and 1
	ld [$D233], a
	ld de, $9000
	ld c, 7 * 7
PA_LoadPic:
	ld b, [hl]
	inc hl
	ld a, [hl+]
	ld h, [hl]
	ld l, a
	call $09F3                        ; DecompressRequest2bpp: b:hl -> de, c tiles
	scf
	ret

CM_CardPic::                         ; the trainer card's call of 3C:4B62, a = wOutfit
	call CM_FrontPic
	ret c
	ld a, [wOutfit]
	rst $08
	db $3C
	dw $4B62
	ret

; Hall of Fame: the back picture's colours are up when the front picture slides in.
CM_HOFColours::
	ld e, 1
	call CM_PicColours
	ret nc
	ldh a, [$FF70]
	push af
	ld a, 5
	ldh [$FF70], a
	ld de, $D002                      ; wBGPals1 palette 0, colours 1 and 2
	call .copy
	ld de, $D082                      ; wBGPals2
	call .copy
	pop af
	ldh [$FF70], a
	ld a, 1
	ldh [$FFE5], a                    ; hCGBPalUpdate
	ret
.copy:
	ld hl, wPicColours
	ld b, 4
.loop:
	ld a, [hl+]
	ld [de], a
	inc de
	dec b
	jr nz, .loop
	ret

; ------------------------------------------------------------------------------------------------- field frames
; WRAM bank 6 $D000 holds Prism's bike or surf sheet: put the character's head on it.
CM_ComposeSheet::
	call PA_WalkSheet
	ret nc
	ld hl, PA_BikeProg
	ldh a, [hUsedSprite]
	cp 2
	jr z, .go
	ld hl, PA_SurfProg
.go:
	jp PA_Compose

; carry set = 24 fishing tiles are in VRAM ($8000 and $8800, the bank the caller chose)
CM_FishSheet::
	call PA_WalkSheet
	ret nc
	ld hl, $5BB2                      ; bank $28: outfit 0, 6 frames
	ld bc, $180
	call PA_Template
	ld hl, PA_FishProg
	call PA_Compose
	ld hl, $8000
	ld de, $D000
	ld c, 12
	call $09FD                        ; WRAM bank 6 de -> hl, c tiles
	ld hl, $8800
	ld de, $D0C0
	ld c, 12
	call $09FD
	scf
	ret

; carry set = the two field-move frames are in VRAM ($8000 and $8800, 4 tiles each)
CM_LiftSheet::
	call PA_WalkSheet
	ret nc
	ld hl, $6F72                      ; bank $28: outfit 0, 2 frames
	ld bc, $80
	call PA_Template
	ld hl, PA_LiftProg
	call PA_Compose
	ld hl, $8000
	ld de, $D000
	ld c, 4
	call $09FD
	ld hl, $8800
	ld de, $D040
	ld c, 4
	call $09FD
	scf
	ret

; raw frames 28:hl -> WRAM bank 6 $D000, bc bytes
PA_Template:
	ldh a, [$FF70]
	push af
	ld a, 6
	ldh [$FF70], a
	ld de, $D000
	ld a, $28
	call $0BD0                        ; FarCopyBytes
	pop af
	ldh [$FF70], a
	ret

; carry set = the active character's walking sheet is unpacked at 6:paChar and paSet points to its hair masks
PA_WalkSheet:
	call PA_GetRow
	ret nc
	ld bc, PA_ROW - 1
	add hl, bc
	ld a, [hl]                        ; mask set
	push af
	rst $08
	db BANK(CM_OWArt)
	dw CM_OWArt                       ; carry, b:de = LZ sheet
	jr c, .sheet
	pop af
	and a
	ret
.sheet:
	pop af
	ld c, a
	ldh a, [$FF70]
	push af
	ld a, 6
	ldh [$FF70], a
	push bc
	ld h, d
	ld l, e
	ld de, paChar
	call $0D2C                        ; b:hl -> de
	pop bc
	ld a, c
	ld hl, PAMasks
	ld bc, 24
	rst $18                           ; AddNTimes
	ld a, l
	ld [paSet], a
	ld a, h
	ld [paSet + 1], a
	pop af
	ldh [$FF70], a
	scf
	ret

; hl = program: db frames, dw arm masks (0 = none), then one flag byte per frame. Returns carry set.
PA_Compose:
	ldh a, [$FF70]
	push af
	ld a, 6
	ldh [$FF70], a
	ld a, [hl+]
	ld [paCount], a
	ld a, [hl+]
	ld [paArm], a
	ld a, [hl+]
	ld [paArm + 1], a
	ld a, l
	ld [paProg], a
	ld a, h
	ld [paProg + 1], a
	xor a
	ld [paDst], a
	ld a, $D0
	ld [paDst + 1], a
.frame:
	ld hl, paProg
	ld a, [hl+]
	ld h, [hl]
	ld l, a
	ld a, [hl+]
	ld [paFlags], a
	ld b, a
	ld a, l
	ld [paProg], a
	ld a, h
	ld [paProg + 1], a
	ld a, b
	and 3
	ld c, a                           ; view
	rrca
	rrca                              ; * 64
	add LOW(paChar)
	ld [paSrc], a
	ld a, HIGH(paChar)
	adc 0
	ld [paSrc + 1], a
	ld a, c
	add a
	add a
	add a                             ; * 8: rows 9-12 of this view
	ld c, a
	ld a, [paSet]
	add c
	ld [paHair], a
	ld a, [paSet + 1]
	adc 0
	ld [paHair + 1], a
	xor a
	ld [paRow], a
	bit 6, b
	jr z, .row
	ld a, [paDst]                     ; one row lower: row 0 is clear
	ld l, a
	ld a, [paDst + 1]
	ld h, a
	xor a
	ld [hl+], a
	ld [hl], a
	ld de, 15
	add hl, de
	ld [hl+], a
	ld [hl], a
.row:
	call PA_Row
	ld a, [paRow]
	inc a
	ld [paRow], a
	cp 13
	jr nz, .row
	ld a, [paDst]
	add 64
	ld [paDst], a
	ld a, [paDst + 1]
	adc 0
	ld [paDst + 1], a
	ld hl, paCount
	dec [hl]
	jr nz, .frame
	pop af
	ldh [$FF70], a
	scf
	ret

; one row of one frame: target = (template and not mask) or (character and mask)
PA_Row:
	; mask -> de
	ld de, $FFFF
	ld a, [paRow]
	cp 9
	jr c, .masked                     ; rows 0-8: the head
	ld hl, paHair
	ld a, [hl+]
	ld h, [hl]
	ld l, a
	ld a, [hl+]
	ld d, a
	ld a, [hl+]
	ld e, a
	ld a, l
	ld [paHair], a
	ld a, h
	ld [paHair + 1], a
	ld a, [paFlags]
	bit 5, a
	jr z, .masked
	and 3                             ; no hanging hair: only the front view's row 9 (the chin)
	jr nz, .none
	ld a, [paRow]
	cp 9
	jr z, .masked
.none:
	ld de, 0
.masked:
	; the character's four bytes -> paBuf
	ld hl, paSrc
	ld a, [hl+]
	ld h, [hl]
	ld l, a
	ld a, [paRow]
	call PA_RowOffset
	ld bc, paBuf
	ld a, [hl+]
	ld [bc], a
	inc c
	ld a, [hl]
	ld [bc], a
	inc c
	push bc
	ld bc, 15
	add hl, bc
	pop bc
	ld a, [hl+]
	ld [bc], a
	inc c
	ld a, [hl]
	ld [bc], a
	ld a, [paFlags]
	rlca
	jr nc, .placed                    ; one pixel to the left: both planes and the mask
	ld hl, paBuf + 2
	sla [hl]
	ld l, LOW(paBuf)
	rl [hl]
	ld l, LOW(paBuf + 3)
	sla [hl]
	ld l, LOW(paBuf + 1)
	rl [hl]
	ld a, e
	rrca                              ; the last column repeats, so a full row stays full
	rl e
	rl d
.placed:
	; the arms stay in front
	ld hl, paArm
	ld a, [hl+]
	ld h, [hl]
	ld l, a
	or h
	jr z, .merge
	ld a, [hl+]
	cpl
	and d
	ld d, a
	ld a, [hl+]
	cpl
	and e
	ld e, a
	ld a, l
	ld [paArm], a
	ld a, h
	ld [paArm + 1], a
.merge:
	ld hl, paDst
	ld a, [hl+]
	ld h, [hl]
	ld l, a
	ld a, [paFlags]
	ld b, a
	ld a, [paRow]
	bit 6, b
	jr z, .at
	inc a
.at:
	call PA_RowOffset
	ld bc, paBuf
	call .two
	ld a, l
	add 14
	ld l, a
	jr nc, .right
	inc h
.right:
	ld d, e
.two:
REPT 2
	ld a, [bc]
	inc c
	xor [hl]
	and d
	xor [hl]
	ld [hl+], a
ENDR
	ret

; hl += offset of pixel row a in a 2x2-tile frame
PA_RowOffset:
	cp 8
	jr c, .top
	add 8                             ; the lower tiles are 16 bytes further
.top:
	add a
	add l
	ld l, a
	ret nc
	inc h
	ret

PA_BikeProg:
	db 6
	dw 0
	db 0, 1, 2, 0, 1, 2
PA_SurfProg:
	db 6
	dw 0
	db 0, 1, 2 | PAF_LEFT, 0 | PAF_DOWN, 1 | PAF_DOWN, 2 | PAF_LEFT | PAF_DOWN
PA_FishProg:
	db 6
	dw PAFishArms
	db 0, 1, 2 | PAF_NOHAIR, 0, 1, 2
PA_LiftProg:
	db 2
	dw PALiftArms
	db 0 | PAF_NOHAIR | PAF_DOWN, 0 | PAF_NOHAIR | PAF_DOWN

INCLUDE "tools/character_mode/player_art.asm"

ENDC
