# Pokémon Prism: move, ability and stat changes

> **Generated 2026-11-27** from the repo manifests by `make_change_docs.py`. Sections 1-4 are in the shipped release (section 4 = the Pokémon Legacy balance pass, Prism-Character-Mode, build c98c70d1).
>
> Status: batch 1 + GBC never-miss pushed (Prism e676684).

The change sets here apply with Character Mode on or off (they change the game's move data). Source manifest: `Prism-Character-Mode/tools/character_mode/move_changes.json`.

## 1. Move values

Every move the hack changed is raised to the best value any generation gave it (accuracy, PP, power, effect chance, priority, type). **141 moves changed**: 23 power, 112 pp, 13 accuracy, 27 effect %, 13 type edits. Cells read old → new.

| Move | Power | PP | Accuracy | Effect % | Type |
|---|---|---|---|---|---|
| Double Slap |  |  |  |  | Fairy → Normal |
| Zen Headbutt |  | 15 → 16 |  |  |  |
| Fire Punch |  | 15 → 16 |  | 10 → 30 |  |
| Ice Punch |  | 15 → 16 |  | 10 → 30 |  |
| Thunder Punch |  | 15 → 16 |  | 10 → 30 |  |
| Draining Kiss |  | 10 → 15 |  |  |  |
| Iron Defense |  | 15 → 20 |  |  |  |
| Swords Dance |  | 20 → 30 |  |  | Fighting → Normal |
| Fly |  | 15 → 16 |  |  |  |
| Bug Buzz |  | 10 → 12 |  | 10 → 20 |  |
| Flare Blitz |  | 15 → 16 |  | 10 → 20 |  |
| Brave Bird |  | 15 → 16 |  |  |  |
| Tackle | 40 → 50 |  |  |  |  |
| Body Slam |  | 15 → 16 |  |  |  |
| Double-Edge |  | 15 → 16 |  |  |  |
| Poison Sting | 15 → 30 |  |  | 30 → 50 |  |
| Aura Sphere | 80 → 90 |  |  |  |  |
| Pin Missile |  |  | 95 → 100 |  |  |
| Leer |  |  |  |  | Dark → Normal |
| Sing |  | 15 → 16 |  |  |  |
| Dragon Pulse | 85 → 90 | 10 → 12 | 100 → 101 |  |  |
| Disable |  |  |  |  | Dark → Normal |
| Acid |  |  |  | 10 → 33 |  |
| Ember |  |  |  | 10 → 30 |  |
| Flamethrower | 90 → 95 | 15 → 16 |  | 10 → 20 |  |
| Hydro Pump | 110 → 120 | 5 → 8 | 80 → 85 |  |  |
| Surf | 90 → 95 | 15 → 16 |  |  |  |
| Ice Beam | 90 → 95 | 10 → 12 |  | 10 → 20 |  |
| Blizzard | 110 → 120 | 5 → 8 | 70 → 90 | 10 → 30 |  |
| Bubble Beam |  |  |  | 10 → 33 |  |
| Hyper Beam |  | 5 → 8 |  |  |  |
| Drain Punch |  | 10 → 12 |  |  |  |
| Absorb | 20 → 40 |  |  |  |  |
| Mega Drain | 40 → 75 |  |  |  |  |
| Leech Seed |  | 10 → 12 |  |  |  |
| Growth |  | 20 → 40 |  |  | Normal → Grass |
| Solar Beam | 120 → 200 | 10 → 12 |  |  |  |
| Poison Powder |  |  | 75 → 80 |  |  |
| Stun Spore |  |  | 75 → 80 |  |  |
| Sleep Powder |  | 15 → 20 | 75 → 80 |  |  |
| Hyper Voice |  | 10 → 12 |  |  |  |
| Fire Spin |  | 15 → 16 |  |  |  |
| Thunder Shock |  |  |  | 10 → 30 |  |
| Thunderbolt | 90 → 95 | 15 → 16 |  | 10 → 20 |  |
| Thunder Wave |  |  | 90 → 100 |  |  |
| Thunder | 110 → 120 | 10 → 12 | 70 → 75 |  |  |
| Earthquake |  | 10 → 12 |  |  |  |
| Dig | 80 → 100 | 10 → 12 |  |  |  |
| Toxic |  | 10 → 12 |  |  |  |
| Psychic |  | 10 → 12 |  | 10 → 33 |  |
| Hypnosis |  |  | 60 → 70 |  |  |
| Night Shade |  | 15 → 16 |  |  |  |
| Energy Ball |  | 10 → 12 |  | 10 → 20 |  |
| Double Team |  | 15 → 16 |  |  |  |
| Recover |  | 5 → 20 |  |  | Psychic → Normal |
| Minimize |  | 10 → 20 |  |  |  |
| Smokescreen |  |  |  |  | Poison → Normal |
| Confuse Ray |  | 10 → 12 |  |  |  |
| Head Smash |  | 5 → 8 |  |  |  |
| Barrier |  | 20 → 30 |  |  |  |
| Astonish |  | 15 → 25 |  |  |  |
| Mirror Move |  |  | 100 → 101 |  | Normal → Flying |
| Self-Destruct |  | 5 → 8 |  |  |  |
| Sludge |  |  |  | 30 → 40 |  |
| Thunder Fang |  | 15 → 16 |  | 10 → 20 |  |
| Fire Blast | 110 → 120 | 5 → 8 |  | 10 → 30 |  |
| Waterfall |  | 15 → 16 |  |  |  |
| Flash Cannon |  | 10 → 12 |  | 10 → 20 |  |
| Will-O-Wisp |  | 15 → 16 |  |  |  |
| Soft-Boiled |  | 5 → 10 |  |  |  |
| High Jump Kick |  | 10 → 20 |  |  |  |
| Seed Bomb |  | 15 → 16 |  |  |  |
| Leech Life | 20 → 80 |  |  |  |  |
| Sky Attack | 140 → 200 | 5 → 8 |  |  |  |
| Transform |  | 10 → 12 |  |  |  |
| Bubble |  |  |  | 10 → 33 |  |
| Dizzy Punch |  |  |  |  | Fairy → Normal |
| Acid Armor |  | 20 → 40 |  |  |  |
| Night Slash |  | 15 → 20 |  |  |  |
| Explosion |  | 5 → 8 |  |  |  |
| Poison Jab |  | 15 → 20 |  |  |  |
| Rest |  | 5 → 10 |  |  |  |
| Rock Slide |  | 10 → 12 |  |  |  |
| Meteor Mash | 90 → 100 | 10 → 12 |  |  |  |
| Tri Attack |  | 10 → 12 |  | 20 → 30 |  |
| Dragon Claw |  | 15 → 16 |  |  |  |
| Slash | 70 → 80 |  |  |  |  |
| Substitute |  | 10 → 12 |  |  |  |
| Struggle |  | 1 → 10 |  |  |  |
| Wild Charge |  | 15 → 16 |  |  |  |
| X-Scissor |  | 15 → 16 |  |  |  |
| Mind Reader |  |  |  |  | Psychic → Normal |
| Flame Wheel |  |  |  | 10 → 30 |  |
| Iron Head |  | 15 → 16 |  |  |  |
| Curse |  | 10 → 12 |  |  | Normal → Ghost |
| Flail |  | 15 → 16 |  |  |  |
| Reversal |  | 15 → 16 |  |  |  |
| Spite |  | 10 → 12 |  |  |  |
| Powder Snow |  |  |  | 10 → 30 |  |
| Scary Face |  | 10 → 12 |  |  |  |
| Sweet Kiss |  | 10 → 12 |  |  |  |
| Belly Drum |  | 10 → 12 |  |  |  |
| Sludge Bomb |  | 10 → 12 |  |  |  |
| Mud-Slap | 20 → 30 | 10 → 20 |  |  |  |
| Zap Cannon |  | 5 → 8 |  |  |  |
| Destiny Bond |  | 5 → 8 |  |  |  |
| Perish Song |  | 5 → 8 |  |  |  |
| Icy Wind | 55 → 60 | 15 → 20 |  |  |  |
| Air Slash |  | 15 → 20 |  |  |  |
| Dark Pulse |  | 15 → 16 | 100 → 101 |  |  |
| Earth Power |  | 10 → 12 |  | 10 → 20 |  |
| Outrage |  | 10 → 15 |  |  |  |
| Giga Drain |  | 10 → 12 |  |  |  |
| Endure |  | 10 → 12 |  |  |  |
| Rollout | 30 → 60 |  |  |  |  |
| Swagger |  | 15 → 16 | 85 → 90 |  |  |
| Mean Look |  | 5 → 8 |  |  | Dark → Normal |
| Attract |  | 15 → 16 |  |  |  |
| Sleep Talk |  | 10 → 12 |  |  |  |
| Heal Bell |  | 5 → 8 |  |  |  |
| Dynamic Punch |  | 5 → 8 |  |  |  |
| Megahorn |  | 10 → 12 |  |  |  |
| Encore |  | 5 → 8 |  |  |  |
| Sweet Scent |  |  |  |  | Grass → Normal |
| Iron Tail |  | 15 → 16 |  |  |  |
| Morning Sun |  | 5 → 8 |  |  |  |
| Synthesis |  | 5 → 8 |  |  |  |
| Moonlight |  | 5 → 8 |  |  |  |
| Cross Chop |  | 5 → 8 |  |  |  |
| Twister |  | 20 → 25 |  |  |  |
| Rain Dance |  | 5 → 8 |  |  |  |
| Sunny Day |  | 5 → 8 |  |  |  |
| Crunch |  | 15 → 16 |  |  |  |
| Shadow Claw |  | 15 → 16 |  |  |  |
| Extreme Speed |  | 5 → 8 |  |  |  |
| Ancient Power |  | 5 → 15 |  | 10 → 20 |  |
| Shadow Ball |  | 15 → 16 |  |  |  |
| Future Sight |  | 10 → 15 |  |  |  |
| Rock Smash |  | 15 → 20 |  |  |  |
| Moonblast |  | 15 → 16 |  |  |  |
| Play Rough |  | 10 → 12 |  | 10 → 20 |  |

## 2. Critical hits and move properties

**High critical-hit ratio (+2 stages):** 9 moves: Karate Chop, Razor Leaf, Sky Attack, Night Slash, Slash, Aeroblast, Psycho Cut, Cross Chop, Shadow Claw.

**Properties:**

_none_

## 3. Behaviour changes (moves and abilities)

**pinned by tools/tests/check_behaviour.py at e676684 (13 checks)**

| Card | Kind | What it does |
|---|---|---|
| Dragon Pulse / Dark Pulse never miss (Gen III-V) | move | (no plain-words text in card_histories.txt; see the engine design doc) |
| Disable (Gen IV) | move | Gen I: disables a random move for 0-7 turns. Gen II: the target's last move, 1-7 turns. Gen III: 2-5 turns. Gen IV: 4-7 turns. Gen V onward: exactly 4 turns. Longest is Gen IV. |
| Encore (Gen IV) | move | Duration: Gen II-III 3-6 turns. Gen IV 4-8 turns. Gen V-VI 3 turns. Gen VII onward 3 turns. Longest is Gen IV. |
| Protect (Gen IV) | move | Chance when used repeatedly. Gen II: halves each time. Gen III: halves for three uses, then erratic. Gen IV-V: halves each time, floor 1/8. Gen VI onward: drops to 1/3 each time. Gen II and IV-V keep the best odds. |
| Wrap (Gen VI-VII) | move | Gen I: the target cannot act at all for 2-5 turns while the user is locked into the move. Gen II-IV: 2-5 turns, target can't switch, loses 1/16 HP per turn. Gen V: 4-5 turns. Gen VI onward: 4-5 turns at 1/8 HP per turn. Gen I's full lock is far stronger but is a different mechanic. |
| Roar (Gen V-IX) | move | Same history as Whirlwind. Gen I does nothing; Gen II fails if the user moves first; Gen III-IV can fail against higher-level targets; Gen V onward always works (except Ingrain/Suction Cups). |
| Flail (Gen IV) | move | Power table by remaining HP. Gen IV uses slightly wider HP bands for each tier, so it gives the higher power at more HP values. Gen II has no damage roll and can't crit; Gen III onward can crit. |

**Not done yet in this engine:** Sweet Scent -2 evasion, Astonish / Body Slam vs Minimize, Blizzard in hail, Dream Eater through Substitute, Growth Gen V, Rapid Spin +1 Speed, and the logic cards (Conversion, Conversion 2, Future Sight, Heal Bell, Mirror Move, Roar, Sleep Talk, Teleport). (PRISM.md)

## 4. Pokémon Legacy balance pass (in the release)

Everything below is the Pokémon Legacy balance pass (`game_plans/legacy_balance_2026-11-26/`), applied on top of the best-version values above (Prism-Character-Mode, build c98c70d1). Rows the engine could not hold are listed as left out.

### Pokémon Legacy move values (61 moves)

`from` is the value in the release plus the best-version tier above; Legacy values below the hack's are not applied.

| Move | Power | PP | Accuracy | Effect % | Type |
|---|---|---|---|---|---|
| Double Slap | 15 → 20 | 10 → 35 | 85 → 100 |  | Normal → Fairy |
| Zen Headbutt | 80 → 85 |  | 90 → 95 |  |  |
| Cut | 50 → 60 |  | 95 → 100 |  | Normal → Bug |
| Fly |  |  | 95 → 100 |  |  |
| Wrap | 15 → 30 |  | 90 → 100 |  |  |
| Take Down | 90 → 95 |  | 85 → 100 |  |  |
| Poison Sting | 30 → 35 |  |  |  |  |
| Pin Missile |  | 20 → 30 |  |  |  |
| Supersonic |  |  | 55 → 70 |  |  |
| Dragon Pulse |  | 12 → 15 |  |  |  |
| Acid | 40 → 65 |  |  |  |  |
| Hydro Pump |  | 8 → 10 |  |  |  |
| Ice Beam |  | 12 → 15 |  |  |  |
| Mega Drain |  | 15 → 25 |  |  |  |
| PoisonPowder |  |  | 80 → 90 |  |  |
| Hyper Voice | 90 → 100 |  |  |  |  |
| Fire Spin |  |  | 85 → 100 |  |  |
| Thunder |  |  | 75 → 85 |  |  |
| Rock Throw |  | 15 → 25 | 90 → 95 |  |  |
| Dig |  | 12 → 20 |  |  |  |
| Psychic |  | 12 → 15 |  |  |  |
| Rage | 20 → 60 |  |  |  |  |
| Energy Ball |  | 12 → 15 |  |  |  |
| Head Smash |  |  | 80 → 85 |  |  |
| Astonish | 30 → 50 |  |  |  |  |
| Lick | 30 → 40 |  |  |  |  |
| Smog | 30 → 40 |  | 70 → 100 |  |  |
| Sludge | 65 → 90 |  |  |  |  |
| Flash Cannon | 80 → 90 | 12 → 15 |  |  |  |
| Leech Life |  | 15 → 25 |  |  |  |
| Sky Attack |  | 8 → 10 |  |  |  |
| Dizzy Punch |  | 10 → 20 |  |  |  |
| Night Slash | 70 → 75 |  |  |  |  |
| Signal Beam | 75 → 85 |  |  |  |  |
| Rock Slide | 75 → 80 | 12 → 15 | 90 → 95 |  |  |
| Meteor Mash |  |  | 90 → 95 |  |  |
| Tri Attack | 80 → 85 | 12 → 15 |  |  |  |
| Dragon Claw | 80 → 90 |  |  |  |  |
| X-Scissor | 80 → 85 |  |  |  |  |
| Flame Wheel | 60 → 65 |  |  |  |  |
| Aeroblast |  | 5 → 10 |  |  |  |
| Mach Punch | 40 → 50 |  |  |  |  |
| Feint Attack | 60 → 70 |  |  |  |  |
| Sludge Bomb | 90 → 95 | 12 → 15 |  |  |  |
| Zap Cannon |  | 8 → 10 | 50 → 70 |  |  |
| Icy Wind | 60 → 65 |  | 95 → 100 |  |  |
| Giga Drain |  | 12 → 15 |  |  |  |
| Steel Wing | 70 → 75 |  | 90 → 100 |  |  |
| Psycho Cut | 70 → 75 |  |  |  |  |
| Sacred Fire |  | 5 → 10 |  |  |  |
| DynamicPunch |  | 8 → 10 | 50 → 70 |  |  |
| DragonBreath | 60 → 70 |  |  |  |  |
| Iron Tail |  |  | 75 → 90 |  |  |
| Metal Claw | 50 → 70 |  | 95 → 100 | 10 → 20 |  |
| Cross Chop |  | 8 → 10 | 80 → 90 |  |  |
| Twister | 40 → 70 |  |  |  |  |
| Rain Dance |  | 8 → 10 |  |  |  |
| Sunny Day |  | 8 → 10 |  |  |  |
| ExtremeSpeed |  | 8 → 15 |  |  |  |
| Rock Smash | 40 → 60 |  |  |  |  |
| Play Rough |  | 12 → 15 | 90 → 100 |  |  |

**Move effects NOT applied (9; Legacy candidates left for a later tier):**

- Hyper Voice: status:Confusion 30% (emerald L.)
- Sky Attack: one-turn (emerald L.)
- Sky Attack: one-turn (crystal L.)
- Sky Attack: one turn (no charge), no retype, keep 200/90 and current flinch/crit (user note)
- Sky Attack: one-turn (yellow L.)
- Dizzy Punch: status:Confusion 10% (yellow L.)
- Rock Slide: flinch 10% (yellow L.)
- Power Gem: stat:Special Defense-1 20% (xy L.)
- Crunch: defence drop matches Dark's category in this game (user note)

**Skipped (1):** Night Shade (power 1 is a placeholder (fixed/variable damage); Legacy yellow power 60 not applied)

### base stat changes (80 species)

Species Legacy changed get Legacy's per-stat delta on the hack's own line; a hack-customised line keeps the higher of each stat (user ruling 2026-11-26).

<details><summary>Show the stat table</summary>

| Species | Changes |
|---|---|
| Butterfree | HP 60 → 70, Atk 45 → 35, Def 50 → 60, SpD 80 → 90 |
| Pidgeotto | SpA 50 → 55, SpD 50 → 55 |
| Pidgeot | SpA 70 → 80, SpD 70 → 80 |
| Fearow | Atk 90 → 95, Spe 100 → 105 |
| Vulpix | HP 38 → 48, Def 40 → 45, Spe 65 → 75, SpA 50 → 61, SpD 65 → 70 |
| Ninetales | HP 73 → 78, Atk 76 → 71, Def 75 → 80, SpA 81 → 91 |
| Jigglypuff | Def 20 → 30, SpA 45 → 55, SpD 25 → 30 |
| Wigglytuff | Def 45 → 60, SpA 85 → 90, SpD 50 → 60 |
| Paras | HP 35 → 55, Def 55 → 60, SpD 55 → 60 |
| Parasect | HP 60 → 85, Atk 95 → 100, Def 80 → 90, SpD 80 → 90 |
| Venomoth | Atk 65 → 75, Spe 90 → 100, SpA 90 → 95 |
| Victreebel | Atk 105 → 120, Spe 70 → 75, SpA 100 → 115, SpD 70 → 60 |
| Golem | SpD 65 → 75 |
| Ponyta | Spe 90 → 100 |
| Rapidash | Spe 105 → 115 |
| Onix | HP 35 → 45, Atk 45 → 55 |
| Exeggutor | Atk 95 → 85, SpD 75 → 95 |
| Hitmonlee | Atk 120 → 125, Spe 87 → 97 |
| Hitmonchan | Atk 105 → 115, Def 79 → 84 |
| Weezing | HP 65 → 75 |
| Rhyhorn | HP 80 → 90, SpD 30 → 40 |
| Seaking | Atk 92 → 102, Spe 68 → 78 |
| Flareon | HP 65 → 95, SpA 95 → 65 |
| Articuno | Atk 85 → 75, SpA 95 → 105 |
| Furret | Atk 76 → 86, Def 64 → 74 |
| Ariados | HP 70 → 75, Atk 90 → 100, SpA 60 → 70, SpD 70 → 80 |
| Chinchou | SpA 56 → 66 |
| Lanturn | SpA 76 → 86 |
| Igglybuff | Def 15 → 20 |
| Togetic | HP 55 → 65 |
| Natu | Spe 70 → 75 |
| Xatu | Spe 95 → 105 |
| Ursaring | Atk 130 → 140, Def 75 → 80, SpA 75 → 55, SpD 75 → 80 |
| Slugma | HP 40 → 50, Atk 40 → 70, Def 40 → 60, SpD 40 → 60 |
| Magcargo | HP 60 → 70, Atk 50 → 80, Def 120 → 130, SpA 90 → 100, SpD 80 → 90 |
| Hitmontop | Def 95 → 100, Spe 70 → 80 |
| Ludicolo | HP 80 → 90, SpA 90 → 100 |
| Swellow | SpA 75 → 100 |
| Kirlia | HP 38 → 43, Atk 35 → 40, Def 35 → 40, SpA 65 → 75, SpD 55 → 65 |
| Masquerain | Spe 80 → 100, SpA 100 → 120 |
| Loudred | SpA 71 → 76 |
| Exploud | HP 104 → 114, Def 63 → 73, SpA 91 → 101 |
| Makuhita | HP 72 → 82, Def 30 → 40, SpD 30 → 40 |
| Sableye | HP 50 → 70, Def 75 → 95, Spe 50 → 40, SpD 65 → 95 |
| Mawile | Atk 85 → 95, Def 85 → 95, SpD 55 → 65 |
| Volbeat | HP 65 → 70, Atk 73 → 78, SpA 47 → 97, SpD 85 → 75 |
| Illumise | HP 65 → 80, Def 75 → 95, SpD 85 → 100 |
| Wailmer | Spe 60 → 55, SpA 70 → 85 |
| Wailord | Def 45 → 50, Spe 60 → 45, SpA 90 → 115, SpD 45 → 50 |
| Numel | HP 60 → 70 |
| Camerupt | HP 70 → 90, Atk 100 → 105, Spe 40 → 30, SpA 105 → 110 |
| Torkoal | SpA 85 → 95 |
| Vibrava | HP 50 → 60, Atk 70 → 80, Def 50 → 60, Spe 70 → 80, SpA 50 → 70, SpD 50 → 60 |
| Flygon | SpA 80 → 90 |
| Cacnea | HP 50 → 60, Atk 85 → 70, Def 40 → 55, Spe 35 → 25, SpD 40 → 45 |
| Cacturne | HP 70 → 100, Atk 115 → 80, Def 60 → 90, Spe 55 → 35, SpD 60 → 80 |
| Swablu | HP 45 → 60 |
| Altaria | HP 75 → 85 |
| Lunatone | HP 90 → 110, SpA 95 → 105 |
| Solrock | Atk 95 → 105, Spe 70 → 90 |
| Armaldo | SpA 70 → 60, SpD 80 → 90 |
| Banette | HP 64 → 74, SpA 83 → 93 |
| Chimecho | HP 75 → 85, Def 80 → 90, SpA 95 → 100, SpD 90 → 100 |
| Absol | Spe 75 → 95 |
| Snorunt | HP 50 → 60, Atk 50 → 60, Def 50 → 60, Spe 50 → 60, SpA 50 → 60, SpD 50 → 60 |
| Glalie | HP 80 → 85, Atk 80 → 85, Def 80 → 85, Spe 80 → 85, SpA 80 → 85, SpD 80 → 85 |
| Relicanth | Atk 90 → 110 |
| Shinx | HP 45 → 50, Atk 65 → 70, SpA 40 → 30 |
| Luxio | HP 60 → 70, Atk 85 → 90, SpA 60 → 45 |
| Luxray | HP 80 → 90, Atk 120 → 130, SpA 95 → 75 |
| Rampardos | HP 97 → 107, Spe 58 → 63, SpA 65 → 60 |
| Bastiodon | HP 60 → 80, Spe 30 → 20 |
| Drifloon | Atk 50 → 40, SpA 60 → 70 |
| Drifblim | Atk 80 → 60, SpA 90 → 110 |
| Lopunny | Atk 76 → 81, Spe 105 → 130, SpA 54 → 44 |
| Mismagius | Spe 105 → 110, SpA 105 → 110, SpD 105 → 110 |
| Chingling | SpA 65 → 70 |
| Spiritomb | Atk 92 → 108, Spe 35 → 23, SpA 92 → 108 |
| Dusknoir | HP 45 → 65, Atk 100 → 110, Def 135 → 130, Spe 45 → 25, SpD 135 → 130 |
| Froslass | HP 70 → 75, Atk 80 → 85, Def 70 → 75, Spe 110 → 115, SpA 80 → 85, SpD 70 → 75 |

</details>

Not built yet: 92 Mega / form stat rows.

### species ability changes (0 slots)


### learnset changes (52 moves added, 813 moves learned earlier)

Moves this engine lacks (skipped): 1345 entries across 277 moves.
<details><summary>Show the learnset changes</summary>

| Species | Added | Earlier |
|---|---|---|
| Spearow | Focus Energy L7 | Leer L22→L4, Aerial Ace L19→L15, Mirror Move L34→L18, Drill Peck L43→L24 |
| Jigglypuff | Charm L7 | Defense Curl L10→L3, Double Slap L19→L8, Rollout L13→L12, Play Rough L43→L33, Hyper Voice L40→L36, Moonblast L52→L51 |
| Wigglytuff | Charm L7 | Rollout L13→L12, Hyper Voice L40→L36, Moonblast L52→L51 |
| Golbat | Supersonic L5 | Confuse Ray L41→L17, Haze L57→L34 |
| Paras | Absorb L3 | Stun Spore L13→L6, Mega Drain L16→L13, Growth L40→L15, Giga Drain L37→L26, Seed Bomb L49→L34 |
| Venomoth | Confusion L7, Poison Powder L9 | Zen Headbutt L41→L30, Psychic L57→L41, Sludge Bomb L49→L42 |
| Machoke | Focus Energy L7, Foresight L9 | Counter L46→L37, Dynamic Punch L50→L49 |
| Machamp | Focus Energy L7, Foresight L9 | Counter L51→L37, Dynamic Punch L56→L49 |
| Graveler | Mud-Slap L6, Rock Throw L9 | Magnitude L35→L13, Earthquake L51→L40, Explosion L47→L45 |
| Golem | Mud-Slap L6 | Magnitude L38→L13, Rock Slide L43→L40, Earthquake L58→L40, Explosion L53→L45 |
| Slowbro | Growl L5, Water Gun L5 |  |
| Onix | Rage L6 | Rock Throw L14→L4, Rock Slide L40→L30, Screech L49→L30, Earthquake L46→L40 |
| Magmar | Smokescreen L6 | Confuse Ray L36→L20 |
| Vaporeon | Quick Attack L6 | Sand Attack L10→L4, Bite L30→L17, Bubblebeam L34→L26, Haze L60→L39, Acid Armor L42→L41, Hydro Pump L57→L49, Ice Beam L54→L52 |
| Jolteon | Quick Attack L6 | Sand Attack L10→L4, Double Kick L30→L14, Pin Missile L42→L30, Thunder L57→L49 |
| Flareon | Quick Attack L6 | Sand Attack L10→L4, Fire Spin L34→L12, Scary Face L42→L22, Flamethrower L45→L36 |
| Chinchou | Thunder Wave L5 | Supersonic L4→L1, Flail L10→L1, Bubble Beam L25→L23, Confuse Ray L34→L25, Signal Beam L40→L26, Thunderbolt L43→L33 |
| Xatu | Teleport L7 | Confuse Ray L37→L19, Psybeam L27→L21, Recover L58→L30, Psychic L62→L35 |
| Yanma | Double Team L7 | Leech Life L7→L1, Quick Attack L15→L4, Wing Attack L27→L15, Signal Beam L30→L24, Air Slash L42→L38, Bug Buzz L45→L43 |
| Espeon | Quick Attack L6 | Sand Attack L10→L4, Bite L30→L17, Psybeam L34→L30, Psychic L57→L36, Morning Sun L60→L47 |
| Umbreon | Quick Attack L6 | Sand Attack L10→L4, Bite L34→L17, Confuse Ray L54→L26, Dark Pulse L57→L37, Moonlight L60→L47 |
| Misdreavus | Night Shade L4 | Spite L7→L1, Astonish L10→L4, Confuse Ray L20→L8, Mean Look L43→L10, Psybeam L24→L14, Shadow Ball L40→L27, Pain Split L34→L29, Perish Song L52→L43 |
| Steelix | Rage L6 | Rock Throw L15→L4, Screech L62→L30, Iron Tail L50→L40, Earthquake L58→L45 |
| Houndour | Roar L7 | Bite L31→L12, Crunch L43→L35, Flamethrower L46→L38 |
| Surskit | Leech Life L5 | Bubble Beam L32→L16, Agility L41→L24, Haze L35→L29, Baton Pass L47→L33, Hydro Pump L44→L37 |
| Aron | Headbutt L7, Rock Throw L9 | Iron Defense L39→L15, Rock Slide L33→L30 |
| Lairon | Rock Throw L9 | Iron Defense L43→L15, Rock Slide L34→L30, Iron Tail L38→L37 |
| Aggron | Rock Throw L9 | Iron Defense L44→L15 |
| Volbeat | Double Team L6 | Confuse Ray L29→L8, Quick Attack L15→L14, Signal Beam L25→L24, Baton Pass L49→L29, Zen Headbutt L37→L32, Bug Buzz L41→L40 |
| Illumise | Charm L6 | Quick Attack L15→L14, Bug Buzz L41→L40 |
| Numel | Focus Energy L7 | Mud-Slap L10→L1, Ember L7→L4, Amnesia L40→L17, Flamethrower L43→L36 |
| Camerupt | Focus Energy L7 | Amnesia L46→L17, Flamethrower L51→L36 |
| Cacnea | Growth L4, Pursuit L7 | Absorb L4→L1, Giga Drain L37→L34, Dark Pulse L40→L37, Energy Ball L49→L45 |
| Cacturne | Sand Attack L7, Pursuit L7 | Giga Drain L39→L34, Dark Pulse L43→L37, Energy Ball L55→L45, Destiny Bond L51→L48 |
| Swablu | Safeguard L7 | Astonish L10→L1, Sing L13→L3, Take Down L28→L19, Mist L25→L23 |
| Altaria | Safeguard L7 | Dragon Breath L35→L30, Dragon Claw L58→L42, Dragon Pulse L46→L43 |
| Dusclops | Foresight L8 | Pain Split L49→L37 |
| Mewtwo | Psybeam L7 | Zen Headbutt L25→L1, Drain Punch L15→L1, Swift L20→L1, Barrier L95→L55, Aura Sphere L80→L67 |
| Pichu | Thunder Wave L8 | Tail Whip L10→L4, Spark L18→L11 |
| Leafeon | Quick Attack L6 | Sand Attack L10→L4, Bite L30→L17, X-Scissor L54→L48 |
| Glaceon | Quick Attack L6 | Sand Attack L10→L4, Powder Snow L15→L9 |
| Mamoswine | Mud-Slap L8 |  |
| Dusknoir | Foresight L8 |  |
| Sylveon | Quick Attack L6 | Sand Attack L10→L4, Bite L30→L17, Hyper Voice L54→L52 |
| Bulbasaur |  | Vine Whip L10→L9, Sleep Powder L29→L11, Poison Powder L13→L11, Sweet Scent L17→L16, Sludge L26→L25 |
| Ivysaur |  | Sleep Powder L33→L11, Sweet Scent L17→L16, Razor Leaf L25→L20, Sludge L29→L25, Growth L49→L27, Synthesis L41→L39, Sludge Bomb L45→L43, Solarbeam L57→L46 |
| Venusaur |  | Sleep Powder L34→L11, Growth L54→L27, Synthesis L44→L39, Sludge Bomb L49→L43, Solarbeam L64→L46 |
| Charmander |  | Rage L17→L13, Fire Spin L20→L15 |
| Charmeleon |  | Rage L18→L13, Fire Spin L22→L15, Bite L26→L23, Slash L30→L29 |
| Charizard |  | Outrage L66→L48 |
| Squirtle |  | Bubble L17→L5, Bite L20→L15, Protect L23→L20, Bubblebeam L26→L21 |
| Wartortle |  | Bubble L18→L12, Bite L22→L15, Protect L26→L20, Bubblebeam L30→L21, Rain Dance L42→L33, Iron Defense L38→L33, Hydro Pump L62→L47 |
| Blastoise |  | Dragon Pulse L49→L1, Rain Dance L44→L33, Iron Defense L39→L33, Hydro Pump L74→L47 |
| Butterfree |  | Gust L16→L15, Psybeam L26→L20, Bug Buzz L44→L40 |
| Pidgey |  | Gust L7→L6, Quick Attack L13→L10, Whirlwind L34→L13, Mirror Move L46→L39 |
| Pidgeotto |  | Whirlwind L39→L13, Wing Attack L20→L18, Air Slash L35→L31, Mirror Move L55→L39 |
| Pidgeot |  | Whirlwind L41→L13, Mirror Move L61→L39, Brave Bird L56→L53 |
| Fearow |  | Mirror Move L39→L18, Drill Peck L54→L24 |
| Pikachu |  | Quick Attack L13→L6, Thunder Wave L34→L10, Spark L19→L13, Thunderpunch L31→L20 |
| Raichu |  | Growl L5→L1, Thunder Wave L48→L1, Nasty Plot L68→L1, Quick Attack L20→L6, Tail Whip L15→L11, Spark L28→L13, Double Team L24→L15, Thunderpunch L44→L20, Agility L32→L30 |
| Vulpix |  | Tail Whip L4→L1, Roar L10→L4, Fire Spin L19→L11, Confuse Ray L22→L14, Will-O-Wisp L28→L22, Flamethrower L43→L30 |
| Ninetales |  | Tail Whip L4→L1, Roar L10→L1, Ember L7→L1, Fire Spin L25→L11, Confuse Ray L30→L16, Will-O-Wisp L38→L17, Feint Attack L20→L17, Flamethrower L58→L29 |
| Zubat |  | Gust L7→L4, Bite L16→L11, Wing Attack L19→L14, Confuse Ray L33→L17, Haze L47→L34 |
| Parasect |  | Growth L48→L15, Giga Drain L44→L26, Seed Bomb L60→L34, X-Scissor L52→L43 |
| Venonat |  | Supersonic L13→L4, Confusion L10→L7, Poison Powder L16→L9, Stun Spore L28→L18, Psybeam L25→L21, Sleep Powder L28→L26 |
| Growlithe |  | Ember L7→L1, Leer L10→L6, Flame Wheel L19→L13, Take Down L28→L16 |
| Arcanine |  | Bite L20→L1, Agility L30→L1, Ember L7→L1, Leer L10→L6, Flame Wheel L25→L13, Take Down L38→L16, Crunch L50→L42, Flare Blitz L58→L55 |
| Machop |  | Focus Energy L10→L3, Foresight L13→L9, Seismic Toss L16→L15, Counter L41→L37 |
| Bellsprout |  | Growth L28→L5, Wrap L10→L8, Acid L13→L12, Sleep Powder L40→L14 |
| Weepinbell |  | Sleep Powder L47→L14, Sludge L27→L25 |
| Victreebel |  | Growth L34→L1, Sludge L29→L25 |
| Tentacool |  | Poison Sting L7→L1, Bubble L13→L1, Supersonic L4→L1, Acid L19→L6, Bubble Beam L25→L19, Poison Jab L43→L29 |
| Tentacruel |  | Poison Jab L52→L29, Screech L37→L36, Hydro Pump L57→L47 |
| Geodude |  | Defense Curl L29→L6, Mud-Slap L7→L6, Rock Throw L10→L9, Magnitude L32→L13 |
| Ponyta |  | Fire Spin L19→L1, Ember L7→L6, Stomp L22→L9, Double Kick L16→L14, Flame Wheel L28→L20 |
| Slowpoke |  | Water Gun L7→L5, Headbutt L25→L18 |
| Magnemite |  | Supersonic L4→L3, Thundershock L7→L6, Thunder Wave L16→L11, Spark L19→L17, Swift L25→L24, Thunderbolt L44→L33, Light Screen L41→L40 |
| Magneton |  | Tri Attack L44→L30, Thunderbolt L48→L33 |
| Gastly |  | Smog L7→L4 |
| Haunter |  | Shadow Ball L43→L42 |
| Gengar |  | Shadow Ball L48→L42 |
| Exeggcute |  | Reflect L7→L5, Leech Seed L19→L9, Sleep Powder L40→L19 |
| Exeggutor |  | Reflect L7→L1, Stomp L25→L13, Stun Spore L20→L17, Sleep Powder L54→L19, Psychic L46→L45 |
| Hitmonlee |  | Foresight L10→L1, Focus Energy L28→L14, Mind Reader L52→L23 |
| Hitmonchan |  | Foresight L10→L1, Agility L32→L4, Bullet Punch L20→L14, Drain Punch L40→L20, Ice Punch L48→L27, Thunder Punch L36→L27, Fire Punch L44→L27 |
| Koffing |  | Selfdestruct L16→L15, Sludge L22→L16, Haze L40→L22, Sludge Bomb L46→L36 |
| Weezing |  | Haze L42→L22, Sludge Bomb L50→L35, Destiny Bond L55→L43 |
| Rhyhorn |  | Stomp L16→L9, Magnitude L31→L23, Rock Slide L37→L36, Earthquake L43→L39 |
| Rhydon |  | Earthquake L44→L39 |
| Chansey |  | Tail Whip L7→L4, Double Slap L10→L8, Softboiled L40→L10, Minimize L46→L18, Sing L28→L22 |
| Tangela |  | Absorb L14→L1, Mega Drain L22→L19, Stun Spore L31→L23, Sleep Powder L43→L25, Giga Drain L46→L31, Body Slam L65→L37 |
| Kangaskhan |  | Focus Energy L20→L8, Bite L25→L12, Dizzy Punch L39→L25, Crunch L42→L36, Body Slam L45→L37, Endure L54→L41, Reversal L51→L44 |
| Goldeen |  | Water Gun L7→L3, Supersonic L10→L6, Flail L34→L13, Waterfall L28→L15, Swords Dance L31→L30, Megahorn L43→L35 |
| Seaking |  | Flail L35→L13, Megahorn L47→L35 |
| Scyther |  | Leer L10→L1, Fury Cutter L37→L1, Agility L31→L24, Wing Attack L34→L30, X-Scissor L49→L40, Night Slash L55→L44 |
| Electabuzz |  | Thunder Wave L48→L16 |
| Gyarados |  | Leer L25→L1, Waterfall L34→L25, Twister L30→L26, Crunch L54→L41 |
| Eevee |  | Sand Attack L10→L4, Quick Attack L13→L6, Bite L22→L9 |
| Porygon |  | Psybeam L22→L4, Swift L14→L10, Recover L44→L14, Tri Attack L50→L28, Barrier L47→L40 |
| Snorlax |  | Crunch L46→L44 |
| Articuno |  | Heal Bell L80→L1, Mist L15→L5, Haze L35→L13, Mind Reader L100→L20, Ancient Power L40→L25, Agility L70→L35, Sky Attack L60→L55, Blizzard L90→L70 |
| Zapdos |  | Thunder Wave L35→L5, Ancient Power L40→L25, Agility L80→L35, Drill Peck L95→L42, Sky Attack L60→L55, Baton Pass L70→L61, Thunder L90→L70 |
| Moltres |  | Ember L7→L1, Fire Spin L25→L5, Ancient Power L40→L25, Agility L70→L35, Air Slash L95→L40, Fire Blast L90→L51, Sky Attack L60→L55, Solar Beam L100→L65 |
| Mew |  | Soft-Boiled L74→L1, Zen Headbutt L50→L30 |
| Chikorita |  | Razor Leaf L20→L4, Poison Powder L10→L6, Leech Seed L47→L9, Reflect L13→L12, Body Slam L32→L30 |
| Bayleef |  | Leech Seed L58→L9, Light Screen L26→L23, Body Slam L38→L30 |
| Meganium |  | Leech Seed L65→L9, Body Slam L40→L30 |
| Cyndaquil |  | Ember L7→L4, Quick Attack L13→L10, Defense Curl L28→L12, Flame Wheel L19→L16, Swift L25→L19 |
| Quilava |  | Defense Curl L33→L12, Flame Wheel L21→L16, Swift L29→L19, Flamethrower L37→L31 |
| Typhlosion |  | Flamethrower L38→L31 |
| Totodile |  | Water Gun L7→L4, Bite L22→L11, Scary Face L16→L13 |
| Croconaw |  | Bite L24→L11, Agility L28→L25, Crunch L48→L45 |
| Feraligatr |  | Crunch L53→L45, Outrage L63→L47 |
| Sentret |  | Quick Attack L10→L6, Pursuit L19→L16 |
| Furret |  | Hyper Voice L33→L1, Pursuit L21→L16, Rest L36→L35 |
| Spinarak |  | Leech Life L7→L5, Night Shade L26→L8, Poison Jab L47→L27, Megahorn L56→L43 |
| Ariados |  | Night Shade L28→L8, Poison Jab L50→L27, Megahorn L58→L43 |
| Crobat |  | Confuse Ray L47→L17, Haze L67→L34, Air Slash L42→L41 |
| Lanturn |  | Confuse Ray L39→L25, Signal Beam L47→L26, Thunderbolt L51→L33, Hydro Pump L43→L41 |
| Togepi |  | Fairy Wind L7→L1, Sweet Kiss L16→L7, Encore L31→L15, Double-Edge L46→L38 |
| Togetic |  | Fairy Wind L7→L1, Encore L36→L15, Air Slash L51→L38 |
| Natu |  | Confusion L13→L4, Confuse Ray L32→L19, Psybeam L26→L21, Recover L47→L30, Psychic L50→L35 |
| Mareep |  | Cotton Spore L13→L4, Confuse Ray L28→L24 |
| Flaaffy |  | Confuse Ray L33→L24, Power Gem L45→L33 |
| Ampharos |  | Confuse Ray L34→L24, Power Gem L49→L33 |
| Marill |  | Bubblebeam L19→L18, Aqua Jet L43→L27, Hydro Pump L52→L42, Belly Drum L49→L45 |
| Azumarill |  | Bubblebeam L20→L18, Aqua Jet L54→L27, Hydro Pump L66→L42, Belly Drum L62→L45, Play Rough L50→L45 |
| Slowking |  | Growl L4→L1, Water Gun L7→L1, Headbutt L34→L18, Psychic L46→L45 |
| Pineco |  | Rapid Spin L22→L4, Pin Missile L19→L7, Spikes L28→L27 |
| Forretress |  | Explosion L39→L36, Iron Defense L51→L39 |
| Gligar |  | Sand Attack L4→L1, Harden L15→L3, Quick Attack L20→L6, Wing Attack L24→L18, Screech L27→L24, Earthquake L45→L36 |
| Scizor |  | Fury Cutter L37→L1, X-Scissor L49→L40, Night Slash L55→L44 |
| Sneasel |  | Pursuit L7→L4, Quick Attack L24→L6, Icy Wind L10→L9, Slash L28→L22, Screech L31→L30, Ice Punch L40→L33, Night Slash L46→L39 |
| Teddiursa |  | Slash L37→L33 |
| Ursaring |  | Slash L43→L33 |
| Slugma |  | Harden L4→L1, Ancient Power L31→L20, Amnesia L52→L22, Earth Power L49→L45 |
| Magcargo |  | Amnesia L57→L22, Fire Blast L49→L48 |
| Swinub |  | Powder Snow L10→L6, Endure L13→L12, Icy Wind L22→L16, Mist L40→L34, Earthquake L43→L39 |
| Piloswine |  | Mist L43→L34, Earthquake L47→L39, Blizzard L51→L50 |
| Houndoom |  | Bite L37→L1, Crunch L53→L35, Flamethrower L57→L38 |
| Phanpy |  | Mud-Slap L7→L5, Rollout L22→L10, Magnitude L32→L14, Earthquake L44→L40 |
| Donphan |  | Magnitude L37→L14, Body Slam L32→L30, Rapid Spin L59→L36, Earthquake L55→L40 |
| Porygon2 |  | Psybeam L25→L4, Swift L15→L10, Recover L49→L14, Tri Attack L55→L38 |
| Hitmontop |  | Focus Energy L32→L1, Pursuit L28→L1, Foresight L10→L1, Quick Attack L20→L12 |
| Elekid |  | Thundershock L10→L1, Thunder Wave L43→L16 |
| Magby |  | Leer L13→L1, Ember L7→L1, Fire Spin L19→L9 |
| Larvitar |  | Rock Throw L13→L8 |
| Pupitar |  | Scary Face L41→L34, Earthquake L53→L47 |
| Tyranitar |  | Earthquake L55→L47 |
| Lugia |  | Gust L7→L1, Recover L70→L22, Hydro Pump L40→L35, Aeroblast L50→L40, Calm Mind L80→L65 |
| Ho-Oh |  | Gust L10→L1, Recover L70→L22, Fire Blast L90→L25, Sacred Fire L50→L40, Calm Mind L80→L65 |
| Igglybuff |  | Defense Curl L9→L3, Sweet Kiss L21→L10, Double Slap L16→L14, Perish Song L31→L25 |
| Lotad |  | Bubble L10→L1, Nature Power L34→L12, Bubble Beam L22→L17 |
| Lombre |  | Bubble Beam L25→L17, Giga Drain L37→L36 |
| Ludicolo |  | Bubble Beam L28→L17, Giga Drain L43→L36, Hydro Pump L68→L49 |
| Taillow |  | Wing Attack L19→L12, Double Team L35→L15 |
| Swellow |  | Sky Attack L36→L1, Double Team L41→L15, Brave Bird L56→L48 |
| Gardevoir |  | Psychic L57→L36 |
| Masquerain |  | Gust L22→L14, Scary Face L29→L24 |
| Shroomish |  | Stun Spore L19→L5, Leech Seed L13→L8, Mega Drain L16→L11, Headbutt L25→L15, Toxic L43→L29, Synthesis L37→L31, Seed Bomb L40→L34 |
| Breloom |  | Headbutt L27→L15, Seed Bomb L50→L37 |
| Whismur |  | Astonish L7→L1, Stomp L22→L18, Hyper Voice L40→L29 |
| Loudred |  | Stomp L23→L18, Hyper Voice L47→L29, Screech L51→L30, Crunch L59→L35, Outrage L55→L49 |
| Exploud |  | Hyper Voice L49→L29, Screech L54→L30, Crunch L64→L35, Outrage L59→L49 |
| Makuhita |  | Seismic Toss L16→L1, Sand Attack L10→L3, Whirlwind L37→L14, Body Slam L34→L32 |
| Hariyama |  | Whirlwind L46→L14, Body Slam L41→L32 |
| Sableye |  | Foresight L3→L1, Astonish L10→L3, Shadow Claw L51→L24 |
| Mawile |  | Bite L25→L6, Double Slap L18→L12, Iron Defense L28→L27, Baton Pass L37→L29 |
| Electrike |  | Roar L28→L1, Quick Attack L13→L12, Thunder Fang L31→L26, Thunderbolt L43→L36 |
| Manectric |  | Roar L29→L1, Thunder Fang L33→L26, Thunderbolt L49→L36, Crunch L41→L40 |
| Wailmer |  | Growl L10→L3, Water Gun L7→L5, Rollout L16→L8, Rest L37→L24 |
| Torkoal |  | Smokescreen L19→L1, Smog L4→L1, Fire Spin L31→L6, Amnesia L49→L37 |
| Trapinch |  | Sand Attack L4→L1, Mud-Slap L7→L4, Sandstorm L31→L15, Dig L28→L21, Rock Slide L43→L22, Crunch L37→L25 |
| Vibrava |  | Dragon Breath L35→L30, Earth Power L42→L36, Bug Buzz L54→L44, Earthquake L59→L47 |
| Flygon |  | Bug Buzz L57→L44, Earthquake L62→L47 |
| Lunatone |  | Ancient Power L41→L28, Moonlight L57→L34, Power Gem L54→L38 |
| Solrock |  | Zen Headbutt L48→L33, Morning Sun L57→L34 |
| Lileep |  | Acid L10→L4, Rock Throw L13→L7, Mega Drain L19→L12, Confuse Ray L22→L14, Ancient Power L25→L17, Giga Drain L31→L26, Energy Ball L44→L42 |
| Cradily |  | Energy Ball L46→L42 |
| Anorith |  | Water Gun L10→L6, Fury Cutter L22→L11 |
| Milotic |  | Attract L20→L1, Wrap L10→L1, Safeguard L45→L5, Twister L15→L7, Recover L48→L25, Dragon Pulse L51→L46 |
| Shuppet |  | Screech L34→L3, Night Shade L13→L11, Curse L22→L17 |
| Banette |  | Shadow Claw L39→L37 |
| Duskull |  | Disable L7→L4, Astonish L10→L6, Foresight L19→L8, Pain Split L44→L37 |
| Chimecho |  | Growl L5→L1, Astonish L9→L1, Recover L43→L1, Confusion L13→L8, Heal Bell L36→L22, Psychic L46→L38, Hyper Voice L52→L47 |
| Absol |  | Leer L5→L1, Pursuit L20→L7, Bite L35→L18, Double Team L23→L20, Slash L32→L23, Night Slash L48→L30, Perish Song L53→L45 |
| Snorunt |  | Hail L19→L13, Headbutt L28→L18, Crunch L34→L30 |
| Glalie |  | Blizzard L52→L43, Explosion L56→L47 |
| Relicanth |  | Water Gun L7→L6 |
| Bagon |  | Ember L13→L4, Zen Headbutt L34→L33 |
| Shelgon |  | Zen Headbutt L40→L33, Crunch L44→L38 |
| Salamence |  | Double-Edge L63→L61 |
| Metang |  | Pursuit L42→L22, Bullet Punch L30→L27, Flash Cannon L46→L37 |
| Metagross |  | Flash Cannon L47→L37, Meteor Mash L57→L50, Agility L62→L58 |
| Kyogre |  | Ancient Power L15→L1, Calm Mind L80→L45, Double-Edge L100→L50 |
| Groudon |  | Ancient Power L15→L1, Earth Power L50→L15, Bulk Up L80→L45 |
| Rayquaza |  | Earth Power L70→L1, Ancient Power L15→L1, Rest L20→L15, Dragon Dance L80→L45 |
| Kadabra |  | Psybeam L35→L25 |
| Alakazam |  | Disable L20→L1, Psybeam L35→L25, Calm Mind L44→L38 |
| Magikarp |  | Flail L30→L25 |
| Blissey |  | Tail Whip L7→L1, Double Slap L10→L8, Sing L34→L22, Hyper Voice L49→L46 |
| Ralts |  | Confusion L7→L5, Psybeam L19→L18 |
| Feebas |  | Flail L30→L25 |
| Shinx |  | Spark L19→L11, Bite L22→L14, Roar L25→L16, Thunder Fang L31→L22, Swagger L34→L24, Crunch L40→L31, Wild Charge L43→L34 |
| Luxio |  | Spark L21→L11, Bite L25→L14, Roar L29→L16, Thunder Fang L37→L22, Swagger L41→L24, Crunch L49→L31, Wild Charge L53→L34 |
| Luxray |  | Thunder Fang L39→L22, Swagger L44→L24, Crunch L54→L31, Wild Charge L59→L34 |
| Cranidos |  | Focus Energy L10→L5, Scary Face L22→L18, Screech L37→L28, Zen Headbutt L40→L35 |
| Rampardos |  | Screech L42→L28, Zen Headbutt L47→L35, Head Smash L52→L46 |
| Shieldon |  | Iron Defense L34→L16, Iron Head L37→L32 |
| Bastiodon |  | Iron Defense L38→L16, Iron Head L43→L32 |
| Drifloon |  | Gust L10→L7 |
| Drifblim |  | Shadow Ball L40→L36 |
| Buneary |  | Endure L36→L5, Frustration L25→L10, Dizzy Punch L33→L22 |
| Lopunny |  | Endure L56→L5, Quick Attack L15→L13, Dizzy Punch L48→L22, High Jump Kick L60→L53 |
| Mismagius |  | Confuse Ray L20→L8, Mean Look L50→L10, Psybeam L25→L14, Pain Split L38→L29, Shadow Ball L46→L38, Perish Song L62→L43 |
| Chingling |  | Growl L3→L1, Astonish L6→L3, Confusion L9→L5 |
| Bronzor |  | Confuse Ray L23→L10 |
| Spiritomb |  | Feint Attack L15→L5, Hypnosis L20→L10, Dream Eater L25→L10, Nasty Plot L45→L35, Shadow Ball L48→L40 |
| Gible |  | Sandstorm L13→L10 |
| Garchomp |  | Earthquake L56→L55 |
| Riolu |  | Screech L22→L21 |
| Lucario |  | Counter L20→L1 |
| Skorupi |  | Poison Jab L41→L31, X-Scissor L44→L40 |
| Drapion |  | Poison Jab L42→L31, X-Scissor L47→L40 |
| Weavile |  | Pursuit L4→L1, Icy Wind L10→L9, Screech L34→L30, Ice Punch L46→L35 |
| Magnezone |  | Tri Attack L48→L30 |
| Tangrowth |  | Absorb L14→L1, Sleep Powder L43→L1, Mega Drain L22→L19, Stun Spore L31→L25, Giga Drain L46→L31, Body Slam L65→L37 |
| Electivire |  | Thunder Wave L53→L16 |
| Togekiss |  | Growl L4→L1, Charm L38→L1, Fairy Wind L7→L1, Sweet Kiss L20→L7 |
| Gliscor |  | Quick Attack L20→L1, Wing Attack L25→L18, Screech L30→L24, Earthquake L50→L44 |
| Porygon-Z |  | Psybeam L25→L4, Swift L15→L10, Recover L49→L14 |
| Gallade |  | Cross Chop L69→L1, Psycho Cut L59→L32 |
| Froslass |  | Hail L42→L15, Draining Kiss L20→L18, Ice Beam L50→L37, Shadow Ball L46→L43 |

</details>

Legacy learnset adds never remove a move. **Left out: no room** (Prism keeps every species' evolutions and level-up moves in one ROM bank, which had 121 free bytes; the adds kept are moves learnt while levelling, Lv2-50, lowest level first): Bulbasaur Acid L13, Bulbasaur Seed Bomb L30, Bulbasaur Body Slam L34, Bulbasaur Energy Ball L40, Ivysaur Acid L10, Ivysaur Seed Bomb L30, Ivysaur Body Slam L34, Ivysaur Energy Ball L40, Venusaur Acid L10, Venusaur Poison Powder L11, Venusaur Seed Bomb L30, Venusaur Body Slam L34, Venusaur Energy Ball L40, Venusaur Ancientpower L50, Charmander Leer L13, Charmander Fire Punch L19, Charmander Flame Wheel L19, Charmander Dragon Claw L38, Charmander Body Slam L42, Charmander Fire Blast L52, Charmeleon Fire Punch L19, Charmeleon Flame Wheel L19, Charmeleon Scary Face L25, Charmeleon Flamethrower L31, Charmeleon Dragon Claw L38, Charmeleon Body Slam L42, Charmeleon Fire Blast L52, Charizard Rage L13, Charizard Fire Punch L19, Charizard Flame Wheel L19, Charizard Scary Face L25, Charizard Flamethrower L31, Charizard Body Slam L42, Charizard Fire Blast L52, Squirtle Rapid Spin L17, Squirtle Body Slam L27, Squirtle Waterfall L33, Squirtle Ice Beam L45, Wartortle Body Slam L27, Wartortle Waterfall L33, Wartortle Ice Beam L45, Blastoise Bubble L12, Blastoise Rapid Spin L17, Blastoise Body Slam L27, Blastoise Waterfall L33, Blastoise Ice Beam L45, Butterfree Leech Life L10, Butterfree Supersonic L17, Butterfree Whirlwind L21, Butterfree Giga Drain L27, Butterfree Psychic L32, Pidgey Mud-Slap L24, Pidgey Sky Attack L42, Pidgey Hyper Voice L49, Pidgeotto Mud-Slap L24, Pidgeotto Sky Attack L42, Pidgeotto Hyper Voice L49, Pidgeot Twister L16, Pidgeot Wing Attack L18, Pidgeot Mud-Slap L24, Pidgeot Extremespeed L36, Pidgeot Sky Attack L40, Pidgeot Hyper Voice L49, Spearow Swift L18, Spearow Take Down L21, Spearow Whirlwind L28, Spearow Brave Bird L43, Fearow Focus Energy L1, Fearow Pursuit L12, Fearow Swift L18, Fearow Take Down L21, Fearow Whirlwind L28, Fearow Brave Bird L43, Pikachu Headbutt L18, Pikachu Light Screen L40, Pikachu Iron Tail L44, Pikachu Thunder L48, Raichu Headbutt L18, Raichu Thunderbolt L30, Raichu Light Screen L40, Raichu Thunder L41, Raichu Iron Tail L44, Vulpix Flame Wheel L19, Vulpix Reflect L25, Vulpix Safeguard L27, Vulpix Shadow Ball L36, Vulpix Night Shade L37, Vulpix Sunny Day L40, Vulpix Fire Blast L40, Ninetales Flame Wheel L19, Ninetales Reflect L25, Ninetales Shadow Ball L36, Ninetales Night Shade L37, Ninetales Sunny Day L40, Ninetales Fire Blast L40, Jigglypuff Disable L10, Jigglypuff Rest L24, Jigglypuff Body Slam L25, Jigglypuff Encore L33, Jigglypuff Double-Edge L41, Wigglytuff Rest L24, Wigglytuff Body Slam L25, Wigglytuff Encore L33, Wigglytuff Double-Edge L39, Zubat Swift L19, Zubat Acid L27, Zubat Sludge L27, Golbat Gust L1, Golbat Swift L19, Golbat Acid L27, Golbat Sludge L27, Paras Swords Dance L37, Paras Moonlight L46, Parasect Absorb L1, Parasect Poisonpowder L13, Parasect Swords Dance L37, Parasect Moonlight L46, Venonat Zen Headbutt L30, Venomoth Leech Life L12, Venomoth Gust L23, Venomoth Acid L25, Venomoth Signal Beam L36, Venomoth Air Slash L38, Growlithe Growl L1, Growlithe Flamethrower L35, Growlithe Extreme Speed L49, Arcanine Growl L1, Arcanine Reversal L19, Arcanine Flamethrower L35, Arcanine Outrage L50, Machop Take Down L33, Machop Double-Edge L54, Machoke Karate Chop L13, Machoke Body Slam L33, Machoke Double-Edge L54, Machamp Karate Chop L1, Machamp Take Down L33, Machamp Double-Edge L54, Bellsprout Sweet Scent L1, Bellsprout Headbutt L27, Bellsprout Body Slam L30, Bellsprout Sludge Bomb L32, Weepinbell Poisonpowder L1, Weepinbell Sweet Scent L1, Weepinbell Headbutt L27, Weepinbell Body Slam L30, Weepinbell Sludge Bomb L32, Victreebel Poisonpowder L13, Victreebel Vine Whip L14, Victreebel Headbutt L27, Victreebel Body Slam L30, Victreebel Sludge Bomb L32, Tentacool Water Gun L13, Tentacool Sludge L25, Tentacool Sludge Bomb L34, Tentacruel Bubble L1, Tentacruel Water Gun L13, Tentacruel Wrap L15, Tentacruel Sludge L20, Tentacruel Sludge Bomb L34, Geodude Rapid Spin L1, Geodude Dig L21, Graveler Rapid Spin L1, Graveler Dig L21, Graveler Harden L26, Graveler Double-Edge L52, Golem Rapid Spin L1, Golem Rock Throw L9, Golem Dig L21, Golem Harden L26, Golem Double-Edge L52, Ponyta Take Down L22, Ponyta Sunny Day L25, Ponyta Flamethrower L33, Ponyta High Jump Kick L42, Ponyta Fire Blast L45, Ponyta Double-Edge L49, Rapidash Fire Spin L1, Rapidash Tackle L1, Rapidash Stomp L9, Rapidash Double Kick L14, Rapidash Take Down L22, Rapidash Sunny Day L25, Rapidash Flamethrower L33, Rapidash Agility L34, Rapidash Hi Jump Kick L40, Rapidash Fire Blast L45, Rapidash Double-Edge L49, Slowpoke Psybeam L25, Slowpoke Waterfall L28, Slowbro Tackle L1, Slowbro Confusion L11, Slowbro Disable L15, Slowbro Psybeam L25, Slowbro Waterfall L28, Slowbro Zen Headbutt L31, Slowbro Rain Dance L48, Magnemite Reflect L27, Magnemite Tri Attack L30, Magnemite Thunder L50, Magneton Supersonic L11, Magneton Thunder Wave L11, Magneton Screech L19, Magneton Reflect L27, Magneton Light Screen L40, Magneton Thunder L50, Gastly Poison Gas L23, Haunter Smog L1, Haunter Dream Eater L35, Gengar Smog L1, Gengar Dream Eater L35, Onix Dig L18, Onix Harden L29, Onix Double-Edge L46, Exeggcute Psybeam L28, Exeggcute Giga Drain L31, Exeggcute Soft-Boiled L45, Exeggutor Giga Drain L1, Exeggutor Leech Seed L9, Exeggutor Psybeam L28, Exeggutor Growth L30, Exeggutor Soft-Boiled L45, Hitmonchan Karate Chop L25, Hitmonchan Dizzy Punch L39, Koffing Rapid Spin L1, Koffing Amnesia L26, Weezing Smokescreen L15, Weezing Sludge L16, Weezing Self-Destruct L20, Weezing Acid L23, Weezing Amnesia L26, Rhyhorn Rock Throw L12, Rhyhorn Dig L24, Rhyhorn Take Down L29, Rhyhorn Megahorn L45, Rhyhorn Double-Edge L56, Rhydon Rock Throw L12, Rhydon Dig L24, Rhydon Take Down L29, Rhydon Megahorn L45, Rhydon Double-Edge L56, Chansey Take Down L17, Chansey Defense Curl L33, Chansey Light Screen L37, Tangela Energy Ball L43, Kangaskhan Tail Whip L1, Kangaskhan Double-Edge L48, Goldeen Bubble L1, Goldeen Drill Peck L27, Seaking Bubble L1, Seaking Water Gun L1, Seaking Supersonic L1, Seaking Drill Peck L27, Seaking Rain Dance L32, Scyther Cut L15, Scyther Double Team L31, Electabuzz Thundershock L1, Electabuzz Spark L17, Electabuzz Thunderbolt L42, Magmar Smog L10, Magmar Leer L15, Magmar Flame Wheel L17, Magmar Will-O-Wisp L22, Magmar Fire Punch L25, Magmar Sunny Day L30, Magmar Flamethrower L39, Magmar Dark Pulse L48, Gyarados Gust L20, Eevee Growl L11, Eevee Double Kick L14, Eevee Headbutt L22, Eevee Focus Energy L30, Vaporeon Bubble L1, Vaporeon Growl L1, Vaporeon Icy Wind L1, Vaporeon Double Kick L14, Vaporeon Rest L47, Jolteon Growl L1, Jolteon Bite L17, Jolteon Spark L26, Jolteon Thunderbolt L36, Jolteon Zap Cannon L52, Flareon Leer L1, Flareon Growl L1, Flareon Double Kick L14, Flareon Flame Wheel L26, Flareon Will-O-Wisp L35, Flareon Double-Edge L36, Flareon Play Rough L48, Flareon Fire Blast L52, Porygon Signal Beam L24, Porygon Hyper Beam L50, Snorlax Rollout L25, Snorlax Harden L33, Articuno Drill Peck L40, Articuno Air Slash L40, Zapdos Wing Attack L1, Zapdos Thunderbolt L45, Moltres Whirlwind L1, Moltres Endure L10, Moltres Growth L20, Moltres Drill Peck L40, Moltres Flamethrower L45, Mew Sky Attack L1, Mew Iron Tail L1, Mew Icy Wind L1, Mew Hyper Voice L10, Mew Confusion L15, Mew Psybeam L25, Chikorita Mega Drain L21, Chikorita Giga Drain L26, Chikorita Seed Bomb L39, Chikorita Solarbeam L45, Chikorita Sunny Day L46, Bayleef Mega Drain L21, Bayleef Giga Drain L26, Bayleef Seed Bomb L39, Bayleef Solarbeam L45, Bayleef Sunny Day L46, Meganium Reflect L12, Meganium Mega Drain L21, Meganium Giga Drain L26, Meganium Safeguard L34, Meganium Solarbeam L45, Meganium Sunny Day L46, Cyndaquil Rollout L31, Cyndaquil Sunny Day L34, Cyndaquil Double-Edge L45, Cyndaquil Fire Blast L50, Quilava Rollout L31, Quilava Sunny Day L34, Quilava Double-Edge L45, Quilava Fire Blast L50, Typhlosion Thunder Punch L1, Typhlosion Quick Attack L10, Typhlosion Rollout L31, Typhlosion Sunny Day L34, Typhlosion Fire Blast L50, Totodile Bubble Beam L17, Totodile Screech L40, Croconaw Bubble Beam L17, Feraligatr Dynamic Punch L1, Feraligatr Bubble Beam L17, Feraligatr Screech L37, Sentret Thief L9, Sentret Headbutt L15, Sentret Dig L20, Sentret Extremespeed L30, Sentret Double-Edge L43, Furret Thief L1, Furret Tackle L1, Furret Headbutt L15, Furret Agility L15, Furret Dig L20, Furret Extremespeed L30, Furret Double-Edge L43, Spinarak Scary Face L1, Spinarak Giga Drain L25, Spinarak Psychic L30, Ariados Leech Life L1, Ariados Giga Drain L25, Ariados Psychic L30, Crobat Gust L1, Crobat Giga Drain L1, Crobat Swift L19, Crobat Sludge L27, Crobat Toxic L50, Chinchou Take Down L15, Chinchou Rain Dance L33, Chinchou Thunder L42, Lanturn Flail L1, Lanturn Water Gun L13, Lanturn Take Down L15, Lanturn Rain Dance L33, Lanturn Thunder L42, Togepi Return L10, Togepi Swift L25, Togepi Ancient Power L27, Togepi Safeguard L32, Togepi Tri Attack L43, Togetic Return L10, Togetic Wing Attack L24, Togetic Ancient Power L27, Togetic Safeguard L32, Togetic Tri Attack L39, Togetic Soft-Boiled L50, Natu Morning Sun L1, Natu Night Shade L9, Natu Baton Pass L30, Natu Air Slash L31, Natu Wing Attack L40, Xatu Baton Pass L30, Xatu Air Slash L31, Xatu Wing Attack L40, Xatu Morning Sun L49, Mareep Thunderbolt L47, Flaaffy Take Down L18, Flaaffy Signal Beam L41, Flaaffy Thunderbolt L47, Flaaffy Thunder L52, Ampharos Cotton Spore L1, Ampharos Take Down L18, Ampharos Signal Beam L41, Ampharos Thunderbolt L47, Ampharos Thunder L52, Ampharos Zap Cannon L56, Marill Take Down L22, Marill Rain Dance L28, Azumarill Take Down L22, Azumarill Rain Dance L28, Yanma Twister L12, Espeon Growl L1, Espeon Double Kick L14, Espeon Swift L26, Espeon Calm Mind L48, Espeon Reflect L52, Espeon Tri Attack L52, Umbreon Growl L1, Umbreon Curse L1, Umbreon Double Kick L14, Slowking Psybeam L25, Slowking Swagger L36, Slowking Amnesia L40, Misdreavus Icy Wind L22, Misdreavus Screech L24, Misdreavus Sing L24, Pineco Harden L1, Pineco Mega Drain L15, Forretress Harden L1, Forretress Mega Drain L15, Forretress Double-Edge L46, Gligar Fury Cutter L14, Steelix Rock Slide L1, Steelix Dig L18, Steelix Double-Edge L46, Scizor Cut L15, Scizor Double Team L24, Sneasel Agility L18, Sneasel Blizzard L50, Teddiursa Sweet Scent L11, Teddiursa Headbutt L24, Ursaring Sweet Scent L11, Ursaring Metal Claw L15, Ursaring Focus Energy L28, Ursaring Scary Face L35, Slugma Flame Wheel L21, Slugma Body Slam L28, Slugma Power Gem L39, Magcargo Harden L1, Magcargo Flame Wheel L21, Magcargo Body Slam L28, Magcargo Rock Slide L31, Magcargo Power Gem L39, Magcargo Earthquake L50, Swinub Take Down L26, Piloswine Mud-Slap L1, Piloswine Endure L12, Piloswine Take Down L26, Houndour Flame Wheel L22, Houndour Dark Pulse L41, Houndoom Roar L1, Houndoom Flame Wheel L22, Houndoom Dark Pulse L41, Phanpy Endure L19, Phanpy Double-Edge L48, Phanpy Curse L52, Donphan Mud-Slap L1, Donphan Defense Curl L1, Donphan Endure L19, Donphan Flail L23, Donphan Take Down L25, Donphan Double-Edge L48, Donphan Curse L52, Porygon2 Curse L1, Porygon2 Signal Beam L24, Porygon2 Hyper Beam L50, Hitmontop Seismic Toss L22, Hitmontop Dig L29, Hitmontop Dynamic Punch L36, Hitmontop Iron Tail L51, Elekid Spark L17, Magby Flame Wheel L17, Magby Fire Punch L25, Magby Will-O-Wisp L28, Magby Dark Pulse L48, Larvitar Screech L9, Larvitar Dragon Claw L56, Pupitar Dragon Claw L56, Pupitar Hyper Beam L61, Tyranitar Rock Throw L1, Tyranitar Scary Face L34, Tyranitar Dragon Claw L56, Tyranitar Hyper Beam L61, Lugia Ancientpower L44, Lugia Sky Attack L70, Ho-Oh Fire Spin L10, Ho-Oh Ancientpower L44, Ho-Oh Sky Attack L60, Lotad Rain Dance L27, Lotad Seed Bomb L30, Lotad Energy Ball L44, Lotad Hydro Pump L49, Lombre Mega Drain L23, Lombre Rain Dance L27, Ludicolo Water Gun L1, Ludicolo Rain Dance L27, Taillow Aerial Ace L18, Taillow Whirlwind L23, Taillow Air Slash L32, Taillow Hyper Voice L39, Swellow Aerial Ace L18, Swellow Whirlwind L23, Swellow Hyper Voice L39, Kirlia Fairy Wind L1, Kirlia Dream Eater L49, Kirlia Moonblast L58, Gardevoir Fairy Wind L1, Gardevoir Charm L16, Gardevoir Dream Eater L49, Masquerain Leech Life L1, Masquerain Icy Wind L32, Masquerain Hydro Pump L42, Shroomish Giga Drain L26, Breloom Drain Punch L1, Breloom Counter L21, Breloom Dynamic Punch L49, Whismur Flail L29, Loudred Supersonic L11, Loudred Hyper Beam L50, Exploud Supersonic L11, Exploud Stomp L18, Exploud Bite L26, Exploud Roar L26, Exploud Hyper Beam L55, Hariyama Bulk Up L1, Hariyama Reversal L43, Hariyama Endure L45, Sableye Bite L12, Sableye Crunch L27, Mawile Sweet Scent L1, Mawile Metal Claw L20, Mawile Faint Attack L24, Mawile Meteor Mash L45, Aron Roar L16, Aron Take Down L21, Aron Protect L27, Aron Double-Edge L41, Aron Earthquake L51, Lairon Metal Claw L10, Lairon Roar L16, Lairon Take Down L21, Lairon Protect L27, Lairon Double-Edge L41, Lairon Earthquake L51, Aggron Metal Claw L10, Aggron Roar L16, Aggron Take Down L21, Aggron Protect L27, Aggron Double-Edge L41, Aggron Earthquake L51, Electrike Wild Charge L43, Electrike Rain Dance L46, Electrike Thunder L50, Manectric Thunder Shock L1, Manectric Flamethrower L1, Manectric Quick Attack L12, Manectric Rain Dance L46, Manectric Thunder L50, Volbeat Leech Life L10, Volbeat Light Screen L41, Volbeat Moonblast L45, Illumise Leech Life L10, Illumise Signal Beam L24, Illumise Reflect L41, Illumise Moonblast L45, Wailmer Tackle L1, Wailmer Curse L45, Wailord Double-Edge L1, Wailord Tackle L1, Wailord Astonish L13, Wailord Mist L16, Wailord Curse L45, Wailord Amnesia L46, Numel Flame Wheel L17, Numel Take Down L20, Numel Rock Slide L32, Numel Double-Edge L46, Camerupt Mud-Slap L1, Camerupt Flame Wheel L17, Camerupt Take Down L20, Camerupt Rock Slide L32, Camerupt Double-Edge L46, Torkoal Flame Wheel L17, Torkoal Sunny Day L24, Torkoal Body Slam L25, Trapinch Magnitude L38, Trapinch Hyper Beam L55, Vibrava Supersonic L1, Vibrava Rock Slide L22, Vibrava Crunch L25, Vibrava Signal Beam L33, Vibrava Dragon Dance L39, Flygon Sandstorm L1, Flygon Bite L1, Flygon Supersonic L1, Flygon Rock Slide L22, Flygon Crunch L25, Flygon Dig L27, Flygon Signal Beam L33, Flygon Dragon Dance L39, Flygon Dragon Claw L42, Cacnea Leech Seed L11, Cacnea Seed Bomb L24, Cacturne Feint Attack L19, Cacturne Seed Bomb L24, Cacturne Sandstorm L45, Swablu Hyper Voice L33, Altaria Heal Bell L29, Altaria Hyper Voice L33, Lunatone Icy Wind L12, Lunatone Psybeam L19, Lunatone Calm Mind L21, Lunatone Ice Beam L46, Solrock Will-O-Wisp L9, Solrock Curse L21, Solrock Psybeam L25, Solrock Flare Blitz L54, Cradily Rock Throw L1, Cradily Leech Seed L1, Cradily Mega Drain L12, Cradily Confuse Ray L14, Cradily Ancient Power L17, Anorith Rock Throw L15, Anorith Swords Dance L50, Armaldo Iron Tail L1, Armaldo Fury Cutter L11, Armaldo Metal Claw L14, Armaldo Rock Throw L15, Armaldo Ancient Power L17, Armaldo Swords Dance L50, Milotic Sing L1, Milotic Dragon Breath L30, Milotic Light Screen L40, Shuppet Lick L1, Shuppet Will-O-Wisp L29, Shuppet Substitute L34, Banette Lick L1, Banette Spite L1, Banette Play Rough L1, Banette Astonish L14, Banette Will-O-Wisp L29, Banette Substitute L34, Duskull Will-O-Wisp L18, Duskull Hypnosis L31, Dusclops Astonish L1, Dusclops Pursuit L11, Dusclops Will-O-Wisp L18, Dusclops Hypnosis L31, Dusclops Future Sight L48, Chimecho Take Down L16, Chimecho Safeguard L32, Absol Crunch L40, Absol Air Slash L44, Snorunt Body Slam L40, Glalie Hail L15, Glalie Headbutt L18, Glalie Scary Face L23, Glalie Body Slam L40, Relicanth Take Down L22, Relicanth Sleep Talk L30, Relicanth Double-Edge L41, Bagon Dragon Claw L40, Bagon Flamethrower L53, Shelgon Ember L1, Shelgon Twister L15, Shelgon Dragon Claw L40, Shelgon Flamethrower L53, Salamence Ember L1, Salamence Twister L15, Salamence Dragon Breath L28, Salamence Scary Face L33, Salamence Dragon Claw L40, Salamence Flamethrower L53, Metang Scary Face L25, Metang Psybeam L30, Metagross Thunder Punch L1, Metagross Ice Punch L1, Metagross Psybeam L30, Metagross Iron Defense L39, Metagross Hyper Beam L60, Kyogre Icy Wind L10, Kyogre Surf L40, Groudon Iron Tail L1, Groudon Fire Punch L10, Groudon Fire Blast L60, Rayquaza Dragon Claw L20, Rayquaza Sky Attack L75, Mewtwo Metronome L1, Tyrogue Rock Smash L10, Blissey Take Down L17, Blissey Light Screen L37, Ralts Fairy Wind L1, Ralts Double Team L9, Ralts Charm L23, Ralts Moonblast L58, Cranidos Iron Head L42, Cranidos Agility L49, Rampardos Focus Energy L1, Rampardos Pursuit L1, Rampardos Ancient Power L23, Rampardos Iron Head L42, Rampardos Agility L49, Shieldon Counter L14, Shieldon Swagger L21, Shieldon Endure L27, Bastiodon Counter L14, Bastiodon Swagger L21, Bastiodon Ancient Power L23, Bastiodon Endure L27, Drifloon Whirlwind L1, Drifloon Self-Destruct L32, Drifloon Air Slash L42, Drifblim Whirlwind L1, Drifblim Focus Energy L11, Drifblim Self-Destruct L32, Drifblim Air Slash L42, Buneary Double Kick L16, Buneary Baton Pass L24, Lopunny Return L10, Lopunny Double Kick L16, Lopunny Baton Pass L24, Mismagius Icy Wind L22, Mismagius Sing L24, Chingling Recover L24, Spiritomb Ancient Power L1, Spiritomb Outrage L65, Garchomp Dig L36, Garchomp Scary Face L40, Riolu Dizzy Punch L33, Lucario Iron Head L47, Skorupi Night Slash L37, Drapion Focus Energy L1, Drapion Pursuit L1, Drapion Night Slash L37, Drapion Scary Face L42, Weavile Nasty Plot L18, Magnezone Thunder Shock L1, Magnezone Thunder Wave L11, Magnezone Screech L19, Magnezone Light Screen L47, Rhyperior Take Down L29, Rhyperior Double-Edge L56, Tangrowth Energy Ball L43, Electivire Ice Punch L1, Electivire Thunderbolt L42, Magmortar Aura Sphere L1, Magmortar Zap Cannon L1, Magmortar Fire Punch L25, Magmortar Will-O-Wisp L28, Magmortar Flamethrower L42, Magmortar Dark Pulse L48, Magmortar Hyper Beam L57, Togekiss Return L10, Togekiss Encore L15, Togekiss Ancient Power L27, Togekiss Safeguard L32, Togekiss Tri Attack L45, Togekiss Soft-Boiled L50, Yanmega Leech Life L1, Yanmega Twister L12, Yanmega Supersonic L20, Yanmega Dragon Pulse L53, Leafeon Growl L1, Leafeon Double Kick L14, Glaceon Growl L1, Glaceon Disable L12, Glaceon Double Kick L14, Glaceon Haze L22, Glaceon Ice Beam L37, Gliscor Fury Cutter L14, Mamoswine Endure L12, Mamoswine Take Down L26, Porygon-Z Curse L1, Porygon-Z Signal Beam L24, Porygon-Z Tri Attack L38, Porygon-Z Hyper Beam L52, Gallade Double Kick L1, Gallade Fury Cutter L15, Dusknoir Astonish L1, Dusknoir Pursuit L11, Dusknoir Will-O-Wisp L18, Dusknoir Future Sight L48, Dusknoir Drain Punch L58, Froslass Blizzard L47, Froslass Curse L49, Sylveon Swift L12, Sylveon Double Kick L14, Sylveon Wrap L25, Sylveon Amnesia L32, Sylveon Encore L48.

### evolution changes (17)

- Goldeen → Seaking: level 33 → 26 (xy)
- Spinarak → Ariados: level 22 → 21 (crystal)
- Pineco → Forretress: level 31 → 25 (crystal)
- Slugma → Magcargo: level 38 → 27 (crystal)
- Ralts → Kirlia: level 20 → 16 (emerald)
- Aron → Lairon: level 32 → 28 (emerald)
- Trapinch → Vibrava: level 35 → 30 (xy)
- Vibrava → Flygon: level 45 → 42 (emerald)
- Snorunt → Glalie: level 42 → 36 (emerald)
- Venonat → Venomoth: level 31 → 28 (xy)
- Swablu → Altaria: level 35 → 30 (xy)
- Kadabra → Alakazam: **added** method level (42) (yellow)
- Machoke → Machamp: **added** method level (38) (yellow)
- Graveler → Golem: **added** method level (38) (yellow)
- Haunter → Gengar: **added** method level (42) (yellow)
- Magneton → Magnezone: **added** method item (Thunder Stone) (xy)
- Eevee → Leafeon: **added** method item (Leaf Stone) (xy)

Skipped (engine lacks it): Tyrogue -> Hitmontop: item Brick Piece not found in this engine; Rhydon -> Rhyperior: engine has no "held_day" method (no probe species uses it); Rhydon -> Rhyperior: engine has no "held_night" method (no probe species uses it); Electabuzz -> Electivire: engine has no "held_day" method (no probe species uses it); Electabuzz -> Electivire: engine has no "held_night" method (no probe species uses it); Magmar -> Magmortar: engine has no "held_day" method (no probe species uses it); Magmar -> Magmortar: engine has no "held_night" method (no probe species uses it); Eevee -> Glaceon: item Dawn Stone not found in this engine; Dusclops -> Dusknoir: engine has no "held_night" method (no probe species uses it)

**Not written (6):** Slowpoke → Slowking (the item can't be used from the bag in Prism (its item effect is not the evolution-stone one)); Onix → Steelix (the item can't be used from the bag in Prism (its item effect is not the evolution-stone one)); Scyther → Scizor (the item can't be used from the bag in Prism (its item effect is not the evolution-stone one)); Porygon → Porygon2 (the item can't be used from the bag in Prism (its item effect is not the evolution-stone one)); Porygon2 → Porygon-Z (the item can't be used from the bag in Prism (its item effect is not the evolution-stone one)); Feebas → Milotic (the item can't be used from the bag in Prism (its item effect is not the evolution-stone one))
