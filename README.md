# Character Mode — Pokémon Prism

<!-- player-docs:start -->
## Start here

- **[Player guide](docs/PLAYER_GUIDE.md)**: install or update, turn each feature on, and where to find everything in the game
- **[Everything that changed](docs/changes/README.md)** from the original hack: [moves](docs/changes/MOVES.md) · [abilities](docs/changes/ABILITIES.md) · [Pokémon](docs/changes/POKEMON.md) · [evolutions](docs/changes/EVOLUTIONS.md) · [TMs, tutors and egg moves](docs/changes/TMS_AND_EGG_MOVES.md)
- **Current release:** `prism_cm.bps`; the patched ROM's sha1 is `9ce65abb6fb44ce382f28ab5b27af338253b182c`. Build lines further down this page are a history of older releases.

<!-- player-docs:end -->

- **2026-12-26, your character on every screen:** you now also ride the bike, surf, fish and use field moves as your character, and it is your character who throws the ball from behind when a battle starts, on the trainer card, in the intro, on the Town Map and in the Hall of Fame. 66 walking sprites were redrawn, so all 113 characters walk as themselves. Later the same day: characters whose sprite had no skin colour walk in colours of their own, Ash and Lt. Surge were redrawn, and Steven has his light silver-blue hair.
- **2026-12-23, new and better character art:** every character you can pick now has a trainer picture and a walking sprite, and the weaker ones were redrawn or replaced (artists in `CREDITS.md`).

A port of the "Character Mode" feature to [Pokémon Prism](https://www.pokecommunity.com/threads/pok%C3%A9mon-prism.365538/)
(by Adam "Koolboyman" Vierra) — an opt-in mode where you play as an iconic
character and are restricted to that character's documented Pokémon roster.

**Prism is the odd one out among the Character Mode ports:** it's a Game Boy
Color hack built on the Pokémon Crystal (Gen 2) engine, not a GBA game. That
means a completely different CPU (SM83, not ARM), a pure RGBDS-assembly codebase
(no C layer anywhere), and a different toolchain from the GBA siblings.

> **Complete and playable from a new game.** A new file asks which
> character to play; the gates below enforce the choice. It has been tested against the
> real routines in an emulator (see `docs/SELECTION_MECHANISM.md`), **not yet played through by
> a person**. Character art: portraits for all 113, the overworld sprite for all 113, party icons on the roster
> screen (2026-11-04).

## ▶️ How to turn Character Mode on

1. Apply `build/prism_cm.bps` (made by `tools/make_patch.sh`) to your own copy of
   *Pokemon Prism v0.95 build 254 Hotfix 5* (sha1 in `rom.sha1`). Do not share the patched ROM.
   Current build (2026-12-26): patched ROM sha1 `9ce65abb…`, `prism_cm.bps` sha1 `7d1534ae…`.
   New 2026-11-25 (move behaviour, batch 1): Dragon Pulse and Dark Pulse never miss; Disable lasts 4-7 turns and Encore
   4-8; Protect and Endure never drop below 1/8 odds when chained; Wrap, Fire Spin and the other binding moves
   last 4-5 turns; Roar and Whirlwind work on higher-level wild Pokémon.
   Save-compatible: keep the old save and give the new ROM the same file name.
2. Start a **New Game**. After you pick your look and name, a list appears:
   *Normal game* plus the offered characters (113 of 152 slots; the 07-25 audit rosters without Stadium-only Pokémon, no Rijon; see `ROSTERS.md`). Up/Down move, Left/Right page, **A** confirms.
   The highlighted character's portrait shows on the right (all 113 have one since 2026-12-23; sources in `CREDITS.md`).
3. Pick *Normal game* and the hack is invisible. Pick a character and:
   * you can only catch that character's roster (and every on-roster wild Pokemon is caught
     100%); off-roster Pokemon cannot be caught, withdrawn from the PC, or received by an NPC trade;
   * an off-roster gift becomes your character's own starter if you have no Pokemon yet, otherwise it
     is sent to the box;
   * 10% of wild encounters turn into a roster Pokemon, and 1% into one of the character's legendaries
     until you catch it;
   * Surf, Strength, Headbutt, Rock Smash and Cut need no Pokemon that knows them, and Fly and Flash get party-menu rows for any Pokemon;
   * the whole party shares experience (Exp. Share without the item); since 2026-10-21 this also applies
     with Character Mode off;
   * TMs are reusable (Prism already does this);
   * the Moraga Town relearner offers every level-up move, not only up to the Pokemon's level (with Character Mode
     on or off; 2026-10-24);
   * every Mart also sells a Razor Claw or Razor Fang (2100) when your roster has Weavile or Gliscor: no Mart in
     Prism stocks them, so those families could not finish evolving (2026-10-24; every stone is already sold);
   * a new game (no save yet) starts with battle animations off; Options turns them back on (with Character Mode
     on or off; 2026-10-28);
   * the HP bar jumps straight to its new value in battle (instant HP bar, every save; 2026-10-28);
   * a wild Pokemon's intro adds whether it is on your roster ("It is on your roster!" / "It is not on your
     roster.", Character Mode on; 2026-11-12);
   * a new game gives the **Bicycle** at once (Character Mode on or off; 2026-11-13);
   * **Exp. Rate** (Options, page 2, last row; every save, 2026-10-29): 0.5x, 1x, 1.5x, 2x or 3x of the EXP every
     Pokémon gets from a battle (after Exp. Share and the trainer / Lucky Egg boosts; never below 1). Old saves read 1x;
     from 1x, RIGHT goes up and LEFT gives 0.5x;
   * START's last row is **Extras** (it replaces Exit whenever Character Mode is on or you have a Pokemon; 2026-11-12):
     **Heal party** heals the whole party and **PC** opens the storage system anywhere, every save, no limit;
     with Character Mode on it also has **Roster**, listing the character's Pokemon, each with its own party icon in
     its colours (6 per page; icons 2026-11-04; it showed a blank white screen on Game Boy Color until 2026-10-28: fixed);
   * you **are the character everywhere**: walking (2026-11-04; since 2026-12-26 all 113 have a sprite of their own), on the
     bike, surfing, fishing and using a field move (Prism's own frames with the character's head), from behind when a battle
     starts, and as a portrait on the trainer card, in the intro and in the Hall of Fame (2026-12-26). Artists in `CREDITS.md`.
