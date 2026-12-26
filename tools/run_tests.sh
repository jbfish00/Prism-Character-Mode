#!/bin/sh
# Build, then run every Character Mode test against the built ROM. Each test also has a
# --tamper negative control (must FAIL) listed after the positive runs.
cd "$(dirname "$0")/.."
PY=tools/emu_venv/bin/python3
tools/build.sh >/dev/null || exit 1
rc=0
for t in tools/tests/verify_hooks.py tools/unit_test_gate.py tools/unit_test_wildmon.py \
         tools/tests/test_select.py tools/tests/test_persist.py tools/tests/test_intro_persist.py \
         tools/tests/test_gift.py tools/tests/test_withdraw.py tools/tests/test_trade.py \
         tools/tests/test_catch_odds.py tools/tests/test_qol.py tools/tests/test_roster.py \
         tools/tests/test_legend.py tools/tests/test_vanilla_equiv.py tools/tests/test_live_catch.py tools/tests/test_fieldmenu.py tools/tests/test_live_species.py tools/tests/test_live_expshare.py tools/tests/test_egg.py tools/tests/test_linktrade.py tools/tests/test_live_obstacles.py tools/tests/test_relearner.py tools/tests/test_mart.py tools/tests/test_portraits.py tools/tests/test_options_default.py tools/tests/test_live_hpbar.py tools/tests/test_live_exprate.py tools/tests/test_live_owsprite.py tools/tests/test_player_art.py tools/tests/test_extras.py tools/tests/test_intro_hint.py tools/tests/test_kit.py tools/tests/test_behaviour_live.py tools/tests/test_legacy_live.py tools/tests/test_compat_live.py tools/tests/test_solo.py; do
  printf '%-45s ' "$t"
  if $PY "$t" >/tmp/prism_test.$$ 2>&1; then echo PASS; else echo FAIL; tail -5 /tmp/prism_test.$$; rc=1; fi
done
printf '%-45s ' "move best-version (2026-11-23)"
if python3 -I tools/apply_move_best.py --check build/prism_cm_noeffects.gbc build/prism_cm_nomovebest.gbc >/tmp/prism_test.$$ 2>&1; then echo PASS; else echo FAIL; tail -5 /tmp/prism_test.$$; rc=1; fi
printf '%-45s ' "behaviour cards batch 1 (2026-11-25)"
if python3 -I tools/tests/check_behaviour.py build/prism_cm.gbc --control build/prism_cm_nobeh.gbc >/tmp/prism_test.$$ 2>&1; then echo PASS; else echo FAIL; tail -5 /tmp/prism_test.$$; rc=1; fi
printf '%-45s ' "Pokemon Legacy (2026-11-28)"
if python3 -I tools/apply_legacy.py --check build/prism_cm_nocompat.gbc build/prism_cm_nolegacy.gbc >/tmp/prism_test.$$ 2>&1; then echo PASS; else echo FAIL; tail -5 /tmp/prism_test.$$; rc=1; fi
printf '%-45s ' "Legacy TM/tutor compat + egg moves (2026-11-29)"
if python3 -I tools/apply_compat.py --check build/prism_cm_noeffects.gbc build/prism_cm_nocompat.gbc >/tmp/prism_test.$$ 2>&1; then echo PASS; else echo FAIL; tail -5 /tmp/prism_test.$$; rc=1; fi
# Legacy move effects (2026-11-30): the older checks above read build/prism_cm_noeffects.gbc (= the shipping ROM minus the
# effect rows); this pins that: control = the previous release, exactly the row bytes differ, every row read back
printf '%-45s ' "Legacy move effects (2026-11-30)"
if python3 -I tools/tests/check_legacy_effects.py >/tmp/prism_test.$$ 2>&1; then echo PASS; else echo FAIL; tail -5 /tmp/prism_test.$$; rc=1; fi
# Solo Mode (2026-12-06): the CM_NO_SOLO build is the previous release, the Solo build differs only at the two StartBattle hooks + banks 118/119
printf '%-45s ' "Solo Mode (2026-12-06)"
if python3 -I tools/tests/check_solo.py >/tmp/prism_test.$$ 2>&1; then echo PASS; else echo FAIL; tail -5 /tmp/prism_test.$$; rc=1; fi
# Solo gifts tier (2026-12-08): the CM_NO_SOLOGIFTS build is the previous release (cfc38b14 with the base Flail / Reversal bands since 2026-12-21, 6 bytes = c371395e; 229e94ad with the 2026-12-23 art, a79b193e with the 2026-12-26 player art, e1ec0400 with the own colours) and the shipping build differs from it
printf '%-45s ' "Solo gifts tier control (2026-12-08)"
if [ "$(sha1sum < build/prism_cm_nosologifts.gbc | cut -c1-8)" = e1ec0400 ] && ! cmp -s build/prism_cm.gbc build/prism_cm_nosologifts.gbc; then echo PASS; else echo FAIL; rc=1; fi
# the character in every picture of the player (2026-12-26): sites, tables, art and masks on the ROM bytes
printf '%-45s ' "player art, static (2026-12-26)"
if python3 -I tools/tests/check_player_art.py >/tmp/prism_test.$$ 2>&1; then echo PASS; else echo FAIL; tail -5 /tmp/prism_test.$$; rc=1; fi
echo "--- negative controls (each must FAIL):"
for t in tools/tests/verify_hooks.py tools/tests/test_select.py tools/tests/test_persist.py tools/tests/test_gift.py \
         tools/tests/test_withdraw.py tools/tests/test_trade.py tools/tests/test_catch_odds.py tools/tests/test_qol.py tools/tests/test_roster.py \
         tools/tests/test_legend.py tools/tests/test_vanilla_equiv.py tools/tests/test_live_catch.py tools/tests/test_fieldmenu.py tools/tests/test_live_species.py tools/tests/test_live_expshare.py tools/tests/test_egg.py tools/tests/test_linktrade.py tools/tests/test_live_obstacles.py tools/tests/test_relearner.py tools/tests/test_mart.py tools/tests/test_portraits.py tools/tests/test_options_default.py tools/tests/test_live_hpbar.py tools/tests/test_live_exprate.py tools/tests/test_live_owsprite.py tools/tests/test_player_art.py tools/tests/test_extras.py tools/tests/test_intro_hint.py tools/tests/test_kit.py tools/tests/test_behaviour_live.py tools/tests/test_legacy_live.py tools/tests/test_compat_live.py tools/tests/test_solo.py; do
  printf '%-45s ' "$t --tamper"
  if $PY "$t" --tamper >/dev/null 2>&1; then echo "UNEXPECTED PASS"; rc=1; else echo "fails as it should"; fi
