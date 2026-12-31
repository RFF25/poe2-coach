# Using the tools

`README.md` has the full detail. This is what a coaching session needs. Run everything from the repo folder.

## See the character now
```
python now.py          the character as last refreshed, plus everything the game log saw since
python now.py --fresh  download the character from GGG first
python now.py --gear   add every mod on the worn gear
```
It prints level, stats, attribute shortfalls, skills and supports, gear, passives by set, and what is missing from the plan's next milestone.
- **NEXT POINT** comes first: the plan's next passive, the same as the app's top card. The log doesn't say which weapon set a point went to, so until the next save it assumes the planned one. **A fresh download can still be out of date inside** (2026-12-21: a 15:56 save missed a passive taken at 15:53), so it replays the last 3 hours of the log and the log wins. The rest of `now.py` trusts the save.
- **FREE NOW** counts how far set 3 is behind the bigger sword set. Those passives cost nothing.
- **Passives, level-ups, deaths and areas** come from the game log and are live to the second.
- **Gear and gems** come from the save, so use `--fresh` when RF has just changed some. If a change is missing, it may need an area change in game first (unverified).
- **Skill bindings** are in neither. PoB's save has set flags on each skill, but they are PoB's own defaults, not the game's. Ask RF.

## Keep it refreshed
- `Start Headless Sync.cmd` runs in the background and refreshes every 15 minutes while the game runs. `--fresh` asks it for an early refresh, at most once a minute. Start it again after a reboot.
- With nothing in the background, `--fresh` does the refresh itself.
- It won't run while Path of Building from the planner folder is open, because both would use the same login.
- If GGG refuses the login, RF signs in again once in the live planner.

## Which support next
`python unlock.py`, or the Next unlock card on the app's Build tab. Same answer. Its first block is picked by hand, because the engine can't score mana or a buff that comes and goes. Change that list, `HAND` in `unlock.py`, whenever `build.md` changes on those.
- Boss is the Balanced plan's fight sim. Pack is one pack where Rending Dash, Blade Conduit, a Charged Slash cycle and each herald's hit all land once on a monster, so a skill counts for its real share.
- One life a second counts as five extra life. That is a hand rule: the engine can't score healing. `healing.lua` works out the healing, and doubles it with Igniferis on. `trade.py` uses the same file but counts three, because regeneration on gear can't stop one big hit.
- **It can't score** Intimidate, War Banner, Parry or Mortar Cannon. It leaves out supports with a catch the fight can't see (Hit and Run, Expanse, Concoct, Ambrosia and others, listed in `plan_search/engine.lua`).
- **It scores movement speed, stance walking speed, slows on RF, stun and ailment thresholds, reach, life on kill, leech and aggravated bleeding at zero.** A passive that measures zero may still do something, so read its text before calling it the weakest one to drop (`endgame-plan.md`, passives the sim scores at zero).
- It never offers to remove a support that measures zero, such as Rage I or Volt, because those do something the engine can't see.

## Score a gem, gear or passive change
1. Copy the live save into memory and edit the copy. Never edit the live save.
2. Run it through the app: `whatif.calculate(whatif.configure(raw, None, 'boss'), -3, tier)`.
   - `raw` is the save's contents. `tier` is the highest support tier to search.
   - Compare `now.fight` between versions. Each run takes 50 to 100 seconds, and they run one at a time even when started together.
3. Use `'normal'` instead of `'boss'` for Heralds and clear skills.
4. Set `tier` high enough. Searches capped at tier 2 missed Heavy Swing and Heft, the biggest gem upgrade so far.
5. For passives against bleeding enemies, add the PoB setting `conditionEnemyBleeding` to the copy. The app doesn't set it.

