# Selling spare yellows and uniques

RF wants some return for spare items with almost no effort, not the best price (RF, 2026-12-23). Checked 2026-12-23, patch 1.0.0c. Craft to sell is separate: `tools.md`.

**[C]** = a current source says so. **[G]** = the coach's guess, not tested.

## The routine
**RF, 2026-12-31: listing and reading take too long.** So only three kinds of drop get looked at, each has a fixed price, and nothing is repriced. This table is the app's Play tab (`web/play.js`); change both together. The first line that fits wins.

| Drop | Do |
|---|---|
| White Heavy Belt or Utility Belt | List for 8 Chaos |
| Yellow with teal text | Identify. List for 3 exalted **[G]** if it has any one of: +2 skill levels (+3 on a weapon), 30% movement speed, 135% physical damage, 43 Spirit. If not, disenchant it |
| Unique with any beam except brown | Look it up in the app's Uniques list. 1 Chaos (20 exalted) or more: list a little under that. If not, disenchant it. Six are worth keeping for the anvil |
| Gold border (5% quality or more), or extra sockets | Salvage, unread |
| Unique with a brown beam | Disenchant, unread |
| Any other gear | Leave it. The filter hides it in maps |

- **Once a week:** take the money from Ange's Earnings tab, and disenchant what hasn't sold.
- **Looks like 1 Divine or more:** stop and ask the coach first.
- **What this gives up:** ordinary yellows that would sell for about 1 exalted, and uniques asking 5 to 19. RF's time is worth more.

## Where the values come from
- **White belts:** over 30 trade chat ads on 2026-12-29 to 31 asked 13 to 25 Divine for 20 to 30 belts, so roughly 0.4 to 0.9 Divine each. People gamble Orbs of Chance on them for Headhunter and Mageblood. These are bulk asking prices, not sales, so 8 Chaos (half a Divine) is a starting guess. Correct it once RF has sold one. Never use an Orb of Chance on one: it costs about 10 exalted, and it destroys a belt worth far more.
- **Leveling yellows:** RF looked at the market on 2026-12-23. Most went for well under 5 exalted, and some under 2.
- **Disenchanting:** a unique gives 1 Chance Shard, a yellow 1 Regal Shard (2 with six modifiers), and ten shards make the orb **[C]**. Prices are in `web/sells.js`: on 2026-12-30 that was about 1 exalted for a unique and 0.07 for a yellow.

- **Salvaging quality:** two guides say it pays 1 orb for each 5% of quality, with a chance of one more for the remainder; a third disagrees, and RF hasn't checked. NeverSink's filter backs the two: it labels 10% and up "Double Quality Currencies" and less than 10% "Single". Flasks and charms give Glassblower's Baubles (2.6 exalted, 2026-12-30). Whetstones (weapons), Armourer's Scraps (armour, shields) and Arcanist's Etchers (wands, staves, sceptres) were 1.6 to 1.9 exalted each (`web/sells.js`), so a 10% white is worth about 3 to 4 exalted, some 50 times a yellow's shard. Colour doesn't matter, and it needn't be identified. A socket gives 1 Artificer's Shard, about 0.1 exalted.

**Before disenchanting a low-level unique weapon or armour, check its upgraded version.** Uniques that normally drop below level 55 can have their base upgraded to Runeforged or Runemastered at the Verisium Anvil (unlocked in Act 3) **[C]**, by search summary. The upgraded one can be worth far more: on poe.ninja, 2026-12-29, Double Vision asked about 0.2 exalted plain (10,000 listed), 48 Runeforged (40 listed) and 96 Runemastered (70 listed). The upgrade's cost isn't known yet, so compare it with the price first; few listings also means a slow or uncertain sale. The same day an Orb of Chance was about 12 exalted, so a disenchanted unique was about 1.2.

**Worth keeping for the anvil** (poe.ninja asking prices, 2026-12-29, upgraded version): Widowhail about 105 exalted, Double Vision 48 to 96, Jarngreipr 50, Doedre's Tenure 50. If the upgrade can't be done yet, stash these rather than disenchant them; check prices again before upgrading, because most were falling. Necromantle (about 7) isn't worth keeping. Thunderstep asked about 220 exalted upgraded on 2026-12-30 (about 2.6 plain), the best found so far. Daresso's Defiance asked about 65 upgraded that day, but had fallen 69% in a week.

**Enfolding Dawn is one to check at the anvil** (poe.ninja asking prices, 2026-12-30): about 1 exalted plain (8,000 listed), about 4.2 Chaos or roughly 100 exalted Runemastered (200 listed, up 22% in a week). Its own cost isn't known. Two other uniques at a similar tier needed 520 to 590 Verisium and one Crest, from guides. Read the anvil's cost before paying, and don't take the cheap Runeforged step first: one guide says an item can't be upgraded twice.