done
printf '%-45s ' "move best-version: unpatched control"
if python3 -I tools/apply_move_best.py --check build/prism_cm_nomovebest.gbc build/prism_cm_nomovebest.gbc >/dev/null 2>&1; then echo "UNEXPECTED PASS"; rc=1; else echo "fails as it should"; fi
printf '%-45s ' "crit +2: one inc c dropped (2026-11-24)"
python3 -I -c "import sys; b=bytearray(open('build/prism_cm.gbc','rb').read()); b[0x27966]=0; open('/tmp/prism_crit_t.$$.gbc','wb').write(b)"
if python3 -I tools/apply_move_best.py --check /tmp/prism_crit_t.$$.gbc build/prism_cm_nomovebest.gbc >/dev/null 2>&1; then echo "UNEXPECTED PASS"; rc=1; else echo "fails as it should"; fi
rm -f /tmp/prism_crit_t.$$.gbc
printf '%-45s ' "behaviour cards: the control build"
if python3 -I tools/tests/check_behaviour.py build/prism_cm_nobeh.gbc >/dev/null 2>&1; then echo "UNEXPECTED PASS"; rc=1; else echo "fails as it should"; fi
printf '%-45s ' "Legacy: the control build"
if python3 -I tools/apply_legacy.py --check build/prism_cm_nolegacy.gbc build/prism_cm_nolegacy.gbc >/dev/null 2>&1; then echo "UNEXPECTED PASS"; rc=1; else echo "fails as it should"; fi
for k in move stat evo_lower evo_add earlier add left_out pointer stray; do
  printf '%-45s ' "Legacy --tamper $k"
  if python3 -I tools/apply_legacy.py --check build/prism_cm_nocompat.gbc build/prism_cm_nolegacy.gbc --tamper $k >/dev/null 2>&1; then echo "UNEXPECTED PASS"; rc=1; else echo "fails as it should"; fi
done
printf '%-45s ' "compat: the control build"
if python3 -I tools/apply_compat.py --check build/prism_cm_nocompat.gbc build/prism_cm_nocompat.gbc >/dev/null 2>&1; then echo "UNEXPECTED PASS"; rc=1; else echo "fails as it should"; fi
for k in tmbit oldbit extrabit eggptr eggmove otherptr; do
  printf '%-45s ' "compat --tamper $k"
  if python3 -I tools/apply_compat.py --check build/prism_cm_noeffects.gbc build/prism_cm_nocompat.gbc --tamper $k >/dev/null 2>&1; then echo "UNEXPECTED PASS"; rc=1; else echo "fails as it should"; fi
done
for k in 1 2 3 4 5; do
  printf '%-45s ' "Solo Mode static --tamper $k"
  if python3 -I tools/tests/check_solo.py --tamper $k >/dev/null 2>&1; then echo "UNEXPECTED PASS"; rc=1; else echo "fails as it should"; fi
done
for k in site row colour mask arm back front stray; do
  printf '%-45s ' "player art, static --tamper $k"
  if python3 -I tools/tests/check_player_art.py --tamper $k >/dev/null 2>&1; then echo "UNEXPECTED PASS"; rc=1; else echo "fails as it should"; fi
done
printf '%-45s ' "Legacy move effects --tamper"
if python3 -I tools/tests/check_legacy_effects.py --tamper >/dev/null 2>&1; then echo "UNEXPECTED PASS"; rc=1; else echo "fails as it should"; fi
rm -f /tmp/prism_test.$$
exit $rc
