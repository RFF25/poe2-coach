# RF's goals and preferences

These are standing. Advice should serve them, and should say plainly when a goal costs real power. RF first set them on 2026-12-20 and corrected them on 2026-12-21.

## Build goals
Principles come from RF. How the build meets them today is a choice, and can change if something serves them better.

1. **Swords do the core damage.** Dual wield is the identity and feel of the build. Anything that isn't a sword shouldn't be relied on for core DPS. A two-hander isn't banned for being meta, but the build must not slowly become a two-hander build.
2. **All three weapon sets get used**, for different jobs. This is why RF took Master at Arms, and it matters more than what any one set holds. **Set 3 can be anything that earns its place**, within goal 1.
   - Today: a shield, as a rarely used button for when RF is nearly dead. RF made it "current", not permanent (2026-12-21), so better ideas are welcome.
3. **Elemental damage is part of the build.** Any element counts.
   - Today: lightning, because Charged Slash clears with it. That isn't a commitment to lightning.
4. **Good at everything**: clear, bosses and survivability. Don't trade one away to win another without saying so.

**When goals clash**, RF hasn't set an order. Show what each side costs and let RF choose.

**Not a meta copy.** RF knowingly plays off-meta. RF's worry (2026-12-21) is the plan turning into the latest or most clicked build online. Popularity is never a reason. Every borrowed piece has to name the goal it serves.

## Play preferences
- **Bosses die fast.** Effects that ramp up over a fight, such as Attrition, are poor picks.
- **Clear:** RF wants a full screen clear from one ability, Charged Slash. The complaint is reach, not damage: bolts should bounce more and further.
- **Running speed counts, most of all in SET 2** (RF, 2026-12-30). That's the set RF crosses maps and clears trash in. The sim scores it at zero, so weigh it by hand.
- For set 3, RF has leaned toward a boss setup or burst over more trash clear.
- Spear animations feel too slow.
- RF parries well and builds the boss sequence around the parry.

## How RF likes to work
- **Coaching is live.** RF plays while talking, often by voice. Answer the question first, in a line or two RF can act on mid-game, and keep the workings for when RF asks.
- **One whole plan, revised as we learn** (2026-12-21). RF asked for the entire build with full paths for every set, not a step at a time.
- Goal-level guidance and full paths beat a list of similarly named small nodes.
- **Judge every choice by the finished build, not by today's gear** (RF, 2026-12-23). Never spend passives or lasting gems to patch a leveling item that will be replaced. Ask what is strongest for the whole character, then use gear to fill the gap.
- **RF is better than the tool at comparing gear.** Spend effort on skills, passives, sequences and combination maths, which can't be done in your head and which the game has no combat log for. RF still asks gear questions, and those deserve real answers.
- RF catches real errors by asking "why". Check the mechanism again before defending a number.
- **Socketed supports can be placeholders** (RF, 2026-12-23). RF fills a socket with whatever is to hand until something better comes. Don't treat what's in the save as chosen or irreplaceable. The keepers are the supports in the level 90 list (`endgame-plan.md`, Gems); anything else is free to replace, with no need to defend it. `unlock.py` already tries a swap against every socket.
- **Skill slots are the constraint, not skill gems** (RF, 2026-12-21). One is open (RF, 2026-12-31). **What RF wants in it:** a buff, a long-cooldown hit bigger than the core skills, something that replaces a core skill in one specific case, or a long boss debuff. Nothing that competes with Charged Slash. The advice is Sandblast (`build.md`, The open skill slot). Sockets, Spirit and attributes are also tight.
- RF isn't following a guide (2026-12-19). The two other builds in the BuildPlanner folder are references.

