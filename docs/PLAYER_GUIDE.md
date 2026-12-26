# Pokemon Prism with Character Mode: player guide

This patch adds Character Mode, Solo Mode and a set of comfort features to Pokemon Prism v0.95 build 254 Hotfix 5, a Game Boy Color hack built on
Pokemon Crystal. You can also pick "Normal game" and just play Prism with the comfort features and the balance changes.

## Quick reference

| I want to... | Do this |
|---|---|
| Turn on Character Mode | New Game only. After you choose your look and name, pick a character from the list |
| Turn on Solo Mode | New Game only. Same list, last row: Solo Mode (press Up at the top of the list to jump there) |
| See my roster | START > Extras > Roster (Character Mode only) |
| Heal anywhere | START > Extras > Heal party |
| Open the PC anywhere | START > Extras > PC |
| Change the EXP rate | START > Options, page 2, last row "Exp. Rate": 0.5x, 1x, 1.5x, 2x or 3x |
| Turn battle animations back on | START > Options |
| Relearn a move | The move relearner in Moraga Town. Free, no Heart Scale |
| Get egg moves | The same relearner: egg moves are in the same list |
| Evolve a trade Pokemon alone | Use a Trade Stone, or level it up: Machoke and Graveler Lv38, Kadabra and Haunter Lv42 |
| Buy a Razor Claw or Razor Fang | Any Mart, but only if your roster has Weavile or Gliscor (or that family is your Solo pick) |
| Use HMs | With Character Mode or Solo Mode on, any Pokemon can do it once you have the HM and its badge |
| Reuse a TM | Just use it again; TMs are never used up |
| Skip the walking | The Bicycle is in your Bag from the start of a New Game |

## Install and update

You need your own copy of the hack; this project only gives you a patch.

| | |
|---|---|
| Your file | `Pokemon Prism (v0.95 build 254 Hotfix 5).gbc` |
| Its sha1 | `752076692ae3387cf426ce5f51a98c6b60e8df6a` (crc32 `2e883c15`) |
| Patch | `prism_cm.bps` |
| Patched file's sha1 | `e49ebda9b8f686193a19cba1fbf5a24dd0acfd30` |

1. Check that you have exactly this version of Prism. Other versions will not work.
2. Apply the patch with a program that supports BPS files, such as Floating IPS or Rom Patcher JS.
3. Play the result in an emulator that runs Game Boy Color games.

**Updating from an older version of this patch:** patch a fresh copy of the original hack, give the new file the same name as your old patched
file, and keep your save. Keep a backup of the save first. All releases of this patch share saves, and old saves start at the 1x EXP rate.

**What needs a New Game:** Character Mode, Solo Mode and the free Bicycle.

## Three ways to play

### Character Mode
1. Start a New Game and choose your look and name as usual.
2. A list appears. Up and Down move one row, Left and Right move a page. The character's portrait is on the right.
3. Press A on a name.

113 characters are on offer. You can only catch your character's Pokemon, meaning every member of each evolution family on the roster. Your first
Pokemon is one that fits the character: if the game would give you something else, you get the character's own starter instead. The choice is
saved with the game and cannot be changed.

### Solo Mode
1. In the same list, choose the last row, Solo Mode.
2. Enter a national Pokedex number. Up and Down change it by 1, Left and Right by 10, SELECT adds 100.
   Prism's own Pokemon are X001 Varaneous, X002 Fambaco, X003 Raiwato, X004 Phancero and X005 Libabeel.
3. Press A, then A again to confirm. B goes back.

Your first Pokemon is your pick at Lv5. Only its evolution family can battle. Others can travel with you, but they cannot be sent out and get no
EXP. You black out when the whole family has fainted. Every ball catches, whatever the Pokemon. Gifts, eggs, Day-Care eggs and Pokemon from in-game
trades go to the PC.

### Neither
Choose "Normal game", the first row. You catch and use what you like, and still get everything in the next section.

## Changes in every save

- **Extras** is a new row at the bottom of the START menu, in place of Exit, once you have a Pokemon. It heals your party and opens the PC with no
  limit and no cost.
- **Shared EXP:** every Pokemon in the party that has not fainted gets EXP from each battle, without an Exp. Share.
- **EXP rate** on page 2 of Options. It applies after every other bonus. From 1x, Right goes up and Left gives 0.5x.
- **Bicycle** at the start of every New Game.
- **Faster battles:** a first New Game starts with battle animations off, and HP bars jump straight to their new value.
- **Free relearner** in Moraga Town. It lists every level-up move, even those above the Pokemon's level, and then egg moves.
- **Balance changes:** many moves are stronger, some work differently, and base stats, level-up moves, TM lists, egg moves and evolutions were
  improved. Nothing a Pokemon could learn was taken away. The lists are linked at the end.

