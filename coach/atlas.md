# Atlas tree

The atlas tree changes the maps, never the character. Written 2026-12-29 at level 70, from guide sites for 1.0; nobody has checked it in game. The first pick order is our own judgement for a fragile melee build. The guides start with extra rares instead.

## The basics
- The core tree takes 75 points and more than 75 can be earned, so it all fills in the end. **Only the order matters.**
- **Points** (atlaspoe2.wiki): 1 for each Ancient Modifier map in the Precursor Fortress, 3 for each Arbiter kill, and some from quests. Only the player who opened the area gets them. Ordinary maps give none.
- **What RF has taken** is in the game log: `now.py` doesn't print it, so search Client.txt for `allocated passive skill id: White`.
- Points can't be refunded (one guide; the others don't say). Pick-one nodes can probably be switched freely, but the guides aren't sure.
- Each league mechanic (Breach, Ritual, Delirium, Abyss and so on) has its own tree with its own points. Spending there takes nothing from the core tree. A pinnacle boss kill gives 3 points in its own tree, again only to whoever opened it.

## Order for this build
**The order also goes in the in-game build file** (the `atlas` list in `endgame-plan.json`), to see whether the game marks it on the atlas tree: test 33. Change both together.

Links and effects from atlaspoe2.wiki/passive-tree (read 2026-12-30), checked against the game's data (repoe-fork.github.io, `poe2/passive_skill_trees/Atlas.json`, 2026-12-31). Every branch leaves from Start, so each is separate. One point a node.
1. **Eons of Domination**, through Fellow Outcasts and Dressed in Fineries: 10% more Waystones from map bosses, 20% more boss rarity, Overseer tablets. **RF took these three on 2026-12-29 and 30.** The other way in is Serle's Legacy and Energised Runes. Stop there: the nodes past it add rares, Rogue Exiles or Summoning Circles, and lead to Mutating Monsters.
2. **Scattered Relics** (four times the Shrines), **Seasonal Blessing** (Shrine buffs 50% stronger and longer), **Eons of Contamination** (110% more magic monsters, 10% more Waystones from map bosses). Three points. **RF took these three on 2026-12-30 and 31.** Shrines make RF stronger, and magic packs are what Charged Slash clears. The other way in, Treasured Caches, puts an extra pack on every strongbox.
3. **Next: Divined Blessing**, one point past Seasonal Blessing, choosing Enlightening Shrines: more of them, and 15% more experience from the monsters around them.
4. **Edict's Aftermath**, **Multi-Dimensional Lattice**, **Eons of Escalation**: 75% more rares, one of them duplicated, 10% more Waystones from map bosses. The best loot and the most dangerous, so take it once maps are clean: about five in a row with no death. This way in adds Essence monsters, which RF can leave alone; the other, Delwyn's Tracking, adds spirits that can possess map bosses.

## Leave until defences are better
- Blood on the Stones (tougher Summoning Circles) and Treasured Caches.
- Well-equipped Opponents was on this list, and RF took it on 2026-12-31. It's harmless: it only changes what Rogue Exiles wear and drop, not how many there are. Choose Strength.
- After a Gateway, in level 70+ areas: Adaptive Biology, Mutating Monsters and Nemesis Rising all give rares more modifiers. On The Journey Ahead, choose rarity, not monster effectiveness.

## Tablets
From guides for 1.0 (2026-12-30), unchecked in game. **More tablets than Waystones is normal:** a tablet lasts 10 maps.
- **How:** put them in the Map Device beside the Waystone. The Waystone's modifier count sets the slots: none 0, 1 or 2 gives 1, 3 to 5 gives 2, 6 gives 3. More modifiers also mean fewer revives, so 3 or 4 is plenty for this build. A failed map still costs each tablet a use.
- **Run** the blue and yellow ones. Best line: **of the Cartographer**, 30 to 40% more Waystones, on any type. Overseer can also roll of Pathways, 18 to 30% more Waystones from map bosses.
- **Leave out for now:** Challenger's (stronger monsters), Abyss with of Escalation, and Irradiated (monsters 1 level higher). Overseer makes the map boss a harder one.
- **Sell white ones white.** Blue asks less than white for every type but Delirium, where the gap is small. Asking prices, poe.ninja 2026-12-30, in Chaos (about 24 exalted each), white / blue / yellow: Abyss 4.1 / 3.3 / 2.0, Ritual 4.1 / 2.0 / 1.0, Irradiated 2.0 / 0.8 / 0.4, Breach 1.6 / 1.0 / 0.4, Delirium 1.4 / 1.9 / 1.0, Expedition 1.4 / 0.4 / 0.04, Temple 0.7 / 0.3 / 0.2. White Overseer asks 14 on about 10 listings, so check it first; blue and yellow 0.4.
- **Falling fast:** yellow ones lost 33 to 93% in a week. Sell soon, don't hoard.
- **Yellow ones to price-check before running:** increased Rarity of Items Found; Ritual with a chance for favours to become Omens; Breach with Hiveblood.
- **White Waystones too low to run sell** for about 8 to 11 exalted each (tiers 1 to 5, asking prices, one tracker, poe2way.com, 2026-12-30). Tier 6 to 8 ask less, 5 to 7, so selling low and buying a little higher costs about nothing. Combining three into one a tier up loses value. The prices RF uses for both are in the app's What sells tab.
- **Make one blue** only when it's going to be run anyway.

Sources: ninthskygames.com, cfnboost.com, dtgre.com and note.com/poe2note (tablets), poe.ninja; atlaspoe2.wiki/passive-tree, pathofexile2guide.com/atlas-tree, outputlag.com, metabot.gg.
