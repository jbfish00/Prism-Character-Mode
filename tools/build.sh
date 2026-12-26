#!/bin/sh
# Build the Character Mode overlay onto the base ROM -> build/prism_cm.gbc (+ .sym, .map).
# A second image, build/prism_cm_test.gbc, adds the test-only drivers (-DCM_TEST); it is what the
# statistical tests use and is never distributed.
set -e
cd "$(dirname "$0")/.."
python3 tools/character_mode/emit_select.py >/dev/null
python3 tools/character_mode/emit_mart_evo.py >/dev/null
python3 -I tools/solo_dex.py >/dev/null      # Solo Mode tables (src/solo_data.asm, docs/SOLO_DEX.md)
BASE="rom/Pokemon Prism (v0.95 build 254 Hotfix 5).gbc"
tools/bin/rgbasm -o build/character_mode.o src/character_mode.asm
tools/bin/rgblink -O "$BASE" -o build/prism_cm.gbc \
  -n build/prism_cm.sym -m build/prism_cm.map build/character_mode.o
tools/bin/rgbasm -DCM_TEST=1 -o build/character_mode_test.o src/character_mode.asm
tools/bin/rgblink -O "$BASE" -o build/prism_cm_test.gbc \
  -n build/prism_cm_test.sym -m build/prism_cm_test.map build/character_mode_test.o
tools/bin/rgbasm -DCM_TEST=1 -DCM_NO_EGGRELEARN=1 -o build/character_mode_test_noegg.o src/character_mode.asm
tools/bin/rgblink -O "$BASE" -o build/prism_cm_test_noegg.gbc \
  -n build/prism_cm_test_noegg.sym build/character_mode_test_noegg.o     # control: vanilla relearner list
tools/bin/rgbasm -DCM_TEST=1 -DCM_NO_MART=1 -o build/character_mode_test_nomart.o src/character_mode.asm
tools/bin/rgblink -O "$BASE" -o build/prism_cm_test_nomart.gbc \
  -n build/prism_cm_test_nomart.sym build/character_mode_test_nomart.o     # control: the Marts' own lists
tools/bin/rgbasm -DCM_TEST=1 -DCM_NO_ANYLEVEL=1 -o build/character_mode_test_nolv.o src/character_mode.asm
tools/bin/rgblink -O "$BASE" -o build/prism_cm_test_nolv.gbc \
  -n build/prism_cm_test_nolv.sym build/character_mode_test_nolv.o     # control: the relearner's level cut
tools/bin/rgbasm -DCM_NO_EXTRAS=1 -o build/character_mode_noextras.o src/character_mode.asm
tools/bin/rgblink -O "$BASE" -o build/prism_cm_noextras.gbc \
  -n build/prism_cm_noextras.sym build/character_mode_noextras.o     # control: the old Roster-only START row
tools/bin/rgbasm -DCM_NO_INTROHINT=1 -o build/character_mode_nointro.o src/character_mode.asm
tools/bin/rgblink -O "$BASE" -o build/prism_cm_nointro.gbc \
  -n build/prism_cm_nointro.sym build/character_mode_nointro.o     # control: no wild-intro roster hint
tools/bin/rgbasm -DCM_NO_KIT=1 -o build/character_mode_nokit.o src/character_mode.asm
tools/bin/rgblink -O "$BASE" -o build/prism_cm_nokit.gbc \
  -n build/prism_cm_nokit.sym build/character_mode_nokit.o     # control: no starter kit (Bicycle)
tools/bin/rgbasm -DCM_NO_BEHAVIOUR=1 -o build/character_mode_nobeh.o src/character_mode.asm
tools/bin/rgblink -O "$BASE" -o build/prism_cm_nobeh.gbc \
  -n build/prism_cm_nobeh.sym build/character_mode_nobeh.o     # control: no behaviour cards (= the previous release)
tools/bin/rgbasm -DCM_NO_SOLO=1 -o build/character_mode_nosolo.o src/character_mode.asm
tools/bin/rgblink -O "$BASE" -o build/prism_cm_nosolo.gbc \
  -n build/prism_cm_nosolo.sym build/character_mode_nosolo.o     # control: no Solo Mode (= the previous release 95aa2b66 after every post-link step)
