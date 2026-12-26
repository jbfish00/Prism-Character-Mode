; Character Mode: new-game character selection (Prism front 2 + 3).
;
; Hook: the intro routine in bank 1 ends  ...call $5E15 (gender+name) ;
;   ld hl,$5D8D ; jp $2F57 (print "Why not tell me a little about...").
; The 6 bytes at 01:5B86 become `jp CharSelectHook` (home bank, $3CC7 free
; filler), which farcalls CharSelect (bank 119) and then does the displaced
; `ld hl,$5D8D / jp $2F57`. The intro is reached ONLY from New Game, so the
; picker cannot be skipped and never runs on Continue.
;
; Home-bank routines used (mapped by tools/home_vote.py, verified in game):
DEF ROM_ByteFill    EQU $0BE1
DEF ROM_WaitBGMap   EQU $0F22
DEF ROM_SetPalettes EQU $28A9   ; reload the BG/OBJ palettes (FadeToMenu leaves them faded out)
DEF ROM_WaitBGMap2  EQU $0F1B   ; WaitBGMap + the CGB attribute map
DEF wAttrmap        EQU $CDD9
DEF wBGPals1        EQU $D000   ; WRAM bank 5
DEF wBGPals2        EQU $D080
DEF hCGBPalUpdate   EQU $FFE5
DEF ROM_DelayFrame  EQU $0F45
DEF ROM_GetJoypad   EQU $1386
DEF ROM_Textbox     EQU $2EB2   ; hl = tilemap dest, b = inner height, c = inner width
DEF ROM_PlaceString EQU $2FC5   ; de = string, hl = tilemap dest
DEF TILEMAP         EQU $C4A0
DEF hJoyPressed     EQU $FFA7
DEF rSVBK           EQU $FF70

DEF CS_ROWS         EQU 12
DEF CS_FIRST_ROW    EQU 3
DEF TILE_CURSOR     EQU $ED
DEF TILE_BLANK      EQU $7F
DEF TILEMAP_SIZE    EQU 360

SECTION "CharSelectHookSite", ROMX[$5B86], BANK[1]
	jp CharSelectHook
	nop
	nop
	nop

SECTION "CharSelectHome", ROM0[$3CC7]
CharSelectHook::
	rst $08
	db BANK(CharSelect)
	dw CharSelect
	ld hl, $5D8D            ; displaced: intro text pointer
	jp $2F57                ; displaced: PrintText (tail call)

; Test scaffolding (6 bytes of home filler): tests enter a routine through
; CMTestEnter (hl = target; PyBoy leaves IME cleared after a PC rewrite) and return
; to CMTestPark, which spins. Nothing in the game references either.
CMTestPark::
	jr CMTestPark
CMTestEnter::
	ei
	jp hl

INCLUDE "tools/character_mode/select_data.asm"
INCLUDE "tools/character_mode/portraits.asm"

IF DEF(CM_NO_SOLO)
DEF CS_N EQU CHARSEL_COUNT              ; list rows
ELSE
DEF CS_N EQU CHARSEL_COUNT + 1          ; + the Solo Mode row (Solo Mode, src/solo.asm)
ENDC

SECTION "CharSelectCode", ROMX[$5000], BANK[119]
CharSelect::
	call CS_SaveScreen
	xor a
	ld [wCharMode], a       ; New Game: off until a character is picked
IF !DEF(CM_NO_SOLO)
	ld [wSoloSpecies], a    ; ... and no Solo pick
	ld [wSoloCheck], a
ENDC
	ld a, CM_CHECK_XOR
	ld [wCharModeCheck], a
	ld hl, TILEMAP
	ld b, 16
	ld c, 18
	call ROM_Textbox
	ld de, CharSelectTitle
	ld hl, TILEMAP + 20 * 1 + 2
	call ROM_PlaceString
	ld de, CharSelectHint
	ld hl, TILEMAP + 20 * 16 + 2
	call ROM_PlaceString
	ld de, 0                ; d = cursor entry, e = top visible entry