## Changes only with Character Mode on

- **Catching:** Pokemon on your roster are always caught. Any others cannot be caught at all.
- **Battle hint:** when a wild Pokemon appears, a box says "It is on your roster!" or "It is not on your roster."
- **Roster encounters:** 1 in 10 wild encounters becomes a Pokemon from your roster, at a stage that fits its level.
- **Legendary encounters:** if your roster has legendaries, 1 in 100 encounters is one you have not caught yet.
- **Gifts:** a gift that is not on your roster goes to the PC. A gift egg that is not on your roster becomes an egg of your character's starter.
- **Trades and the PC:** people refuse to trade you a Pokemon that is not on your roster, and you cannot take one out of the PC.
- **HMs:** any Pokemon can use Cut, Surf, Strength, Rock Smash and Headbutt. Fly and Flash appear in every Pokemon's menu.
- **Marts** also sell a Razor Claw or Razor Fang (2,100 each) if your roster has Weavile or Gliscor.
- **Your look:** you are your character everywhere: walking, on the bike, surfing, fishing and using a field move, from behind when a battle
  starts, on the trainer card, on the Town Map and in the Hall of Fame.

## Getting the most out of it

**Moves**
- Moraga Town's relearner is the best stop in the game now. Because it ignores level, a low-level Pokemon can learn its strongest level-up moves
  there at once, plus the egg moves of its family. Visit it as soon as the story lets you.
- TMs can be reused, so teach them freely. 119 new Pokemon and TM or HM pairs were added.
- Sky Attack no longer needs a charging turn. Dragon Pulse and Dark Pulse never miss.
- Karate Chop, Razor Leaf, Sky Attack, Night Slash, Slash, Aeroblast, Psycho Cut, Cross Chop and Shadow Claw land a critical hit about half the
  time.

**Evolution**
- Eleven evolutions happen at a lower level, for example Slugma at Lv27, Ralts at Lv16 and Aron at Lv28.
- New ways to evolve: Machoke and Graveler at Lv38, Kadabra and Haunter at Lv42, Magneton with a Thunder Stone, and Eevee into Leafeon with a
  Leaf Stone. The old ways still work.
- Marts already sell every evolution stone.

**Building a team**
- Open Extras > Roster right after you start and note the early Pokemon. Press Left and Right to page through it.
- The battle hint tells you which wild Pokemon to throw a ball at. One Poke Ball of any kind is enough.
- Missing someone? Keep walking in the grass: 1 in 10 encounters comes from your roster, wherever you are.
- If shared EXP makes the game too easy or too slow, change the EXP rate at any time.

## Good to know

- Nobody has played this patch from start to finish yet. Its features were tested one by one in an emulator.
- Four characters have an empty picture in the list because no art was found: Samson Oak, Chloe, Goh and Zoey.
- Characters from Prism's own regions, Rijon and Naljo, cannot be picked.
- The relearner's text still talks about a Heart Scale. Nothing is taken.
- Prism had very little room left for level-up moves, so only 51 of the planned new ones fit. The rest are listed in the change lists.
- King's Rock, Metal Coat, Up-Grade, Dubious Disc and Prism Scale got no new use: they still cannot be used from the Bag like a stone.
- Waterfall and Whirlpool cannot be used as obstacles anywhere in this version of Prism. That is Prism itself, not this patch.
- Fly and Flash still check for their badge.
- Solo Mode does not apply in the Battle Tower or in link battles; your whole party can fight there.
- Trading over a link cable has not been tried.

## Full change lists

| What changed | Contents |
|---|---|
| [Moves](changes/MOVES.md) | 158 moves with new power, accuracy, PP, effect chance, priority or type; 13 that work differently; high-critical moves |
| [Abilities](changes/ABILITIES.md) | 0 abilities that work differently; no Pokémon's ability slots changed |
| [Pokémon](changes/POKEMON.md) | everything new per Pokémon, in one entry each (241 Pokémon) |
| [Evolutions](changes/EVOLUTIONS.md) | 6 new ways to evolve, 11 earlier evolution levels |
| [TMs, tutors and egg moves](changes/TMS_AND_EGG_MOVES.md) | 119 new TM / tutor pairings, 187 new egg moves |