tools/bin/rgbasm -DCM_NO_SOLOGIFTS=1 -o build/character_mode_nosologifts.o src/character_mode.asm
tools/bin/rgblink -O "$BASE" -o build/prism_cm_nosologifts.gbc \
  -n build/prism_cm_nosologifts.sym build/character_mode_nosologifts.o     # control: no Solo gifts tier (2026-12-08; = the previous release cfc38b14 after every post-link step)
tools/bin/rgbasm -DCM_NO_PLAYERART=1 -o build/character_mode_noplayerart.o src/character_mode.asm
tools/bin/rgblink -O "$BASE" -o build/prism_cm_noplayerart.gbc \
  -n build/prism_cm_noplayerart.sym build/character_mode_noplayerart.o     # control: Prism's own bike, surf, fishing, field-move, back, card pictures (2026-12-26)
# move best-version (2026-11-23): post-link data edits on every variant; prism_cm_nomovebest.gbc keeps the old table (control)
cp build/prism_cm.gbc build/prism_cm_nomovebest.gbc
python3 -I tools/apply_move_best.py build/prism_cm.gbc build/prism_cm_test.gbc build/prism_cm_test_noegg.gbc \
  build/prism_cm_test_nomart.gbc build/prism_cm_test_nolv.gbc build/prism_cm_noextras.gbc build/prism_cm_nointro.gbc \
  build/prism_cm_nokit.gbc build/prism_cm_nobeh.gbc build/prism_cm_nosolo.gbc \
  build/prism_cm_nosologifts.gbc build/prism_cm_noplayerart.gbc
# Pokemon Legacy (2026-11-28, tools/apply_legacy.py): post-link, stacked on the best-version move values, on every variant
# but the best-version control; prism_cm_nolegacy.gbc = the build without it (= the previous release, the check's control)
cp build/prism_cm.gbc build/prism_cm_nolegacy.gbc
python3 -I tools/apply_legacy.py build/prism_cm.gbc build/prism_cm_test.gbc build/prism_cm_test_noegg.gbc \
  build/prism_cm_test_nomart.gbc build/prism_cm_test_nolv.gbc build/prism_cm_noextras.gbc build/prism_cm_nointro.gbc \
  build/prism_cm_nokit.gbc build/prism_cm_nobeh.gbc build/prism_cm_nosolo.gbc \
  build/prism_cm_nosologifts.gbc build/prism_cm_noplayerart.gbc
# Legacy TM/HM/tutor compat + egg moves (2026-11-29, tools/apply_compat.py): post-link after apply_legacy, same variants;
# prism_cm_nocompat.gbc = the build without it (= the previous release c98c70d1, the check's control)
cp build/prism_cm.gbc build/prism_cm_nocompat.gbc
python3 -I tools/apply_compat.py build/prism_cm.gbc build/prism_cm_test.gbc build/prism_cm_test_noegg.gbc \
  build/prism_cm_test_nomart.gbc build/prism_cm_test_nolv.gbc build/prism_cm_noextras.gbc build/prism_cm_nointro.gbc \
  build/prism_cm_nokit.gbc build/prism_cm_nobeh.gbc build/prism_cm_nosolo.gbc \
  build/prism_cm_nosologifts.gbc build/prism_cm_noplayerart.gbc
# Legacy move effects (2026-11-30, tools/apply_legacy_effects.py, user ruling: the recommended verdicts): post-link after
# apply_compat, same variants; prism_cm_noeffects.gbc = the build without it (= the previous release 596af8f0, the control)
cp build/prism_cm.gbc build/prism_cm_noeffects.gbc
python3 -I tools/apply_legacy_effects.py build/prism_cm.gbc build/prism_cm_test.gbc build/prism_cm_test_noegg.gbc \
  build/prism_cm_test_nomart.gbc build/prism_cm_test_nolv.gbc build/prism_cm_noextras.gbc build/prism_cm_nointro.gbc \
  build/prism_cm_nokit.gbc build/prism_cm_nobeh.gbc build/prism_cm_nosolo.gbc \
  build/prism_cm_nosologifts.gbc build/prism_cm_noplayerart.gbc
sha1sum build/prism_cm.gbc