## Finding gear and trading (RF, 2026-12-21)
RF plays self-found now and is open to trading **if the coach does almost all the work**. RF won't spend time searching the trade site.
- **Boots: movement speed is the one hard requirement** (RF, 2026-12-21). Never suggest slower boots. RF asked for a yellow pair above the worn 20%; link sent for 25% or more, up to 1 exalted, nothing bought yet. Look again at level 52, when 30% can be worn.
- **Mana never leads a gear choice** (RF, 2026-12-23, for every slot). RF doesn't want worse gear, or a lower-value mod over a more important one, to fix mana. The weapon runes were that mistake, and so was a belt search that required mana. Rank gear by damage and survivability; mana on it is a bonus. Fix mana with support gems first, and accept being a bit short while leveling.
- **New gloves must not lose damage** (RF, 2026-12-29). Gloves are a good source of flat added damage, so any search or comparison keeps at least what the worn pair adds. Thresholds: `build.md`, Gear.
- **Regeneration comes before life on gear** while Igniferis is worn (RF, 2026-12-23), because it counts double. It still needs some life beside it.
- **Strength and Dexterity are one pool** (RF, 2026-12-23). RF swaps attribute passives between them easily, so only the total matters. **Intelligence is the one RF doesn't like spending passives on.** `trade.py` and `unlock.py` follow this: Dexterity or Intelligence on gear counts like Strength, because it frees a passive.
- **What RF wants on a ring** (RF, 2026-12-31): added physical damage first, then regeneration and resistances. Life comes after those. Leech is only a bonus (`build.md`, Gear).
- **Instant buyout only** (RF, 2026-12-21). Never suggest whispering a seller or trading in person. `trade.py` links already filter for it (`securable`); keep it in any link built by hand.
- **The coach:** notices when a slot is holding the build back, decides exactly what to look for, sets a price ceiling, and hands over one ready search. Only bring it up when the gain is worth stopping for.
- The tool for this is `trade.py`; see `tools.md`.
- **RF:** opens the link and buys. The trade site blocks the coach's browser with a bot check, and the coach can't buy in game.
- **Spending while leveling** (RF agreed, 2026-12-21). Gear bought now gets replaced within 15 to 20 levels, so keep it cheap. These are defaults, not hard rules; RF decides each time:
  - About 1 exalted per slot. RF spent real exalteds on two slots, the off-hand sword and the helmet, and has both now (2026-12-23). Belts only for small currency.
  - **Skill upgrades can cost more** (RF, 2027-01-01): "a handful of exalts for a meaningful skill upgrade is easily worth the cost." That covers bought supports and uncut gems. Say what it adds and the price.
  - **10% is the bar for showing RF a gear deal, not a reason to buy.** Under it, don't mention it. Over it, give the gain and the price and let RF judge. RF probably wouldn't spend 1 exalted on 11%.
  - The big wins come from stale gear: a piece 15 levels old can be a massive upgrade. Look for those first.
  - One shopping trip at a time, not item by item. **How soon to look again depends on the gear** (RF, 2026-12-21): each check-in sets the next one for each slot, 3 to 5 levels later. A slot that is still weak gets 3, a strong one gets 5 or is left alone. An amazing sword doesn't need a look 3 levels later; weak armour does.
  - Never on a timer. Shop at a check-in or when RF asks. **Mid-map is a good time to prepare it**: have the slots, limits and links ready, so RF can look when they reach town. RF ignores the chat while fighting, so it doesn't interrupt.
  - Save the bulk of the currency for about level 65, when gear starts to last.
- **The coach can't see RF's stash.** The login it uses covers characters only, and no stash access for PoE2 turned up (2026-12-21). RF pastes items instead.
- **Drops:** in maps, RF only wants to see gear worth reading or salvaging: no plain yellows, and no plain white or blue gear, swords included (2026-12-31). Sorting drops should take almost no time. RF never holds Alt. The loot filter does this: `tools.md`.
- Say when self-found is good enough. Trading is a tool, not the default.

## Currency (RF, 2026-12-23)
- **Sell Regals by default.** RF doesn't want to work out whether finishing an item with exalts pays. Cheap crafting is for selling, not for RF's own gear.
- **Spare yellows and uniques:** RF wants some return for almost no effort, not the best price (2026-12-23). `selling.md`.
- **One narrow craft-to-sell target at a time,** using a transmutation, an augmentation and a Regal, with at most one exalt, and only for a lopsided payout. The current target is in `tools.md`, Craft to sell.
- Said on a call: keep Divines for gear at level 80 and up, spend exalts on leveling gear because they lose value, and measure value in Divines.