.redraw:
	push de
	call CS_DrawList
	pop de
	push de
	call CS_DrawPortrait
	call ROM_WaitBGMap2         ; tiles + attributes (the portrait cells use VRAM bank 1, palette 6)
	pop de
.input:
	push de
	call ROM_DelayFrame
	call ROM_GetJoypad
	pop de
	ldh a, [hJoyPressed]
	bit 0, a
	jr nz, .confirm
	bit 6, a
	jr nz, .up
	bit 7, a
	jr nz, .down
	bit 5, a
	jr nz, .left
	bit 4, a
	jr nz, .right
	jr .input
.up:
	ld a, d
	and a
	jr nz, .up_dec
	ld a, CS_N
.up_dec:
	dec a
	ld d, a
	jr .scroll
.down:
	ld a, d
	inc a
	cp CS_N
	jr c, .down_ok
	xor a
.down_ok:
	ld d, a
	jr .scroll
.left:
	ld a, d
	sub CS_ROWS
	jr nc, .left_ok
	xor a
.left_ok:
	ld d, a
	jr .scroll
.right:
	ld a, d
	add CS_ROWS
	cp CS_N
	jr c, .right_ok
	ld a, CS_N - 1
.right_ok:
	ld d, a
.scroll:                    ; keep the cursor inside [top, top + CS_ROWS)
	ld a, d
	cp e
	jr nc, .not_above
	ld e, a
	jr .redraw
.not_above:
	sub e
	cp CS_ROWS
	jr c, .redraw
	ld a, d
	sub CS_ROWS - 1
	ld e, a
	jr .redraw
.confirm:
	ld a, d
	and a
	jr z, .store            ; entry 0 = Normal game -> mode off
IF !DEF(CM_NO_SOLO)
	cp CHARSEL_COUNT
	jr nz, .character
	push de                 ; the last row: Solo Mode (picker in bank 118, src/solo.asm)
	rst $08
	db BANK(CMS_Pick)
	dw CMS_Pick
	pop de
	ld a, [wSoloSpecies]
	and a
	jp z, .redraw           ; cancelled: back to the list (the picker redrew its frame)
	xor a                   ; Character Mode stays off in a Solo save
	jr .store
.character:
ENDC
	ld e, a
	ld d, 0
	ld hl, CharSelectIds - 1
	add hl, de
	ld a, [hl]
	inc a                   ; stored as id + 1
.store:
	ld [wCharMode], a
	xor CM_CHECK_XOR
	ld [wCharModeCheck], a  ; ($DC97 = $A5 for Normal game: a nonzero pair never reads as off)
IF !DEF(CM_NO_KIT)
	call CM_GiveKit         ; QoL starter kit (every New Game, Character Mode on or off)
ENDC
	call CS_RestoreScreen
	jp ROM_WaitBGMap2