## Find an upgrade on the trade site
```
python trade.py                  rank every slot by what a fair buy would add
python trade.py boots --max 1    one link, up to 1 exalted or the same value in other currencies
python trade.py boots --max 1 --speed 25 --rare   boots with at least 25% movement speed, yellow only
python trade.py boots --max 1 --speed 30 --rare --level 52   shop ahead for a level RF hasn't reached; doesn't count as a gear check
python trade.py belt --max 1 --need "life regeneration=23" "maximum life=80" "cold resistance|lightning resistance=15"   RF's own must-haves, no score
python trade.py --max 1          the ranking with a link for every slot
```
Run `now.py --fresh` first if gear changed. All ten slots take about 20 seconds. Give RF one link, not ten, and only when the gain is worth stopping for. **Belts, rings and amulets ask for two mods, not a score:** the best mod plus any one of the next best. Three scored belt searches came back empty (2026-12-22 and 23); the simple one found 6,127 and RF bought from it (2026-12-23). The cause is unknown. Scored sword searches do work. With thousands of results, raise `--aim`. The simple search doesn't compare with the worn item, so have RF paste a find that isn't nearly free. If any other search comes back empty, add `--simple`. RF confirmed the links on 2026-12-21. The site shows Equipment Filters, Requirements and Trade Filters folded and unticked, but they do apply: a sword search gave 39 results, 40 with the groups ticked by hand, and about 5,700 with them off. Tell RF not to untick them.
- **How it scores:** `trade.lua` puts each mod that can roll at RF's level on a blank copy of the worn base. It measures boss damage with the same fight as above, and survivability from the biggest hit of each type RF can take plus the overall hit pool. Resistances use the campaign penalty at RF's level, so each point counts at its real worth. 1% survivability counts as 1.5% damage, because defence is the weak side (`SAFE` in `trade.lua`).
- **How bleed is scored** (fixed 2026-12-30): one Sword Slash, both swords, sets the big boss bleed. Before that PoB's own number was used, which assumes 22 hits and nearly always a critical one: 2.75 times too high. Older boss numbers that lean on bleed magnitude, duration or speed are inflated. It still counts "with Critical Hits" ailment bonuses in full, so halve those at least.
- **The sim gives Herald of Blood too little:** it skips the 20% Bleeding magnitude and the Blood Loss part of explosions, and no pack score counts bleeding at all. To score the magnitude, add `20% increased Magnitude of Bleeding you inflict` as a custom mod.
- **Runes and quality on the worn item are assumed to move to the new one,** so a listing only has to beat the worn mods. Before 2026-12-30 it had to beat the runes too, which made searches come back empty.
- **A fair buy** is a rare with two good prefixes and two good suffixes, one tier below the best for RF's level. It sets the ranking. It isn't a listing anyone has seen, and prices are unknown. Slots where damage and survivability together gain under 10% are marked "Not worth a trip" (`SMALL` in `trade.py`). Take `--max` from the spending limits in `goals.md`.
- **What the link asks for:** instant buyout, usable at RF's level and attributes, under the price ceiling, and at least the worn item's worth plus half of what a fair buy adds. It also demands whatever RF can't lose: Spirit on the body armour, attributes other gear needs, and at least the worn boots' movement speed. An item needs 80% of its best mod's level to wear, so 25% movement speed can be worn from level 36, 30% from 52 and 35% from 65.
- **What it must not hide** (RF, 2026-12-21: don't over-filter). RF's level is only the most an item may require, never a minimum. Uniques show up. A weapon needs as much total damage per second as the worn one has physical, so elemental swords count. In the weighted sum, list only a mod's explicit id: it also matches crafted and desecrated rolls, and adding their ids counts the roll twice (the site's own sums for a jewel and for Storm Hunger, 2026-12-30; fractured rolls unchecked). RF hasn't opened a link since these changes.
- **Hundreds of matches** means the floor is too low: add `--aim 0.9`. The default 0.5 asks for half of what a fair buy adds.
- **When to look again:** each ranking saves a next check level per slot in `.advisor/gear-checks.json`, and `now.py` prints which slots are due. A slot where a fair buy still adds 20% or more is due 3 levels later, 10 to 20% 4 levels, under 10% 5 levels. The 20% line is a guess (`wait` in `trade.py`). A slot whose item changed since is marked as changed, and its old check is ignored until the next ranking.
- **After buying one piece, refresh and run it again.** Life and resistance on one slot change what the next slot should bring.
- **It can't see** Spirit RF hasn't spent yet (Viper Idol's +37 counts for nothing until a buff uses it), life leech, life on hit or on kill, charm slots, rarity, mana comfort, clear speed, or runes RF could move over. It skips the set 3 crossbow, flasks, charms and jewels.
- **Rules:** GGG's terms (7c, 7f, checked 2026-12-21) forbid bots and data extraction on its site, and its developer docs refuse access to internal website APIs. They say nothing about making a link a person opens. So the script never contacts the site: no fetching listings, no opening links in the coach's browser, no automated buying.

## What the sim can and can't tell you
Trust the order of options and large gaps. Treat gaps under about 5% as a tie. Ignore the absolute numbers.

It plays a 20-second fight against one boss that opens with a parry. It doesn't cover:
- Clear speed, or anything about packs.
- Misses. Every hit lands, so accuracy looks worthless.
- Berserk's stronger Rage and its life drain.
- Intimidate's shockwaves and empowered hits, War Banner, Shocked Ground, Mortar Cannon's damage.
- Spirit of Daresso. PoB doesn't read "Echoed", so it scores 0.
- Area damage on the new sword skills. PoB leaves their area flag blank. RF's tooltip check showed area damage does reach Charged Slash.
- Parried ending on the first hit. The sim keeps it until a consuming skill lands, so it overrates anything else used after a parry.

## The endgame plan
`coach/endgame-plan.json` holds every planned node, its set and its milestone. To change the plan, edit that file, update `coach/endgame-plan.md` to match, then write both outputs:
```
python build_file.py coach/endgame-plan.json "<BuildPlanner folder>/Mithrilborne - Exiles Advisor.build" --pob .advisor/planner/Builds/Live/Mithrilborne.xml .advisor/planner/Builds/Mithrilborne-endgame.xml
```
- The first output is the in-game file. The second is a Path of Building build with one tree per milestone.
- Check that every node still connects at each milestone, not just at the end.
- **A passive on loan** has `"until": "M3"`: it's refunded when that stage starts, and may be listed again later for its final place. `plan_search/writeplan.py` rewrites the passives and drops loans, so add them back after it.
- `plan_search/` has the scripts that chose, ordered and wrote the nodes. They use the app's own engine and need only `numpy`. Its README has the commands. It runs below normal priority with 4 workers, about 1.3 GB each; set `SEARCH_WORKERS=2` while RF plays if memory is short.

## The in-game build file
The game reads `Documents\My Games\Path of Exile 2\BuildPlanner\Mithrilborne - Exiles Advisor.build` when it starts **and again the moment the file is saved** (Client.txt, 2026-12-31: a `[BuildPlanner]` load in the same second as the write, twice). RF doesn't need to restart. On this PC, Documents is inside OneDrive.
- It's JSON in GGG's experimental "Build" format, with `passives` and `skills` lists.
- **`weapon_set` numbering, from RF's in-game test:** 0 is set 3 (blue), 1 is set 1 (red), 2 is set 2 (green). Leave it out for a global node.
- Start every passive note with SET 1, SET 2, SET 3 or GLOBAL. RF wants the set named, without colour words.
- Write supports as `{"id": "..."}` objects.
- Leave out Sword Slash (a weapon attack) and meta gems such as Mortar Cannon.
- Don't add a `description` field.
- **Atlas passives** are in the same `passives` list, on trial (test 33). GGG's format never mentions the atlas, but the ids come from the same game table. The file loads fine with them in. The log's `[BuildPlanner]` lines say whether each file loaded.
- The other two `.build` files there are RF's downloads. Don't touch them.

## Craft to sell
**Target: a Ruby jewel with +2 to Maximum Rage** (2026-12-23). RF hasn't checked prices yet, so no go-ahead to spend.
- **Why this one:** jewel mods have no item level and equal weight (PoB data), so level 55 drops are as good as any. The plain gear bases NeverSink ranks as valuable all need item level 79 to 82. On poe.ninja 76% of characters wear a rare jewel, and Master at Arms with Eviscerate and one is 16,386 characters. In 14 players opened by hand, 10 of 14 rubies had Maximum Rage, always the top roll.
- **Good partners:** armour, attack, melee, sword or physical damage, area of effect; skill duration, Rage when hit, Rage on melee hit, critical damage. The list is a judgement from the same small sample.
- **Odds:** 1 ruby in 58 after a transmutation and an augmentation. From there a Regal adds a good partner 19% of the time. Regal plus one exalt: at least one 35%, both 4%.
- **Go only if** the cheapest rares with one partner cost about five times (blue price + 2 exalted). Break-even is about three times. If the blue alone sells well, sell it blue.
- **Prices** (poe.ninja, 2026-12-23, in exalted): Regal 0.89, augmentation 0.27, transmutation 0.26, Orb of Chance 14.7, Divine 303. So transmutations and augmentations are worth selling too. The currency page: `https://poe.ninja/poe2/api/economy/exchange/current/overview?league=Conquerors%20of%20Wraeclast&type=Currency`. Its build pages are behind a bot check for scripts, so open a few by hand in the browser only.
- Old guides say a jewel with three good mods rarely passes 1 Divine and that rubies sell worst. Those prices are from patch 0.3, before Duelists.

## The loot filter
RF's filter is `Mithrilborne - Strict trimmed`, made by `python loot_filter.py` from NeverSink's `3-STRICT` (1.0.1a, updated 2026-12-21). Both are local files in `Documents\My Games\Path of Exile 2`. The old files are in `.advisor/backup/`. The game has it loaded (its settings file, 2026-12-23).
- **RF's rule** (2026-12-23): RF buys gear, so white and blue gear only shows if it could beat buying. Up to area level 64:
  - White and blue: only one-hand swords from Cutlass (level 45) up, plus anything with 5% quality or more, for salvage (`selling.md`).
  - Yellow: all of it. RF disenchants the ones they don't wear for materials (RF, 2026-12-23).
  - Always shown: uniques, currency, gems, flasks, charms, jewels, bases with extra sockets or quality and special jewellery bases.
  - **White Heavy Belts and Utility Belts show too,** with a sound and a red beam (NeverSink's rule; RF met one on 2026-12-23). They aren't for wearing: an Orb of Chance turns a white item into a unique of its type or destroys it, and these can become Headhunter and Mageblood. The odds are tiny: one guide says 0.05 to 0.1% for Headhunter. **Sell the belt instead** (`selling.md`), and put no currency on it.
  - What it costs: fewer white and blue items to sell or salvage, so less gold and fewer Artificer's shards.
- **White and blue gear in maps** (area level 65 and up; RF, 2026-12-30: too many blues). NeverSink's Strict shows it on every good base and nearly all jewellery, for crafting, which RF doesn't do. So it's hidden, except:
  - anything with 5% quality or more (salvage), extra sockets, and white Heavy and Utility Belts;
  - anything of item level 82 and up, which NeverSink sorts. One-hand swords and blue gear with modifier tier 5 are hidden too since 2026-12-31 (RF).
  - Blue jewels, charms and flasks are untouched. Charms are the next to hide if RF still sees too many.
- **Yellows in maps** (RF, 2026-12-31: hide the plain ones). A plain yellow is worth about 0.07 exalted, so only two kinds show, at every map level:
  - **Teal text:** the game rates its modifiers high. NeverSink picks these by base: tier 3 and up on the best bases, tier 4 or 5 on weaker ones. The script adds all jewellery of tier 3 and up, and drops NeverSink's rules that show weaker yellows in plain text.
  - **Gold border:** 5% quality or more.
  - What it costs: Regal Shards, vendor gold, and the odd wearable drop with ordinary modifiers. RF buys gear, so that's fine. In the campaign every yellow still shows.
- **Quality** (2026-12-31): 5% or more always shows, on gear, flasks and charms, with a gold border that means salvage, whatever the colour. Teal text wins if a yellow has both. In maps NeverSink's Strict hides weapons and caster gear under 10%.
- **Uniques** (2026-12-31): a brown beam means disenchant, any other beam means look it up. The script gives a blue beam to every base with a unique asking 1 Chaos or more in `web/sells.js`, plus the anvil keepers. Run it again after refreshing that list.
- **To change what shows,** edit the lists at the top of `loot_filter.py`, run it, and have RF reselect the filter. Never edit NeverSink's files. `test_loot_filter.py` runs items through the rules.
- **It doesn't update itself.** A patch that renames an item makes the game reject the whole filter. The cure is the newest release from NeverSink's GitHub, then `python loot_filter.py`, then reselecting it in game. Patch 1.0.0c did this with the Crimson currencies.
- **Keep 3-STRICT** (sample drops run through each file, 2026-12-21). In the campaign it shows the same gear and currency as the softer ones, including blue swords for essences. It hides only trial keys under item level 45. `4-VERY-STRICT` and up hide blue swords, small gold piles and later low currency.
- **From area level 65**, every version except `0-SOFT` hides ordinary blue gear. Look again then if RF is still hunting blue swords.

## When GGG refuses the saved login
Only RF can sign in. Signing in on the website does nothing: it has to be the **Authorize with Path of Exile** button in the live planner (Start Live Planner.cmd, Import/Export tab).
- The planner waits only 60 seconds for the approval. It worked when the browser says "Authentication Successful" and the planner says "Authenticated".
- With PoE2 running, the planner then downloads the character itself, whichever build it has open, so it can stay open until the save is new.
- The planner only signs in and downloads. `live_planner.py` imports the download in our own engine (PoB 0.26.0), because the planner updates itself: 0.27.0 dropped the quest table the import needs, and the refresh of 2026-12-23 stopped with "Import incomplete".
- **If the planner updates itself on opening, the download never starts** (2026-12-30, to 0.28.1): the update wipes our hook, and the status stays at "Authorize in Path of Building". The login is saved anyway. Close the planner: `live_planner.py` then downloads the character itself, or run `now.py --fresh`.
- Closing the planner before that can freeze it with no window (2026-12-23). It then blocks every refresh and uses a full processor core. Ask RF before ending it.