4. The choice is saved with the game. It cannot be changed afterwards.

**Good to know:** an off-roster gift **egg** becomes an egg of your character's
starter; link trades are vetoed in decision code only (PyBoy has no cable).

The features are tested in a **live harness** (`tools/live_battle.py`: real wild battles, Pack/throw animation and START/party menus in PyBoy); see `docs/SELECTION_MECHANISM.md` section 7.

## Roster scope

Classic Gen 1/2 cast plus Prism's own original cast (Rijon/Naljo region
characters, sourced from the fan-run Rijon Wiki since they have no Bulbapedia
pages). This differs from the GBA ports, which span Gen 1–8.

## Distribution

Patch only (never a redistributed ROM), matching the other Character Mode ports
and standard ROM-hacking norms. Prism is treated as a closed binary and
reverse-engineered directly; the ROM itself is never committed.

## Related projects

Part of a family of Character Mode ports across several Pokémon ROM hacks —
see the Unbound, Lazarus, Radical Red, Seaglass, and ROWE repositories.

### Roster change: the Pokémon Stadium games no longer count (2026-11-21)
A Pokémon that a character used only in *Pokémon Stadium* or *Pokémon Stadium 2* is no longer on that character's
roster. Anything they also have in a main-series game, the anime or the manga stays, and a whole evolution family stays
if any member does. 28 characters lose 171 families in all (Kanto and Johto gym leaders, the Elite Four, the rivals and
Team Rocket's executives). In this game that leaves Ariana, Clair, Lorelei, Pryce with fewer than six fully-evolved Pokémon, so they are now hidden from the picker (the slot stays, so a save that already uses one keeps working). The roster docs now show Eevee's evolutions as one "Eevee (any evolution)" entry; all of
them are still allowed in the game. Build 2026-11-21: `build/prism_cm.gbc` sha1 `f60a580cbbceada90531b3d17bb3538cbf20f71b`, `build/prism_cm.bps` sha1 `a4721d42699ff6824fea9ac455f15e0e0449d8d6` (round trip checked; run_tests all pass, every tamper fails as it should). Chuck's and Misty's default starter (they have no signature Pokémon) is now Shroomish and Squirtle: their old one, Mareep, was Stadium-only.

Moves (2026-11-23): every move uses its best official version: the highest power, accuracy, PP and effect chance any Pokémon game gave it (spin-offs such as Let's Go, Legends and Champions included), and its latest type (185 values raised, e.g. Fire Punch effect chance 10 -> 30; Hydro Pump power 110 -> 120; Hydro Pump accuracy 80 -> 85). Prism's own retypes go back to the official type, and priority and never-miss stay as they are (here they come with the move's effect). Hack-specific numbers were never lowered. Build 2026-11-23: `build/prism_cm.gbc` sha1 `c3f60bf41e0759e2342acce4ee6eb91337043a95`, `build/prism_cm.bps` sha1 `bddaabefd34ddea9469aed115a3d5f1e1a31fc44` (round trip checked). Save-compatible: keep the old save and give the new ROM the same file name.

Critical hits (2026-11-24): the high-crit moves (Karate Chop, Razor Leaf, Sky Attack, Night Slash, Slash, Aeroblast, Psycho Cut, Cross Chop, Shadow Claw) get +2 critical-hit stages instead of +1 (a 1-in-2 crit here, up from 1-in-8), as every move any game gave a high critical-hit ratio does in this project.

Pokémon Legacy balance pass (2026-11-28): Pokémon Legacy's move values (84), base stats (213 values), evolution levels (11 lowered) and "learn it earlier" levels (813) are all in, plus 6 new evolution routes (Kadabra, Machoke, Graveler and Haunter by level; Magneton by Thunder Stone; Eevee by Leaf Stone). Prism keeps every species' evolutions and level-up moves in one ROM bank with 121 bytes free, so only 51 of Legacy's new level-up moves fit: the moves learnt while levelling (Lv2-50), lowest level first; the rest are listed in [`docs/changes/`](docs/changes/README.md). The item evolutions whose item can't be used from the bag here (King's Rock, Metal Coat, Up-Grade, Dubious Disc, Prism Scale) are not added. Save-compatible: keep the old save and give the new ROM the same file name.

Pokémon Legacy TM / tutor compatibility and egg moves (2026-11-29): Pokémon Legacy's extra TM, HM and tutor compatibility is added (119 new species/move pairs; only moves Prism's own TM/HM/tutor list teaches), and 187 Legacy egg moves (83 species) go into the egg-move lists, which breeding and the Moraga Town relearner use. Nothing is removed. Save-compatible.

Solo Mode (2026-12-06): a third way to start a new game. The last row of the New Game list is "Solo Mode": enter a national Pokédex number (Up/Down +1, Left/Right +10, SELECT +100; Prism's own species are X001-X005), and that Pokémon is your first Pokémon at level 5. Only its evolution family can battle, every ball catches, gifts go to the PC, and Marts sell the Razor Claw / Fang when the family needs it. Details: `docs/SOLO_MODE.md`, numbers: `docs/SOLO_DEX.md`. Build 2026-12-06: `build/prism_cm.gbc` sha1 `cfc38b14db971b955cf02b2d1d3e91e7b75def94`, `build/prism_cm.bps` sha1 `f11451d6aa9e062c86b10181de853fd4b903ed56` (round trip checked; run_tests 41 PASS, 58 controls fail as they should; the build without Solo Mode is the previous release `95aa2b66` byte for byte). Save-compatible.