Sell the finished orbs on Ange's Currency Exchange. It needs no paid tab. These are today's numbers, and exalts lose value. Keep a unique's bottom price above a tenth of an Orb of Chance.

## Uniques: the beam sorts them
`loot_filter.py` reads the app's Uniques list, so refresh the filter after refreshing that list. It goes by base type, so a bright beam is a reason to look, not a price.
- **Brown beam:** no unique on that base asks 1 Chaos. Disenchant it.
- **Any other beam:** look it up. Pink means NeverSink doesn't know the base.

**The Uniques list in the app** (`web/sells.js`, RF, 2026-12-30) holds every plain unique asking 5 exalted or more, upgraded versions left out. To refresh it, read `https://poe.ninja/poe2/api/economy/stash/current/item/overview?league=Conquerors%20of%20Wraeclast&type=UniqueWeapons` and the same for Armours, Accessories, Flasks, Charms, Jewels, SanctumRelics and Tablets; `primaryValue` times `core.rates.exalted` is the price.

## Yellows: what to look for
**The list is the app's What sells tab**, and its numbers live in `web/sells.js`. It covers drops from item level 65 to 75. The values are strong rolls from PoB's mod data. What buyers want is the coach's judgement **[G]**: two guides read on 2026-12-29 gave no numbers by item type. Fix the list as RF learns what sells, and raise it when the maps drop item level 75 and up.

- **Teal text on the ground** before identifying: the game rates its modifiers high (tier 3 or better). Only these get read. The quick check in the table above is the "any one of these" half of the list; the cards are for a second look.

The buyer also pays gold, sometimes thousands (one guide shows 16,054 on boots priced at 15 exalted), so filler yellows sell badly even when cheap.

## How selling works **[C]**
- **Needs:** Ange in the hideout (Act 4, the Hostile Takeover quest) and one Merchant's Tab. Not in Solo Self-Found.
- **Offline is fine.** The buyer travels to the hideout and buys from Ange. No whispers.
- **Gold:** the buyer pays it. Listing and selling cost RF nothing.
- **Mistakes:** there is a short moment to take a new listing back. After that, repricing or removing has a cooldown. GGG doesn't give the length; guides say 8 or 10 minutes. Never list something RF might still want.
- **Currency can't go in the tab.** It goes on the Currency Exchange.
- **Exact clicks aren't confirmed.** A price box should open when the item goes in; to change a price, right-click the item **[G]**. Correct this once RF has done it.
- **Shift+Alt+click** came in 0.5.0. Two December guides say it still works in 1.0, two say unconfirmed. It doesn't work in maps. Backup: press `/` for the market and type the name.

## The tab: RF has it
RF converted an old Premium tab for free on 2026-12-23. Two of the three old tabs were eligible. Use it through Ange, Manage Shop; it can't be opened from the stash.

- **Another one** (if an eligible tab is left): sign in on pathofexile.com, open `pathofexile2.com/support/merchants-tabs`, and press Upgrade to a Merchant's Tab on its row. It's permanent, and it changes the tab in PoE1 too. One tab is enough for this routine.
- **A tab named `~price 1 exalted` prices everything in it at 1 exalted** if it is set to public, for buyers who whisper. Keep good items out of it, or turn public off.

## Not known yet
- The log shows RF in a Shoreline Hideout on 2026-12-23, the one that quest unlocks, so Ange is probably ready.
- Whether single white belts sell at 8 Chaos, and quick-check yellows at 3 exalted.

## Sources
- GGG, Asynchronous Trade FAQ, 2025-08-25: `pathofexile.com/forum/view-thread/3828185`. Tab price, conversion, buyer's gold, Earnings, cooldown. Old, but the guides below still agree.
- Mythras trading guide, 2026-12-17: `gamertagmythras.com/blog/path-of-exile-2/path-of-exile-2-trading-guide`. Checked against the 1.0 notes; prices, sale, Ange's quest.
- VGTimes, 2026-12-13, `vgtimes.com/guides/177726-...`: free conversion, remembered price. Outputlag, 2026-12-11: gold examples.
- Price checks and signs: CFNBoost, 2026-12-23; games.gg, 2026-12-18. 10 minutes: unstoppablepoe.com, 2026-11-28.
- Converting a tab: `note.com/bluepg/n/n73d9ffae51be`, 2026-12-13, by a player who did it that day. Rules also on `poedb.tw/us/Merchants_Tab`, a copy of GGG's FAQ.
- Disenchanting: poe2wiki Vendor and Regal Shard pages, by search summary (the site blocks the coach).
- Orb prices: poe.ninja currency page, 2026-12-23.