; QoL starter kit (round 2 item 1, 2026-11-13): the Bicycle key item. Prism has no Running Shoes (a GBC game) and no
; charm items, so the Bicycle is the whole kit. The game's own ReceiveItem stub (home $12E5, bank 12 body) with
; wCurItem ($D106) = BICYCLE ($07), wItemQuantityChange ($D10C) = 1, hl = wNumItems ($D866, NOT Crystal's $D892); it files the item into
; the key pocket itself. The bag is empty here: ResetWRAM ran before the intro. Control: -DCM_NO_KIT.
CM_GiveKit::
	ld a, $07
	ld [$D106], a
	ld a, 1
	ld [$D10C], a
	ld hl, $D866
	jp $12E5

IF !DEF(CM_NO_SOLO)
CS_SoloName:
	db $92, $AE, $AB, $AE, $7F, $8C, $AE, $A3, $A4, $50    ; "Solo Mode"
ENDC

; in: d = cursor entry, e = top visible entry
CS_DrawList:
	ld b, 0
.row:
	ld a, b
	add CS_FIRST_ROW
	ld l, a
	ld h, 0
	add hl, hl
	add hl, hl              ; hl = r * 4
	push de
	ld d, h
	ld e, l
	add hl, hl
	add hl, hl              ; hl = r * 16
	add hl, de              ; hl = r * 20
	ld de, TILEMAP + 1
	add hl, de              ; hl = (row, col 1)
	pop de
	push hl
	push bc
	push de
	ld a, TILE_BLANK
	ld bc, 18
	call ROM_ByteFill
	pop de
	pop bc
	pop hl
	ld a, e
	add b                   ; a = entry index for this row
	cp CS_N
	jr nc, .next_row        ; past the end: leave the row blank
	cp d
	jr nz, .no_cursor
	ld [hl], TILE_CURSOR
.no_cursor:
IF !DEF(CM_NO_SOLO)
	cp CHARSEL_COUNT
	jr nz, .named
	push de                 ; the Solo Mode row
	push bc
	inc hl
	ld de, CS_SoloName
	call ROM_PlaceString
	pop bc
	pop de
	jr .next_row
.named:
ENDC
	push de
	push bc
	push hl
	ld l, a
	ld h, 0
	ld d, h
	ld e, l
	add hl, hl              ; 2n
	add hl, de              ; 3n
	add hl, hl              ; 6n
	add hl, de              ; 7n
	add hl, hl              ; 14n
	ld de, CharSelectNames
	add hl, de
	ld d, h
	ld e, l                 ; de = name
	pop hl
	inc hl                  ; hl = (row, col 2)
	call ROM_PlaceString
	pop bc
	pop de
.next_row:
	inc b
	ld a, b
	cp CS_ROWS
	jr c, .row
	ret

; The picker draws over the intro scene, so the tilemap is parked in WRAM bank 7
; ($D000, the decompression scratch bank) and put back afterwards.
CS_SaveScreen:
	ldh a, [rSVBK]
	push af
	ld a, 7
	ldh [rSVBK], a
	ld hl, TILEMAP
	ld de, $D000
	ld bc, TILEMAP_SIZE
	rst $30
	ld hl, wAttrmap
	ld de, $D200
	ld bc, TILEMAP_SIZE
	rst $30
	pop af
	ldh [rSVBK], a
	ret

CS_RestoreScreen:
	ldh a, [rSVBK]
	push af
	ld a, 7
	ldh [rSVBK], a
	ld hl, $D000
	ld de, TILEMAP
	ld bc, TILEMAP_SIZE
	rst $30
	ld hl, $D200
	ld de, wAttrmap
	ld bc, TILEMAP_SIZE
	rst $30
	pop af
	ldh [rSVBK], a
	ret

; Portrait (2026-10-28): the highlighted character's 56x56 pic at cols 12-18, rows 8-14 (names are at most 10
; characters, cols 2-11). Tiles go to VRAM bank 1 $9000 (the intro shows only bank-0 tiles with palette 7, and the
; overworld reloads bank 1), the 4 colours to BG palette 6. Entry 0 (Normal game) and characters without art
; (PortraitPtrs bank 0) blank the area.  in: d = cursor entry.
DEF PORTRAIT_TL EQU TILEMAP + 20 * 8 + 12
DEF PORTRAIT_ATTR EQU wAttrmap + 20 * 8 + 12
CS_DrawPortrait:
	ld a, d
	and a
	jr z, .none
IF !DEF(CM_NO_SOLO)
	cp CHARSEL_COUNT
	jr z, .none             ; the Solo Mode row has no portrait
ENDC
	ld e, a
	ld d, 0
	ld hl, CharSelectIds - 1
	add hl, de
	ld l, [hl]
	ld h, 0
	push hl                     ; character id
	add hl, hl
	add hl, hl
	ld de, PortraitPtrs
	add hl, de
	ld a, [hl+]
	and a
	jr nz, .have
	pop hl
.none:
	ld a, TILE_BLANK
	ld b, 7                     ; tile, attribute
	jr .cells
.have:
	ld b, a                     ; bank
	ld a, [hl+]
	ld h, [hl]
	ld l, a                     ; hl = pic (49 tiles, LZ since 2026-12-26)
	call $0D26                  ; b:hl -> WRAM bank 6 $D000
	ldh a, [rSVBK]
	push af
	ld a, 6
	ldh [rSVBK], a
	ldh a, [$FF9D]              ; the source is WRAM: any ROM bank will do
	ld hl, $D000
	ld de, $9000
	ld c, 49 - 1
	call CMPortraitDMA          ; all 49 tiles at the top of one VBlank
	pop af
	ldh [rSVBK], a
	pop hl                      ; character id -> its 4 colours (8 bytes) into BG palette 6
	add hl, hl
	add hl, hl
	add hl, hl
	ld de, PortraitPals
	add hl, de
	ldh a, [rSVBK]
	push af
	ld a, 5
	ldh [rSVBK], a
	push hl
	ld de, wBGPals1 + 6 * 8
	ld bc, 8
	rst $30
	pop hl
	ld de, wBGPals2 + 6 * 8
	ld bc, 8
	rst $30
	pop af
	ldh [rSVBK], a
	ld a, 1
	ldh [hCGBPalUpdate], a
	call ROM_DelayFrame         ; the palette upload takes this VBlank (the handler skips the BG map that frame),
	call ROM_DelayFrame         ; so WaitBGMap2 starts its attribute thirds on clean frames (row 8 was dropped)
	xor a                       ; tile ids 0..48, column-major (the order the engine's own picture calls use)
	ld b, 6 | 8                 ; palette 6, VRAM bank 1
.cells:
	ld hl, PORTRAIT_TL
	ld de, PORTRAIT_ATTR
	ld c, 7
.row:
	push bc
	ld c, 7
.col:
	ld [hl+], a
	push af
	ld a, b
	ld [de], a
	inc de
	pop af
	cp TILE_BLANK
	jr z, .same
	add 7
.same:
	dec c
	jr nz, .col
	cp TILE_BLANK
	jr z, .sameRow
	sub 49 - 1
.sameRow:
	pop bc
	push de
	ld de, 20 - 7
	add hl, de
	pop de
	push hl
	ld h, d
	ld l, e
	ld de, 20 - 7
	add hl, de
	ld d, h
	ld e, l
	pop hl
	dec c
	jr nz, .row
	ret


; ===========================================================================
; Roster screen (Character Mode only): the START menu's EXIT row becomes ROSTER.
;
; The START menu (bank 4) draws and runs items through a 9-entry table at 04:606F, 4 bytes
; per item = (function, label), read by one routine at 04:60E0 (hl = [$CF97] + 4 * de). Item 7
; is EXIT. With Character Mode on, that routine hands back our own entry instead of EXIT's:
;   function CMRosterFunc (home bank, shaped like StartMenu_Pokegear: FadeToMenu / body /
;   CloseSubmenu / ld a,0), label "Roster". Mode off: the table is read exactly as shipped.
; The 4 bytes at 04:60E0 become a jump-variant tail call, so GetMenuItemCM's `ret` returns to
; the caller of the original routine.
SECTION "GetMenuItemHook", ROMX[$60E0], BANK[4]
	rst $08
	db BANK(GetMenuItemCM) | $80
	dw GetMenuItemCM

SECTION "CMRosterHome", ROM0[$3CD7]
CMRosterEntry::
	dw CMRosterFunc
	dw CMRosterLabel
CMRosterLabel::
	db $91, $AE, $B2, $B3, $A4, $B1, $50      ; "Roster@"
CMRosterFunc::
	call $1E8E                  ; FadeToMenu
	rst $08
	db BANK(RosterScreen)
	dw RosterScreen
	call $1E9F                  ; CloseSubmenu
	ld a, 0
	ret

; START > Extras (QoL round 2 item 3, user rulings 2026-11-11: a START row, every save, no limit on the heal).
; The EXIT row becomes Extras whenever Character Mode is on or the party is not empty (GetMenuItemCM below).
; Its function ExtrasMenu (bank 118) offers Roster (Character Mode only) / Heal party / PC / Cancel.
SECTION "CMExtrasHome", ROM0[$3CF0]
CMExtrasEntry::
	dw CMExtrasFunc
	dw CMExtrasLabel
CMExtrasLabel::
	db $84, $B7, $B3, $B1, $A0, $B2, $50      ; "Extras@"
CMExtrasFunc::
	rst $08
	db BANK(ExtrasMenu)
	dw ExtrasMenu
	ret                         ; a = 0 (ExtrasMenu leaves with the START menu's "reopen" code)

SECTION "CMGetMenuItem", ROMX[$5400], BANK[118]
GetMenuItemCM::
	ld a, [$CF97]               ; displaced: ld hl,[$CF97] / ld a,[hl+] / ld b,[hl] / ld c,a ...
	ld c, a
	ld a, [$CF98]
	ld b, a
	ld l, e
	ld h, d
	add hl, hl
	add hl, hl
	add hl, bc                  ; hl = table + 4 * item (the shipped result)
	ld a, d
	and a
	ret nz
	ld a, e
	cp 7                        ; EXIT
	ret nz
	call CM_GetChar             ; preserves bc, de, hl
IF DEF(CM_NO_EXTRAS)
	ret z                       ; control: the old Roster-only row
	ld hl, CMRosterEntry
	ret
ELSE
	jr nz, .extras              ; Extras (Roster / Heal party / PC): Character Mode on, or once there is a Pokemon
	ld a, [$DCD7]               ; wPartyCount
	and a
	ret z
.extras
	ld hl, CMExtrasEntry
	ret
ENDC

SECTION "CharRosterCode", ROMX[$5600], BANK[119]
DEF RS_ROWS         EQU 6     ; two text lines each: a 16x16 party icon (OBJ) at cols 1-2, the name at col 4
DEF RS_FIRST_ROW    EQU 3
DEF wNamedObjectIndex EQU $D265
DEF wStringBuffer1  EQU $D073
DEF ROM_GetPokemonName EQU $1163

RosterScreen::
	ld a, [wCharMode]
	and a
	ret z
	dec a
	ld l, a
	ld h, 0
	add hl, hl
	ld de, CharRosterOffsets
	add hl, de
	ld a, [hl+]
	ld h, [hl]
	ld l, a                     ; hl = this character's root list
	ld b, h
	ld c, l                     ; bc = list base
	ld d, 0                     ; d = N roots
.count:
	ld a, [hl+]
	and a
	jr z, .counted
	inc d
	jr .count
.counted:
	push bc
	push de
	ld hl, TILEMAP
	ld b, 16
	ld c, 18
	call ROM_Textbox
	ld a, [wCharMode]
	dec a                       ; name = CharAllNames + id * 14
	ld l, a
	ld h, 0
	ld d, h
	ld e, l
	add hl, hl
	add hl, de
	add hl, hl
	add hl, de
	add hl, hl
	ld de, CharAllNames
	add hl, de
	ld d, h
	ld e, l
	ld hl, TILEMAP + 20 * 1 + 1
	call ROM_PlaceString        ; returns bc = the tile after the name
	ld h, b
	ld l, c
	ld de, RosterTitleTail
	call ROM_PlaceString
	ld de, RosterHintA
	ld hl, TILEMAP + 20 * 15 + 1
	call ROM_PlaceString
	ld de, RosterHintB
	ld hl, TILEMAP + 20 * 16 + 1
	call ROM_PlaceString
	pop de
	pop bc
	ld e, 0                     ; e = first visible root
	push bc
	push de
	call RS_DrawList
	ld hl, wAttrmap             ; every cell: text palette 7, tile bank 0 (the START menu's cells kept the map's
	ld bc, 20 * 18              ; attributes, so the right columns showed overworld tiles)
	ld a, 7
	call ROM_ByteFill
	pop de
	pop bc
	push bc
	push de
	call RS_DrawIcons           ; after the fill: its VRAM copies run frames in which the BG map is refreshed
	call ROM_WaitBGMap2         ; tiles + attributes
	call ROM_WaitBGMap2         ; again: the icon loads leave the engine's BG-map chunk counter mid-cycle, and one
	                            ; pass then misses chunks (stale map attributes showed as blue patches, 2026-11-04)
	call ROM_SetPalettes        ; FadeToMenu left every palette white: without this the GBC shows a blank screen
	pop de
	pop bc
	jr .input
.redraw:
	push bc
	push de
	call RS_DrawList
	call RS_DrawIcons
	call ROM_WaitBGMap
	call ROM_WaitBGMap          ; second pass, as on entry
	pop de
	pop bc
.input:
	push bc
	push de
	call ROM_DelayFrame
	call ROM_GetJoypad
	pop de
	pop bc
	ldh a, [hJoyPressed]
	and %00001011               ; A, B, Start leave
	jp nz, RS_HideIcons
	ldh a, [hJoyPressed]
	bit 6, a
	jr nz, .up
	bit 7, a
	jr nz, .down
	bit 5, a
	jr nz, .pgup
	bit 4, a
	jr nz, .pgdn
	jr .input
.up:
	ld a, e
	and a
	jr z, .input
	dec e
	jr .redraw
.down:
	call RS_MaxTop              ; a = max top
	cp e
	jr z, .input
	jr c, .input
	inc e
	jr .redraw
.pgup:
	ld a, e
	sub RS_ROWS
	jr nc, .pgup_ok
	xor a
.pgup_ok:
	ld e, a
	jr .redraw
.pgdn:
	call RS_MaxTop
	ld h, a
	ld a, e
	add RS_ROWS
	cp h
	jr c, .pgdn_ok
	ld a, h
.pgdn_ok:
	ld e, a
	jr .redraw

; out: a = highest valid first-visible index for N = d (0 when everything fits). Preserves bc, de.
RS_MaxTop:
	ld a, d
	sub RS_ROWS
	ret nc
	xor a
	ret

; in: bc = list base, d = N, e = first visible
RS_DrawList:
	ld a, 0
.row:
	push af                     ; row index
	ld l, a
	ld h, 0
	add a, e                    ; a = list index
	push af                     ; list index
	ld a, l
	add a                       ; two lines per row
	add RS_FIRST_ROW
	ld l, a
	ld h, 0
	add hl, hl
	add hl, hl                  ; r*4
	push de
	ld d, h
	ld e, l
	add hl, hl
	add hl, hl                  ; r*16
	add hl, de                  ; r*20
	ld de, TILEMAP + 1
	add hl, de                  ; hl = (line, col 1)
	pop de
	push hl
	push bc
	push de
	ld a, TILE_BLANK
	ld bc, 18
	call ROM_ByteFill           ; this line, cols 1-18 (hl ends at col 19)
	ld bc, 2
	add hl, bc                  ; next line, col 1
	ld a, TILE_BLANK
	ld bc, 18
	call ROM_ByteFill
	pop de
	pop bc
	pop hl
	pop af                      ; a = list index
	cp d
	jr nc, .next                ; past the end: row stays blank
	push hl
	push de
	ld h, b
	ld l, c
	ld e, a
	ld d, 0
	add hl, de
	ld a, [hl]                  ; a = root species
	ld [wNamedObjectIndex], a
	push bc
	call ROM_GetPokemonName
	pop bc
	pop de
	pop hl
	inc hl
	inc hl
	inc hl                      ; col 4: the icon sits in cols 1-2
	push bc
	push de
	ld de, wStringBuffer1
	call ROM_PlaceString
	pop de
	pop bc
.next:
	pop af
	inc a
	cp RS_ROWS
	jr c, .row
	ret

; Party icons (2026-11-04): each visible root gets its own Game Boy Color party icon (Prism's IconPointers, frame 0,
; 4 tiles LZ-decompressed into VRAM bank 0 $8000 + row * $80) as four 8x8 OBJ in shadow OAM entries row*4..+3, at
; cols 1-2 of the row's two lines, in OBJ palette <row>: white / the species' two colours (PokemonPalettes) / black.
; FadeToMenu cleared the sprites and disabled their updates; CloseSubmenu reloads the overworld's sprite tiles.
; in: bc = list base, d = N, e = first visible.  Preserves bc, de.
DEF wShadowOAM      EQU $C400
DEF wOBPals1        EQU $D040   ; WRAM bank 5 (SetPalettes copies 1 -> 2)
DEF wOBPals2        EQU $D0C0
DEF wRSTmpK         EQU $DC9A   ; save-block padding Prism never reads (docs/SELECTION_MECHANISM.md)
DEF wRSTmpSp        EQU $DC9B
DEF ICON_PTR_BANK   EQU $1C     ; 1C:77BE: e = species - 1 -> b = bank, hl = LZ icon, c = 8
DEF ICON_PTR_FUNC   EQU $77BE
DEF ROM_LZToVRAM    EQU $09F3   ; b = bank, hl = LZ source, de = VRAM, c = tiles
DEF MON_PALS        EQU $4C84   ; 02:4C84 + species * 8: normal colours (2 x RGB555), then shiny
DEF MON_PALS_BANK   EQU $02

RS_DrawIcons:
	push bc
	push de
	xor a
	ld [wRSTmpK], a
.loop:
	ld a, [wRSTmpK]
	add e
	cp d
	jr nc, .hide
	ld l, a
	ld h, 0
	add hl, bc
	ld a, [hl]
	ld [wRSTmpSp], a
	push bc
	push de
	dec a
	ld e, a
	ld d, 0
	rst $08
	db ICON_PTR_BANK
	dw ICON_PTR_FUNC            ; b = bank, hl = LZ icon
	ld a, [wRSTmpK]
	rrca                        ; de = $8000 + k * $80
	ld e, a
	and $7F
	add $80
	ld d, a
	ld a, e
	and $80
	ld e, a
	ld c, 4                     ; frame 0
	call ROM_LZToVRAM
	call RS_IconPal
	ld a, [wRSTmpK]
	call RS_IconOAM
	pop de
	pop bc
	jr .next
.hide:
	ld a, [wRSTmpK]
	call RS_IconHide
.next:
	ld a, [wRSTmpK]
	inc a
	ld [wRSTmpK], a
	cp RS_ROWS
	jr c, .loop
	ld a, 1
	ldh [hCGBPalUpdate], a
	pop de
	pop bc
	ret

; OBJ palette wRSTmpK = white, species colours, black, in both palette buffers (WRAM bank 5). wRSTmpK/Sp live in
; banked WRAM too ($DC9A), so everything is read BEFORE switching to bank 5.
RS_IconPal:
	ld a, [wRSTmpK]
	add a
	add a
	add a
	add LOW(wOBPals1)
	push af                     ; low byte of this palette's slot
	ld a, [wRSTmpSp]
	ld l, a
	ld h, 0
	add hl, hl
	add hl, hl
	add hl, hl
	ld de, MON_PALS
	add hl, de                  ; hl = 02:species colours
	ld a, MON_PALS_BANK
	call CMFarByte
	ld b, a
	inc hl
	ld a, MON_PALS_BANK
	call CMFarByte
	ld c, a
	inc hl
	ld a, MON_PALS_BANK
	call CMFarByte
	ld d, a
	inc hl
	ld a, MON_PALS_BANK
	call CMFarByte
	ld e, a
	pop af
	ld l, a
	ld h, HIGH(wOBPals1)
	ldh a, [rSVBK]
	push af
	ld a, 5
	ldh [rSVBK], a
	call .write
	ld a, l
	add LOW(wOBPals2) - LOW(wOBPals1) - 7     ; hl was slot + 7
	ld l, a
	call .write
	pop af
	ldh [rSVBK], a
	ret
.write:
	ld a, $FF
	ld [hl+], a
	ld a, $7F
	ld [hl+], a                 ; white
	ld a, b
	ld [hl+], a
	ld a, c
	ld [hl+], a
	ld a, d
	ld [hl+], a
	ld a, e
	ld [hl+], a
	xor a
	ld [hl+], a
	ld [hl], a                  ; black (hl = slot + 7)
	ret

; a = row k: shadow OAM entries 4k..4k+3 = the icon (y = line * 8 + 16, x = 16 / 24, tiles 8k.., palette k).
RS_IconOAM:
	ld c, a
	call RS_OAMSlot             ; hl = entry 4k
	ld a, c
	add a
	add a
	add a
	add a                       ; 16k
	add (RS_FIRST_ROW * 8) + 16
	ld d, a                     ; y of the top half
	ld a, c
	add a
	add a
	add a
	ld e, a                     ; first tile 8k
	ld b, 0                     ; tile offset 0..3
.ent:
	ld a, b
	and 2
	add a
	add a                       ; +8 for the bottom half
	add d
	ld [hl+], a                 ; y
	ld a, b
	and 1
	add a
	add a
	add a
	add 16
	ld [hl+], a                 ; x
	ld a, e
	add b
	ld [hl+], a                 ; tile
	ld a, c
	ld [hl+], a                 ; attr: palette k, VRAM bank 0
	inc b
	ld a, b
	cp 4
	jr c, .ent
	ret

; a = row k: hide its four entries (y = 0).
RS_IconHide:
	call RS_OAMSlot
	ld b, 4
	xor a
.h:
	ld [hl+], a
	inc hl
	inc hl
	inc hl
	dec b
	jr nz, .h
	ret

RS_OAMSlot:
	push af
	add a
	add a
	add a
	add a                       ; 16 bytes per row
	ld l, a
	ld h, HIGH(wShadowOAM)
	pop af
	ret

; leaving the screen: no icon left in shadow OAM (CloseSubmenu redraws the map's sprites). Keeps a/flags for the caller.
RS_HideIcons:
	push af
	ld a, 0
.k:
	push af
	call RS_IconHide
	pop af
	inc a
	cp RS_ROWS
	jr c, .k
	pop af
	ret

RosterTitleTail:
	db $E0, $B2, $7F, $B1, $AE, $B2, $B3, $A4, $B1, $50      ; "'s roster@"
RosterHintA:
	db $84, $B5, $AE, $AB, $B4, $B3, $A8, $AE, $AD, $B2, $7F, $A2, $AE, $B4, $AD, $B3, $50  ; "Evolutions count"
RosterHintB:
	db $B3, $AE, $AE, $E8, $7F, $7F, $81, $E3, $A1, $A0, $A2, $AA, $50                      ; "too.  B-back"

; Far byte read from home-bank code (the only place that may switch ROMX while it runs; CM_OnRoster
; lives in bank 118, so it cannot switch the bank under itself). The engine's own helper ($004B) needs
; the interrupt machinery, which the CPU-level unit tests run without.
; in: a = bank, hl = address.  out: a = byte.  Preserves bc, de, hl.
; GDMA to VRAM bank 1 (picker portraits, from WRAM bank 6 since 2026-12-26; home bank because it switches ROMX).
; in: a = ROM bank, hl = source (16-aligned), de = VRAM destination, c = 16-byte blocks - 1 (<= 64).
; Interrupts off, wait for LY = 144, transfer (49 tiles take ~0.4 ms of the 1.1 ms VBlank), interrupts back on: a
; transfer started at an arbitrary point after DelayFrame dropped whole tile rows (seen on the first redraw).
SECTION "CMPortraitDMAHome", ROM0[$3D60]
CMPortraitDMA::
	push bc
	ld b, a
	di
.wait_ly:
	ldh a, [$FF44]          ; rLY
	cp 144
	jr nz, .wait_ly
	ldh a, [$FF9D]
	push af
	ld a, b
	ldh [$FF9D], a
	ld [$2000], a
	ld a, 1
	ldh [$FF4F], a          ; rVBK
	ld a, h
	ldh [$FF51], a          ; rHDMA1-4: source, destination
	ld a, l
	ldh [$FF52], a
	ld a, d
	ldh [$FF53], a
	ld a, e
	ldh [$FF54], a
	ld a, c
	ldh [$FF55], a          ; rHDMA5, bit 7 clear: general-purpose DMA, done when this returns
	xor a
	ldh [$FF4F], a
	pop af
	ldh [$FF9D], a
	ld [$2000], a
	pop bc
	reti                    ; = ei; ret

SECTION "CMFarByteHome", ROM0[$3D40]
CMFarByte::
	push bc
	ld c, a
	ldh a, [$FF9D]          ; the engine's current-bank variable
	ld b, a
	ld a, c
	ldh [$FF9D], a
	ld [$2000], a
	ld c, [hl]
	ld a, b
	ldh [$FF9D], a
	ld [$2000], a
	ld a, c
	pop bc
	ret
