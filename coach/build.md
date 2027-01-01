# The build: how it works and what to change

What RF is wearing, socketing and allocating changes hourly, so it isn't written here. **Run `python now.py` for that.** This file holds what the save can't show: which set each skill fires from, how to play the sequences, the rules behind the layout, and what to change next.

Reasons and rejected ideas are in `decisions.md`. Things marked **unverified** are in `open-tests.md`. The path to level 90 is in `endgame-plan.md`. Numbers come from the level 47 save of 2026-12-21 unless they say otherwise.

## The three sets
| Set | Weapons | Job | Mastery |
|---|---|---|---|
| **1** | Dual swords | Bosses, rares and the parry | Conviction: Physical Damage with Hits is Lucky, Final Strikes can be performed twice, 20% of Blood Loss leeched on killing blow |
| **2** | The same two swords | Packs | Determination: a kill Intimidates enemies in your Presence, one Strike every 6 seconds is Vampirically Boosted, Parried lasts 1 second longer |
| **3** | One sword and a tower shield, "Hate Bastion" | Emergency: block and heal when nearly dead | Consideration is free to take: +15% block chance, 10% increased Spirit |

### Which set each skill fires from
| Skill | Bound to | Why |
|---|---|---|
| Parry | **Set 1 only** | The **off-hand** sword grants it, and only while dual wielding. The game data lists it on every ordinary one-hand sword base, so Blood Beak, Viper Needle and the Kopis should all give it there (test 19). A tower shield grants Raise Shield instead |
| Sword Slash | **Set 1 only** (RF) | Boss skill. Pressing it swaps to set 1's boss passives |
| Charged Slash | **Set 2 only** (RF) | Pack skill. Pressing it swaps to set 2's pack passives |
| Bloodied Blade, Blade Conduit, Rending Dash | **Sets 1 and 2** | Used in both sequences, so they fire from the sword set in hand. Not set 3: there they would fire with the shield in hand instead of taking you back. Rending Dash culls, and Cull the Hordes is a set 1 passive |
| Intimidate | **Set 1 only** | Boss skill (RF, 2027-01-01). Pressing it brings back set 1's boss passives. See "Warcries" |
| Raise Shield (from the shield) | Set 3 only | Nothing else fires from set 3 |
| Open skill slot: Sandblast | Sets 1 and 2 | See "The open skill slot" |
| War Banner, Herald of Blood, Berserk, Blood of the Arena | All three sets | War Banner bound to set 3 alone built no Glory (RF tested) |

The character import doesn't show bindings. Ask RF; don't infer them from the save. RF gave Sword Slash and Charged Slash's on 2026-12-21; the rest are the advice.

The first pack after a boss: Bloodied Blade fires from set 1, then Charged Slash swaps to set 2 between them. Whether Ready Stance survives that swap is test 11. Until it's known, swap by hand before the pack.

## How weapon sets work
- A skill bound to one set swaps you to that set when you press it. An unbound skill fires from the current set.
- Any weapon can sit in any mix of sets (RF confirmed). Each mastery can be in one set only (RF confirmed), and it isn't tied to the weapon held.
- **A weapon set point buys one node in each set.** You pay for the biggest set only. Smaller sets fill up to that size for free.
- **A set passive only helps skills fired from that set.** Moving a skill to another set costs it every node it leaves behind.
- A node only one set uses belongs in that set. A node both sword sets use belongs in the global tree.
- Manifold Master turns 6 passive points into weapon set points. Sets 1 and 2 use them, so it pays for itself even if set 3 does nothing.

## Boss sequence
**Nearly dead (set 3):** hold Raise Shield, drink the life flask behind it, then use any set 1 or 2 skill to get back. Letting go of the shield doesn't leave set 3 by itself (RF).

**Opener:** Blade Conduit → **Parry** → Intimidate → **Bloodied Blade** → **Sword Slash**
1. **Blade Conduit** leaves Shocked Ground under the boss while you wait for its swing.
2. **Parry** the swing. The boss is Parried: it takes 50% more attack damage.
3. **Intimidate.** Uniques count as 20 power, so it empowers at least 2 attacks. RF wants those to be the next two.
4. **Bloodied Blade** spends Parried and puts you in Blood Stance.
5. **Sword Slash** right away. From Blood Stance it releases a blood wave that sets the big bleed.

**Loop:** Bloodied Blade → Sword Slash. Use Blade Conduit on cooldown, after a Sword Slash. **Intimidate about every 8 seconds, in a moment you can't attack anyway:** the boss winding up, or you repositioning, within 4 metres. See "Warcries".

**Finish:** Rending Dash when the boss is in cull range.

Rules:
- **Nothing that hits goes between Parry and Bloodied Blade.** The first hit after a parry probably removes Parried (unverified). A warcry isn't a hit.
- **Nothing at all goes between Bloodied Blade and Sword Slash.** It ends Blood Stance and loses the bleed.
- Don't use Charged Slash on bosses. RF dropped the old "Charged Slash until Shocked" opener.

**The Intimidate question.** RF chose Intimidate after the parry. An earlier sim scored that 25% worse over the first 6 seconds, because the 0.8 second cast eats into the Parried window. That sim doesn't count Intimidate's empowered shockwaves, which are the whole reason for the order, so it can't settle it. If Parried runs out before Bloodied Blade lands, cast Intimidate before the parry instead.

**Better order to try: Parry → hold Bloodied Blade → Intimidate → Sword Slash** (coach, 2027-01-01, test 3). "Warcries and Marks maintain Ready Stance when used", and Blood Stance "otherwise functions identically" (poe2db). So the shout can go inside the stance. Bloodied Blade then lands about 0.7 seconds after the parry instead of 1.7, so the window stops mattering. It costs nothing else: Bloodied Blade misses 10% Intimidate, about 1,500 damage. Keep the old order until RF has seen the blood wave after a shout.

**Frenzy opener:** kill something with Rending Dash just before the boss. The Frenzy Charge lets Bloodied Blade enter Blood Stance with no parry. Open Bloodied Blade → Sword Slash, and save the parry for about 8 seconds in, when the bleed ends. Sim: +19% over the first 10 seconds against opening with neither, about the same as a parry.

## Pack sequence (set 2)
1. **Rending Dash** in. Each kill gives a Frenzy Charge.
2. **Blade Conduit** in the middle of a big pack. RF skips it on small ones (2026-12-23).
3. **Bloodied Blade**, held, for Ready Stance.
4. **Charged Slash**: the spin plus 5 lightning bolts that chain.
5. Repeat 3 and 4. Small packs only need 3 and 4.

- From Ready Stance, Charged Slash can't Shock. Blade Conduit's Shocked Ground is the main Shock source.
- Damage is roughly half spin, half bolts. Area scales the spin; lightning scales both.
- After a parry you're in set 1. Swap by hand to clear with set 2's passives.

## Warcries
**Intimidate is for bosses only** (RF, 2027-01-01). RF had also used it in thick packs, believing kills fired it. They don't, by the data, so packs don't need the button.

- **Determination doesn't fire the skill.** A kill puts the Intimidated debuff on everything in RF's Presence: 10% more damage taken and 10% less damage dealt. The stat is `chance_to_intimidate_enemies_in_presence_on_killing_blow`, and two two-handed swords have the same line built in. So no shockwaves, Rage, Glory or cooldown, and no support on the Intimidate gem touches it. Not checked in game (test 34). It still earns set 2's mastery: packs get the debuff free after the first kill.
- **When to shout on a boss.** The debuff lasts 8 seconds and the shout takes 0.8. By hand, over a 60 second fight against never shouting:
  - In moments RF couldn't attack anyway, every 8 seconds: **about +13%**.
  - In place of attacks: +2% every 8 seconds, +1% every 5.7. So never cut off a good attack window for it.
  - Either way the boss deals 10% less damage.
- **Supports, for bosses only** (same hand timeline):
  - **Raging Cry:** the best. 16 Rage at the start, when RF has none: +5% over 20 seconds, +2% over 60.
  - **Cooldown Recovery II:** ready at 5.7 seconds, so there are 2.3 seconds to wait for a free moment before the debuff drops. Mobility (tier 3, green), which makes RF walk faster while shouting, is the other choice.
  - **Reprieve:** no better blue. Whether its slow is weaker on bosses isn't known.
  - **Corrupting Cry II** (tier 5, red) **in Tireless's place:** about +1% against Tireless's 0.3%. Tiny, so only with a spare level 5.
  - **Exposing Cry:** bosses lose 15% elemental resistance, half the normal amount. That's +1.7% while it's on (sim), 5 seconds in 8, if the shockwaves apply it at all. No.
  - **Battershout** uses up the broken armour Shattering Parry makes. No.
- **No second warcry** (level 76 save, area level 68):
  - **Infernal Cry:** +7% on Sword Slash (Brutality II and boss fire resistance), +17% on Charged Slash. A shout gains about 6,000 on a boss and costs 47,000. In packs, at most 12,400 an enemy for 13,400. Gem level 15 needs 113 Strength.
  - **Whispers of the Damned:** the same with chaos, +18%. It needs 62 Intelligence at level 15; RF's reaches gem level 7.
  - **Seismic Cry:** empowers Slams, and RF has none. It does Heavy Stun a Primed boss, which nobody has scored.
  - **Fortifying Cry:** needs the shield, so set 3 only. About 240 Guard against a boss.
  - **Ancestral Cry:** fills from Igniting. The other two need a Talisman.
- **The body armour's 4 Glory a shout is about 4% faster War Banner on a boss:** one hit gives 10, up to twice a second. Not a reason to shout.

## Which skill carries Rage
RF asked whether Rage III should leave Bloodied Blade for something that hits more enemies (2027-01-01). **No, it stays.**

- **Only one hit every 0.5 seconds can give Rage** (the game's own text, poe2db and metabot.gg, 1.0.1). Ten enemies at once give the same 5 as one, so how often a skill is used matters, not how many it hits. Bloodied Blade is the only skill in both loops. Charged Slash's bolts don't count as melee anyway (PoB data).
- **On Charged Slash instead** (by hand, Berserk on): -2 to -6% in packs if the spin gains once; anywhere from -2 to +19% if its three hits spread past half a second. Either way it costs a damage socket and leaves bosses with Rage from Intimidate only, about -17%.
- **On Sword Slash instead:** -1% on a boss, before counting the damage support it would push out.
- **Bloodied Blade's own damage is small,** so a damage support there is worth about 1% on a boss (sim). Its Rage is worth about 17%.
- **Rage falls only after 4 seconds without a gain** or a hit taken, then 5 a second.
- **The one worth adding: Rage II (tier 4, red) on Rending Dash in Heavy Swing's place.** The dash opens each pack, so its 5 Rage lands before the first slash. By hand, about +7 to 15% in most packs 3 to 8 seconds apart, up to +30%, and only +1.5% if RF already arrives full. Heavy Swing there is about +3%. Check test 27 first: below about 20 Rage on arrival, swap.

## Using Frenzy Charges
RF asked how to get more from them (2026-12-21). A charge does nothing by itself; you hold up to 3 for 15 seconds. Rending Dash is the only source today: 1 per normal or magic kill, 2 per rare, 3 per unique. So packs supply them steadily and a lone boss doesn't. Bloodied Blade spends one per use.

- **Echoing Strikes, for reference** (tier 9 skill gem, no Spirit). It spends every charge, and the next Strike gets one afterimage plus one per charge, each repeating it in another place at full damage (PoB data). Charged Slash is a Strike. By hand on PoB hits, that Charged Slash is worth 1.6 times its damage per second with 1 charge and 2.5 times with 3 if the copies overlap; spread out, it's reach. Costs 0.8 seconds, 45 mana and a 10.8 second cooldown at gem level 11.
  - **Order with it:** Blade Conduit, hold Bloodied Blade, Rending Dash, Echoing Strikes, Charged Slash. Bloodied Blade goes before the dash so it doesn't eat the new charges. On cooldown, use the normal sequence.
  - Rending Dash and Echoing Strikes both keep Ready Stance (PoB data), so that order works on paper. Bloodied Blade eats a charge if it comes after the dash.
  - **RF turned it down for the slot** (2026-12-31): it competes with Charged Slash. At gem level 15: 10 second cooldown, 58 mana; one Charged Slash becomes 3 with one charge, 5 with three.
  - **Slicing Winds** (tier 7, 49 mana, no Spirit). Spends every charge; 6 seconds each. While up, by hand on PoB hits: +3% from added physical, a 4 metre wave on every sword attack worth 4 to 7% on a boss and less in packs, and Wind Blades that take 2 seconds to go off unless Rending Dash sets them off. A lone boss gives no charges to keep it up.
  - **Not Infernal Cry:** see "Warcries".
- **Bosses:** walk in with a charge and use the Frenzy opener above. Don't plan on refilling.
- **Eviscerate** (tier 11): three charges before the first parry are +30% over 10 seconds and +14% over 20, if both swords hit. It does nothing without charges, and it's the popular Master at Arms skill, so it's RF's call.
- **Wind Blades support** (tier 5, green) on Sword Slash, set off by Rending Dash: +17% boss damage over 10 seconds and +24% over 20 as an added support, no charges needed. It costs about 45 mana a second against 30 regenerated. `unlock.py` can't see it.
- **Skip** the Frenzy damage passives (9 points; the plan's own do as well and add toughness) and Bait and Switch (it costs Karui Artefacts).

These numbers are from a subagent's own timeline on PoB hits, not `sequence.lua`, with mana ignored.

## Passive rules
`now.py` lists the next milestone's missing nodes by set. The whole path is in `endgame-plan.md`.

Warnings that hold at every stage:
- Stop set 2's lightning line before Coursing Energy (50687).
- No Utility Ordnance (17303): it takes 80% off grenade damage.
- No Flash Grenade ever: Sand in the Eyes turns your own Blind on you.
- Spirit of Daresso scores 0 in the sim because PoB doesn't read "Echoed". By hand it's about +9%.
- Blood Stance counts as Ready Stance, so Initiative, Deadly Flourish and Slicing Stance work on bosses. "Skills used while Readied" boosts only the skill used from the stance (Sword Slash, Charged Slash). "If you have used a skill from Ready Stance Recently" boosts everything for 4 seconds after it.

Skip:
- Sword Range 10783 and 9762: +0.1 m and no damage; they lead nowhere.
- The Rage nodes, for now. RF asked on 2026-12-23. Full Rage (30) is 30% more attack damage, and RF already holds about 26 to 28 on a boss from Rage I, Wings of Caelyn and Raging Cry (hand timeline on PoB swing times).
  - **More maximum Rage:** +14 for 8 points through Battle Trance (37276), about +8% boss and +9% in packs. That's 1.0 to 1.2% a point, against about 2.6% boss and 2% clear a point for M2. It ties with M3 and M4 points, so weigh it at the next plan revision.
  - **More Rage per hit:** 55746, 61935 and 4624 are +3 for 4 points. Not with Rage II in Bloodied Blade: about +4% in the finished build, the same as the planned points they'd push out (`endgame-plan.md`).
  - **Battle Trance can also be an amulet anoint** (poe2db: Concentrated Liquid Isolation, Liquid Disgust, Concentrated Liquid Fear): +8 for no points, about +5%. Igniferis has no anoint yet. Not compared with other anoints or priced.
- Combatant (11037), and Parried magnitude or duration nodes: Parried is used up by one hit.

## Set 3: the shield, for now
**RF made the shield the current set 3 on 2026-12-21, still open to other ideas.** Any weapon and any job can go here, within `goals.md`. The crossbow totem it replaced is kept whole under `parked_set3` in `endgame-plan.json`: its passives, mastery and skill.

**In the plan:** 30 SET 3 passives, 20 in M1, 7 in M2, 3 in M4. All free alongside sets 1 and 2, none shared with them. Near death, with Hate Bastion and today's flask, against set 2 (15:56 save, sim plus hand sums for healing):

| SET 3 points | Healing with the flask | Toughness |
|---|---|---|
| Set 2 as it is | 214 a second | |
| 0 | 214 | +44% |
| 5, to **Desperate Times** | 318 | +44% |
| 10, with **Hard to Kill** and **Defiance** | 445 | +58% |
| 20 (M1), with **Hale Heart** and **Heavy Drinker** | 650 | +58% |
| 27 (M2), with **Knight of Tarcus** | 650 | +66% |
| 30 (M4) | 650 | +68% |

- **4 are free today with no refund:** sets 1 and 2 have 16 each, set 3 has 12. The free mastery isn't a point, so don't count it. More needs the 12 grenade passives refunded, which do nothing without the crossbow.
- **The tougher version** of the last 20 gives +91% and 448 a second at M4. RF's use is healing up when nearly dead, so healing went first.
- **What it can't fix:** a hit that kills from full life, attacks that can't be blocked, and being Heavy Stunned while blocking.
- **Tested by RF (2026-12-21):** the life flask works with the shield up. It isn't part of the regular rotation, so how it feels matters less.
- **Unverified:** whether set 3's flask passives count on a flask drunk there.

### Other ideas measured

Three ideas have been measured. They are reference data, not a shortlist (level 47 save, 2026-12-21; level 90 numbers use the Balanced plan):

| Idea | Boss damage | Toughness | Skill slots | Unverified |
|---|---|---|---|---|
| Mortar Cannon with Explosive Grenade, placed once before the fight (in place until 2026-12-21) | +1 to 4% over 24 seconds today, +1 to 2% at level 90 | none | Uses one: the grenade sits inside Mortar Cannon | Whether it keeps firing, and keeps set 3's passives, after a swap |
| Dual swords with defensive passives; Parry fires from set 3, and Intimidate brings back set 1 | not scored | +31% over set 1 with 18 points, +58% with 30, only while in set 3 | Frees it | Whether the opener survives the swap |
| Dual swords; Blade Conduit fires from set 3 | +1 to 2% | none | Frees it | Swapping back to set 1 costs a press |

**Second round, from a blank page** (level 48 save, 2026-12-21).

| Idea | What it adds | Costs | Unverified |
|---|---|---|---|
| **Sword and shield.** Raise Shield comes with the shield and blocks while held. Only that button uses set 3 | Toughness while in set 3, against set 2: +48% with no passives, about +105% with 20 (Balanced M1), +75% at level 90 with 30. No damage | The totem (1 to 4% boss damage), a shield, refunding 12 grenade passives | Swap speed; how much a boss slam Heavy Stuns through the block |
| **Run-in set.** The same two swords with movement passives; Rending Dash bound to set 3 | +13% movement and +13% toughness over set 2 with 20 points; +16% and +3% at level 90 | The totem, the refund, and a press to get back to set 2 | Whether same-sword swaps are instant |
| **Sword field.** Earthrend from Ready Stance plants swords for 8 seconds; 9 points of Buried Blade passives in sets 1 and 2 | +18% boss, +24% clear while five are up. Replanting costs about 1.5 seconds in 8, so about +5% on bosses by hand | Mortar Cannon's slot, and 9 points Balanced spends better | How many swords one Earthrend plants |
| Seething Metal on top of the sword field | About +5%: one sword every 2 seconds, about 675 damage each | 30 Spirit and a second skill slot | |
| Sniper's Mark in the freed slot | About +7% if a boss is never parried, +1 to 3% if it is, before its 0.5 second cast | A skill slot | |

The shield numbers assume a rare tower shield with 60% armour, 70 life and 25% fire and cold resistance. A crest or tower shield grants Raise Shield; a targe or buckler grants Parry instead.

**The open skill slot: Sandblast** (coach's advice, 2026-12-31, for RF's rule in `goals.md`; not tested in game). Tier 13, no Spirit, 62 Strength and 62 Dexterity at gem level 15, 40 mana.
- Attack hits build its Glory. At 100, cast it (you can walk) and a sand disk circles you, hitting everything within 3 metres every 0.15 seconds. It lasts 10 seconds from set 1 and 13 from set 2, whose passives lengthen it.
- **It doesn't compete with War Banner** (metabot.gg, poe2db). Each skill has its own Glory bar and one hit fills both, at the same rate. If RF ever has to pick on a boss, War Banner wins (RF, 2026-12-31).
- **Glory rules:** each skill gains at most once every 0.5 seconds per monster, and Sandblast gains none while its disk is out. A hit gives the monster's power (normal 1 to 3, magic 2 to 6, rare 5 to 15), and 10 for a boss. So a boss takes at least 5 seconds of steady hitting, and a map takes a few packs.
- **Supports, in order: Heavy Swing, Hourglass, Brutality II, Heft** (every support that fits was scored, 2026-12-31). Hourglass (tier 1 blue) is 30% more damage for a 10 second cooldown, which runs while the disk is out, so it costs nothing. Heavy Swing's slower attacks don't slow the disk. Skip Concentrated Area (radius 3.5 to 2.4 metres) and Sandstorm (PoB doesn't score it).
- **PoB hits, timing by hand, level 75 save, while the disk is up:**

  | Supports | Packs, each enemy near you (core about 16,000 a second) | Boss (core about 58,000) |
  |---|---|---|
  | Heavy Swing, Hourglass | 5,000, +31% | 6,000, +10% |
  | and Brutality II | 6,400, +40% | 8,100, +14% |
  | and Heft | 7,800, +49% | 10,200, +17% |

  On a boss it's up about two thirds of the time, so +7% to +12% over the fight. The data says disks use both swords; if each hits in full, double all of it.
- **Bind it to** sets 1 and 2. Total damage is about the same from either.
- **Quality:** 20% adds 3 seconds. Only once it has earned the slot.
- **Passives: change nothing.** Within 3 points the best is about 2% of the disk's damage a point. The plan's next Readied Stance Damage points add about 3% each to it anyway.
- **What feeds it:** nothing sand-specific. The numbers above use only what's worn and allocated: physical and attack damage, SET 2's area, Rage. RF doesn't want to rework into sand (2026-12-31), so no sand passives.
- **Second: Shock and Awe** (tier 13, no Spirit, 62 Strength and Dexterity, 49 mana). For 10 seconds attacks gain 2 to 33 lightning damage, and each melee hit sends out a bolt that chains 3 times, up to about 10 a second. It keeps Ready Stance, and SET 2's lightning passives already feed it.
  - **While up** (PoB hits, triggers by hand): +24 to 32% to a pack of ten, with more reach than Sandblast; about +14% on a boss. About a tie with Sandblast.
  - **Filling it is the problem:** 50 Glory at 5 a Shock, and its own bolts can't Shock. Blade Conduit Shocks about 12% of the time per hit in SET 2 (Innervate halves it), so a pack of ten gives about 12 Glory. Charged Slash from Ready Stance never Shocks, and Elemental Focus stops it otherwise. Sword Slash 1 to 2%. A lone boss would hardly ever fill it.
  - **Glorious Carnage** (tier 1 red support) adds 1 Glory a kill, so about 40 to 50 kills fill it. Guides that keep it up on bosses are Knights using Lead the Crusade, which RF can't take.
  - **It moves to first if Shocked Ground counts as Shocking.** Then one Blade Conduit in a pack fills it, and a boss takes a few seconds (one source: Glory once every 0.5 seconds per monster). Nothing found says either way: test 31.
- **Skewer: RF said no** (2026-12-31). It was about +3% over a boss fight.
- **Can't use:** every mark (113 Dexterity at gem level 15) and every curse (113 Intelligence). **Gladiator's Prowess** only beats Bloodied Blade a little after a parry. **Rain of Steel** needs Heavy Stuns to fill.

**Before that:** Mortar Cannon's slot was left open. Once Act 5's Spirit is spent as below, nothing worth a slot is left to pay for.

**Raise Shield's supports** (PoB data, 2026-12-21). Blocking too much damage while it's raised can Heavy Stun RF, which is the way the button fails.
1. **Steadfast II** (tier 3): 50% more Stun Threshold and double the Ailment Threshold while holding it. Steadfast I (tier 1) has only the stun part.
2. **Mobility** (tier 3): cuts the 50% walking slow while holding it to about 37%, so RF can walk out behind the shield.
- Cheap uncut supports do; this button isn't worth a level 4. Vanguard (Guard when the bash stuns) and damage supports don't fit a button RF only holds.

**A different buff in set 3 only?** RF asked whether Time of Need should replace a buff just for the shield (2026-12-21). No.
- It heals once every 8.9 seconds, and the shield is up for about 2, so it would usually miss. Nothing found says it heals on the swap.
- Players reported set swaps delaying it for minutes. The 1.0.0 patch notes list a fix for its timer slowing down on swaps. Watch for it if RF runs it in Act 5.
- If set 3 ever gets its own buff, take out a herald there: nothing attacks from set 3. War Banner needs every set for its Glory.
- Of the other 30 Spirit buffs a level 12 gem can make, Magma Barrier fits the shield best (25% increased block chance, an Endurance Charge on a block every 4 seconds), but Raise Shield already blocks while held.

**Levelling the buffs** (gem data): War Banner gains only radius. Herald of Blood gains about 7% hit damage a level. Berserk gains 1% Rage effect a level, under 0.5% damage.

**Buying the shield** (RF asked for a very cheap rare, 2026-12-21; bought for 1 Regal and worn in set 3).
- **Only pure Strength tower shields.** They grant Raise Shield, and RF's Strength covers them (48 to 69 at these levels). Targes and bucklers grant Parry. Crests need Intelligence RF doesn't have.
- **Now:** life first (110 is +11% toughness in set 3), then fire, cold and lightning resistance (23 to 28% is +7 to 9% each), then Strength.
- **Later, once resistances are capped:** life still first, then "Armour also applies to Elemental Damage", block chance, physical damage reduction and maximum resistances. Resistance rolls stop counting.
- **Stun Threshold** scores 0 in the sim but should slow the stun bar while blocking. Count it as a tiebreak.
- **Worn:** Hate Bastion, a Stone Tower Shield with a Lesser Desert Rune (10% fire resistance, not in the score below) (30% block, 63 life, 18% cold resistance, 4% physical damage reduction). Set 3 is 38% tougher than set 2 with it (level 49, 2026-12-21).
- **Not Window to Paradise** (unique; a 66% armour, 61 mana, 14% resistances roll): 9% less toughness in set 3 today, 4% less at the endgame resistance penalty (sim, level 62 save, 2026-12-29). It loses 63 life, 4% block and 4% physical reduction. Its Elemental Exposure, if it is the usual 20%, is about +19% pack damage on normal enemies but only +0.6% on bosses (sim), within 3 metres, for 4 seconds. It would mean opening packs with the shield, and set 3 is an emergency button. Not checked: that Exposure stays after leaving set 3.
- With 70 life and two resistances near 20%, set 3 is 42% tougher than set 2 on the 14:48 save, before any set 3 passives. A plain one is +18%.
- `trade.py` doesn't cover this slot. The search was built by hand with its `link`: shield, rare, Strength 45 to 94, level up to 48, weighted sum at least 16.

- **The totem's older +7% was too high.** PoB's data gives its grenades 50% less damage, and adds the grenade's own cooldown to the totem's: a volley about every 1.9 seconds, not every 1.02. The range above is one grenade landing against all three. PoB hits, timing by hand.
- **Sulphite Grenade is out.** Plan as if it will never be available (RF, 2026-12-21).

## Node names for a Duelist
Some nodes change name by class. In game: 11037 is Combatant, 44836 is Effortless Grace, 14572 and 57039 are Block and Parry Debuff Magnitude, 38779 is Stun Threshold.

## Gems: what to cut next
**Run `python unlock.py` for today's ranking.** This list is the reasoning behind it. It is for the sockets you have now. The final five supports for each skill are in `endgame-plan.md`. Boss gains are from the fight sim; clear gains are PoB hit values.
1. **Heavy Swing** (tier 4, red) on Sword Slash, replacing Rapid Attacks I: **+17 to 20% boss damage** (level 47).
   - **Concentrated Area** (tier 1, blue) in the same socket is the cheap version: +20% against Heavy Swing's +18% (level 49), a tie, but it halves the reach. Not checked in game.
2. **Heft** (tier 5, red) on Sword Slash, replacing Close Combat I, so it runs Brutality II + Heavy Swing + Heft: **+26 to 29%** in total. **It's in** (save of 2026-12-23 14:48). Next level 5: Close Combat II. On its own at level 58: +10% boss at 2 metres, +3.5% touching the boss, +17% at 3 metres, because Close Combat I fades with distance. The fourth socket at level 64 is for Retaliate II (`endgame-plan.md`, Gems).
   - Why it wins: the loop uses one Sword Slash per Bloodied Blade, so a bigger hit beats a faster one. Earlier sims only searched low-tier supports and missed it.
   - Both stay for good. The full five are in `endgame-plan.md`, Gems.
   - RF hasn't said yes or no yet.
3. **More bounces for Charged Slash:** see "More bounces" below. Chain I is one more bounce for 30% less damage after the first hit.
4. Third sockets are worth little damage, because the four main attacks already have three. The older list (level 49, `unlock.py`):
   - **Heavy Swing on Rending Dash** (tier 4, red): +3% pack damage.
   - Not Infernal Empowerment on Intimidate: see "Warcries".
   - Fourth sockets are worth more. In order (level 55 save, sim; the blue Kopis doesn't change it):
     1. **Charged Slash:** Elemental Focus (tier 3, blue), +11% pack damage.
     2. **Blade Conduit:** Innervate, then Deliberation (tier 3, green). It's an occasional opener; reasons in `endgame-plan.md`, Gems.
     3. **Bloodied Blade:** Heft (tier 5, red), +4% boss; Close Combat I, +2%. Mana 42 to 50.
     4. **Rending Dash:** Heft, +3% pack; Close Combat I, +1.5%. Small, so this orb can wait.
     - **Sword Slash** opens its own fourth socket at level 64 (RF, 2026-12-23), so it never needs an orb. RF's other main skills have theirs. What goes in it: `endgame-plan.md`, Gems.
     - **Only one more blue support fits at 28 Intelligence**, and that is Elemental Focus. A second needs about 30.
5. **Open Wound** (tier 1, red) on Bloodied Blade in place of Brutality II: **+12% boss**, +1% clear, same mana (level 66 save, 2026-12-29). The sim ran it as 15% increased physical damage taken all fight, because PoB skips the debuff itself. Bloodied Blade's bleed is certain and lasts 8.4 seconds (PoB), far longer than the loop. The older +5% counted only the seconds after a parry. In Rapid Attacks I's place it is +10% boss, -3% clear. **Tier 5 (Open Wound II) only adds bleed duration, which RF doesn't need.** Next unlock shows it by hand.
   - **With sockets full at level 66 there is little else** (every swap scored, no cut-off): Deliberation for Elemental Penetration on Blade Conduit (Penetration is worth 0 in packs), Rapid Attacks II for I on Bloodied Blade (+1% boss), Mobility on Raise Shield. No tier 5 support beats what's in Charged Slash or Sword Slash.
   - **Plain upgrades, the same support one version higher, same mana and attributes** (all sockets checked, PoB data): Intimidate Cooldown Recovery I to II (30 to 40%, so 6.2 to 5.7 seconds), Bloodied Blade Rapid Attacks I to II (15 to 20%), War Banner Magnified Area I to II (35 to 45%) and Prolonged Duration I to II (30 to 35%) and Parry Steadfast I to II (adds Ailment Threshold while held). Clarity II needs 10 more Spirit. RF caught the first one: Next unlock skipped it because it can't score Intimidate. It now lists these for every skill.
   - **Defy II** (tier 5, red): Lucky hits and no mana needed while 5 enemies are within 3 metres. On Charged Slash it loses 3% to any support it replaces, and is +8% in a fifth socket. In Efficiency II's place on Bloodied Blade it's a fallback if packs still run RF dry, but bosses would cost more mana.
   - **Impaling Blade III** (tier 5, green): a 4.5 metre hit every 5 seconds, about 2 to 4% boss by hand, less than any support it replaces. Ancestral Call II only adds strike targets, no damage.
   - **A fifth socket on Charged Slash** is worth about +8% packs (Heavy Projectiles II, tier 3, no mana; or Close Combat II or Defy II).
6. **What level 4 uncut supports are for** (RF asked, 2026-12-23; level 57 save of 2026-12-22 13:40, sim unless marked). They also cut every lower tier.
   - **Bloodied Blade's fourth socket: Efficiency II is in** (RF, 2026-12-23), in place of Retaliate II. See "Mana" below.
   - **Retaliate II** (red): for Sword Slash's fourth socket at level 64. "40% more attack damage while you have Stun buildup" (tooltip, RF): all or nothing, any amount counts. RF gets it from the parry; it starts to drain 2 seconds later (PoB data).
     - Bloodied Blade lands about 0.8 seconds after the parry, or 1.7 with Intimidate first, so it always gets the bonus: +2% boss, no support removed, mana 50 to 58. The other choices there are the same size (Chaos Attunement +2.3%, Close Combat I +2%), but this one is also the gem level 64 needs.
     - **Not in Close Combat I's socket on Sword Slash.** The coach first said +16%. Counting time, only one or two Sword Slashes fit in each parry's window: +3 to 6% boss, or 9% worse if the first one misses it. With Intimidate first, that one lands at about 2.3 seconds, when the bar is already draining. **Test 22** settles it. Next unlock can't see any of this.
   - **Vitality II: done,** see "Spirit" below.
     - Warmth itself costs no Spirit (RF), but a Spirit support in it still costs its own. Only Spirit supports fit Warmth (PoB data).
   - **Elemental Focus** (tier 3) on Charged Slash, if its fourth socket is open and empty: +11% pack. It also stops Charged Slash chilling with Venopuncture; Bloodied Blade still does.
   - Small, same socket, no downside: on Bloodied Blade, **Rapid Attacks II** for Rapid Attacks I (+1.6% boss) and **Rage II** for Rage I, now a must with the helmet swap, see Gear (5 Rage a hit instead of 3: under 1%, because Rage is already near full, or 2 to 9% in packs if it drains between them, test 27).
   - **Innervate** (tier 1, green) on Blade Conduit in place of Close Combat I. It suits how RF plays: one cast at the start of a big pack, then 5 seconds of +22% Charged Slash. By hand it beats Close Combat I or Deliberation if it comes up in more than about one cast in five. PoB gives each enemy about a 9% chance to be Shocked by the hit, so about 60% with 10 enemies, more if the Shocked Ground counts too. PoB itself wants a kill, so it scores 0 there. Test 25.
     - While it's up: +16% pack and +5% boss. While it's down: -3% and -1%. Mana 110 to 92. It has to be up about a fifth of the time to break even in packs.
     - It also halves the nova's own Shock chance, to about 7 to 9% an enemy (PoB). That's a proc in about a third of 5-enemy packs and half to 60% of 10-enemy packs. If Shocked Ground counts, it's up nearly always.
   - **Momentum** (tier 2, green) in Rending Dash's open socket.
     - **What the dash is for** (RF, 2026-12-23): moving, Frenzy Charges from kills, and culling, on packs and on bosses. Not damage. RF has room for red and green supports, not blue, so not Magnified Area II.
     - **Why Momentum:** 40% more damage once the skill has moved about 2 metres. A dash hits a level 57 normal enemy for about 54% of its life (PoB, average hit). It culls at 35%, so from full life they survive on 46%. With Momentum it's about 76%, so they die, and each death is a Frenzy Charge. Mana 95 to 114 of 334. PoB doesn't apply Momentum's bonus. RF says on a call that most white enemies without energy shield now die in one dash.
     - **If mana is short:** Soul Drain (tier 3, green) gives 12% of mana over 4 seconds per cull, about 40, at no extra cost. **For survival:** Life Drain (tier 1, green) does the same with life, about 120.
     - **Cooldown Recovery II** (tier 4, green) for Cooldown Recovery I: a dash every 3.2 seconds instead of 3.4. A fair use for a spare level 4.
     - **Skip:** Culling Strike I (the dash already culls everything), Second Wind II (two dashes in a row, but 5.6 seconds each to recharge), Execute II (low life is 35%, where normal enemies are culled anyway), Charge Profusion I (packs already fill all three charges).
     - Cull range: normal 35%, magic 20%, rare 10%, unique 5% (PoB). Set 1's Cull the Hordes makes the last two 14% and 7%.
   - **Intimidate, Herald of Blood, War Banner, Parry and Blood of the Arena:** see "Open sockets on the utility skills" below. Damage supports on Intimidate or Herald of Blood add under 1%.
     - **Leech there doesn't reach the attacks it empowers** (RF asked, 2026-12-23; PoB data). Life Leech covers physical damage "from Supported Skills", so on Intimidate it could only count the shockwaves, about 100 life each at most by hand, and PoB says it doesn't fit a warcry at all. Wrath Eye's 7.54% already covers every attack, empowered or not.
     - Where it works (level 59 save with the new Falchion, sim): Life Leech I on Sword Slash in Close Combat I's place, leech while swinging 142 to 322 life a second, -9% boss. Heft is the better use of that socket. Vampirism (tier 1, green) only fits Strikes: one hit every 6 seconds gets 30% more physical and 30% leech. Not scored.
   - Not worth one: Heavy Swing on Charged Slash or Bloodied Blade (about +1%), Clarity II or Cannibalism II (no Spirit for them).

**Open sockets on the utility skills** (RF asked for more than a damage ranking, 2026-12-31). Every support that fits the five skills was read, not just simmed. Level 75 save, area level 68. **All four are in** (save of 2027-01-01).

| Skill | Add | Why |
|---|---|---|
| **Parry** | **Shattering Parry** (tier 1, green) | One parry breaks about 2,880 armour. A monster at area level 68 has 2,413 and at 71 has 2,874 (PoB), so one parry breaks it fully; two do up to level 83. Fully broken: no armour and 25% more physical damage from hits, for 15 seconds (metabot.gg, checked for 1.0.1). **+18% boss while it lasts** (sim). Test 32 |
| **Herald of Blood** | **Bounty** (tier 2, green) | Each kill by its explosion gives 5 charges to both flasks and every charm, and 10 more after 4 seconds. A flask drink takes 10 and a charm 20 before their own modifiers. An explosion takes only 5 to 20% of a normal monster's life, so expect a kill or two in a big pack |
| **War Banner** | **Glorious Carnage** (tier 1, red), a placeholder | 1 Glory a kill, which does next to nothing for RF: see "War Banner is for bosses" below |
| **Intimidate** | **Reprieve** (tier 3, blue) | Slows everything within 3.5 metres by 40% for 1 second as the shout starts, every 10 seconds at most. It covers the 0.8 second shout. Bosses may be slowed less |
| **Blood of the Arena** | Leave it empty | Nearly all that fits costs 10 Spirit or more. Physical Mastery (tier 5, blue) is one gem level, too small to matter |

- **Swap on Parry: Prolonged Duration II (tier 3, red) for Brutality I.** Both are red and Parry costs no mana. Parry's own hit is nothing, but its 2 second window is everything: with Intimidate first, Bloodied Blade lands at about 1.7 seconds. Missing it costs about a quarter of the damage over the first 10 seconds (sim: 61,400 a second against 44,600, with no Frenzy Charge). This should make it 2.7. **Version I is nearly as good:** 30% longer against 35%, so 2.6 seconds (PoB data). RF runs version I (save of 2027-01-01). **Not confirmed:** PoB doesn't apply it. If the Parried time on the tooltip doesn't change, put Brutality I back.
- **War Banner is for bosses** (RF, 2027-01-01). RF almost never plants it while clearing, only in the very hardest packs, and not always then if it's too dangerous. So the bar is already full from clearing, and Glorious Carnage fills a full bar.
  - **On a boss it nearly keeps itself up.** Glory builds while it's planted (poe2db). Bloodied Blade and Sword Slash give 10 each, so it fills in 7 to 8 seconds of hitting, and it stands for 13.5. RF has to be hitting about half the time. Plant it at the start, and again when it runs out.
  - **Daresso's Passion** is the boss pick: half the Glory, red, level 65, same attributes. It's a lineage support, so bought, not cut: about 3.5 exalted (poe.ninja, 2027-01-01, falling), on the Currency Exchange. It adds nothing in a fight where RF hits freely. By hand, about +9% boss damage if RF only hits 40% of the time. Buy it only if the banner runs out before the next is ready (test 35).
  - **Nothing else fits better.** Refraction II (+4% toughness while it stands) and Subjugation need 10 Spirit. Delayed Gratification asks for 250 Glory for two banners. Taking the red support out and ranking every other socket again found no better use for it (sim, level 76 save).
- **Next best:**
  - **Corrupting Cry II** on Intimidate (tier 5, red), in Tireless's place: about +1% boss, see "Warcries". Since 1.0 Corrupted Blood is extra life lost when hit, not damage over time (theclick.gg). A shout inflicts 636 for each point of power, halved on bosses.
  - **Efficiency II** on Intimidate (tier 4, red): a shout costs 112 mana, and this saves 45. By hand, the boss loop without Blade Conduit outlasts the mana pool for about 40 seconds as it is, so it's for long fights.
  - **Mana Leech** on Herald of Blood (tier 2, blue): about 4 mana for each enemy an explosion hits. Bounty does more.
- **Looked good, isn't:**
  - **Enraged Warcry** skips Intimidate's cooldown for 15 or 20 Rage, but the debuff lasts 8 seconds and the shout is back in 5.7, so it never drops.
  - **Exposing Cry:** RF's boss damage is mostly physical. **Exploit Weakness** (40% more against broken armour) uses up the break, so it fights Shattering Parry.
  - **Refraction, Subjugation, Precision** on War Banner need 10 Spirit. **Living Lightning** seems to use the summoned bolt's own small damage, not RF's (PoB data, not tried).
  - **Leech** on Herald of Blood: monsters resist about 80% of it.

**Supports the sim scores at zero** (RF asked for these, 2027-01-01). Every support that fits RF's skills was read, and the ones whose effect PoB skips were judged by hand. Level 76 save, prices from poe.ninja that day (1 chaos = 18 exalted).

| Support | Where | What it does | Catch |
|---|---|---|---|
| **Defensive Stance** (tier 2, red) | Bloodied Blade, for Rapid Attacks II | Each time RF enters Ready Stance: Guard of 5% of life plus 75, about 159, for 4 seconds. Guard is a layer hits must remove before life. The stance comes back about every 1.5 seconds, so up to about 100 damage a second absorbed, on top of about 260 healed | -5% boss, -6% clear (sim, near a tie). A new Guard replaces the old one, it doesn't add (poe2db). Test 36 |
| **Salvo** (tier 3, green) | Charged Slash, for Lightning Attunement | See "More bounces" below | Test 37 |
| **Uruk's Smelting** (bought, red, level 65) | Parry, for Retaliate II, which does nearly nothing there | Each time the parry fully breaks a target's armour, it takes 5% more increased physical damage for good, up to 20%. Each step is +3.3% boss (sim). One break every 15 seconds: about +5% over a 30 second fight, +8% over a minute, +13% at the cap. It also breaks 70% more armour, so one parry still strips higher-level bosses | About 11 exalted |
| **Amanamu's Tithe** (bought, red, level 65) | Rending Dash, which culls all the time | A random Abyssal monster buff for 20 seconds per cull, so nearly always on in maps | About 1.3 Divine and falling fast. No source read lists the buffs |
| **Einhar's Beastrite** (bought, red) | Sandblast, if it stays | A rare it kills gives RF two of its modifiers for 5 minutes | Sandblast then only hurts targets on low life. For fun, about 7 exalted |

- **Making room:** Glorious Carnage and Tireless do next to nothing. Without them, one attribute passive can go from Strength to Dexterity, which leaves room for Defensive Stance and for Charged Slash at gem level 17. Check first that nothing worn needs more than 105 Strength.
- **Looked good, isn't:**
  - **Haemocrystals** on Charged Slash: 4 fragments, each 8% of Bloodied Blade's remaining bleed, 1.5 seconds late. Roughly +6 to 12% near the bled enemy for 18% of the hit.
  - **Behead II** (two modifiers from each rare for 20 seconds) also costs Charged Slash 18%. Worth a look only for a fifth socket.
  - **Vampirism:** Determination already gives the same boost in set 2, and the gloves leech in set 1.
  - **Surprise Attack** (Blind): RF evades 9% of hits, so less accurate enemies barely matter.
  - **Rip:** 10% more regeneration for each bleeding enemy killed, but only Bloodied Blade bleeds, one or two at a time.
  - **Stoicism II:** up to +20% on Sword Slash, lost on every roll or dash. Ties with what's there, so only for a fifth socket.
  - **Electromagnetism** pulls packs together, but needs three Shocked enemies and a blue socket.

**Skill gem levels** (level 76 save, sim). Uncut skill gems of level 17 and 18 cost about 0.2 exalted each (poe.ninja, 2027-01-01), because few want them.
- **Charged Slash is the one worth raising:** level 17 (character level 72, 70 Dexterity) is +5% clear, and level 18 (character level 78, 75 Dexterity) is +10%. The mana cost in the sim barely moves.
- **Bloodied Blade, Blade Conduit and Rending Dash at 17 add about 1% together** and cost more mana. Leave them until Dexterity is spare.
- Berserk at 17 needs 126 Strength, for about 1%.

**More bounces on Charged Slash** (RF's goal: one slash clears a screen or more; asked again 2026-12-29; level 62 save). It fires 5 bolts that each bounce 3 times, 4 with Volt fully charged, so up to 25 hits. A bounce reaches the nearest enemy within about 6 metres that hasn't been hit (poe2wiki). In order:
1. **Quality: done, at the 20% cap.** +0.1 bounces per 1% (PoB data), so +1 at 10% and +2 at 20%, with no damage lost.
2. **Levinstone** (unique Topaz Ring, level 16): Lightning Skills Chain +1. Never in Venopuncture's place. In Ring 2 it cost -3% boss and clear and -13% toughness against Wrath Eye (sim); it costs more against Hate Coil, so score it again first. Vengeance Touch covers the leech. Not checked: that the game counts Charged Slash's bolts as a Lightning Skill; the data tags them so.
3. **Keep Volt:** 10 metres of moving fills it, for +1 bounce and 40% extra lightning damage. PoB scores it 0.
4. **Bombardment** as the set 2 mastery: about half a bounce more per bolt, for Determination's Intimidate. A small step, so last of the free ones.
5. **Chain III** (tier 5, green, +2) only once bolts kill easily: 40% less damage after the first hit, and the support it replaces is worth another 20%, so a bounced bolt does about half of today's.
- **Salvo** (tier 3, green), to test: one extra bolt for every second since the last Charged Slash, up to 6, no damage lost (poe2db). Running to the next pack fills it, so the first slash fires 11 bolts instead of 5, and later ones about 6. The bolts fly in random directions, and one that hits nothing never bounces. In Lightning Attunement's place it costs 17% of the hit (sim). Keep Volt beside it: both fill between packs. Test 37.
- **Dominus' Grasp** (bought, green) doubles the bounces: about 6 to 12 with Volt full, in Lightning Attunement's place, for the same 17%. It pays only in packs of more than about 7. About 27 exalted (1.5 chaos, poe.ninja, 2027-01-01). Try Salvo first: it costs far less and shows whether more bolts clear the screen.
- Not Multishot II: +2 bolts, but 40% less damage and a slower spin.
- **First find out which problem it is:** untouched enemies at the edge need bounces; hurt ones need damage. Test 10.

**Gem quality** (PoB data; a Gemcutter's Prism adds 5%, RF saw it 2026-12-30). Charged Slash is at 20%. Order for the next prisms, all by hand because the sim ignores quality on the buffs:
1. **Berserk to 20%:** Rage effect +0.5% per 1%, so full Rage goes from about 46% to 49% more attack damage: +2% on every attack, +1% at 10%. The life drain doesn't grow.
2. **Herald of Blood:** explosions deal 19% of the dead enemy's Blood Loss at 20%, 17% at 10%, against 15%. Packs only, and small.
3. **Rending Dash:** +0.2 metres of radius at 10%, +0.4 at 20%, on 1.2.
- **Not worth it:** Bloodied Blade (20% more bleeding, but Sword Slash's bleed replaces it on bosses: +0.1% in the sim), Blade Conduit (20% faster cooldown on an occasional opener), War Banner (frees 3 Spirit, and nothing costs that little), Warmth (0.3 life a second before Igniferis). Intimidate gains nothing.
- **Prisms don't work** on Sword Slash, Parry, Raise Shield or Blood of the Arena, because the weapon, shield and ascendancy grant them (guides, not tried).

**Mana** (RF, 2026-12-23: runs short in packs, spamming Bloodied Blade into Charged Slash, since Igniferis and Venopuncture went on. Bosses are fine, because Sword Slash is free). PoB costs on the save of 2026-12-22 with both items, Retaliate II in Bloodied Blade, level 58:
- **The loop:** 57 + 31 mana every 1.55 seconds, about 57 a second against 28 regenerated. 338 mana lasts about 12 seconds. The ring swap took about 6 a second of regeneration, and Viper Idol took 30 mana. Retaliate II added 7 a loop, and Momentum 19 a dash.
- **RF rejects weapon runes and weapon stats for mana** (2026-12-23, firm). Swords are for damage. Don't suggest Inspiration or Mind Runes in them.
- **RF would rather not lean on flasks for mana** (2026-12-23). Damnation Shackle's flask charges, up to 19 a second, are a bonus on top, and don't decide a gem or a belt.
- **1. Done: Efficiency II in Bloodied Blade** instead of Retaliate II: 57 to 30 mana. It costs Retaliate II's 2% boss damage and nothing in packs. The shortfall drops from about 28 a second to 11.
- **2. Only if packs still run RF dry: Mana Leech (tier 2, blue) in Bloodied Blade in place of Rage I:** about 29 mana a swing, by PoB. Only one mana leech runs at a time (poe2db), so hitting more enemies doesn't add more. With Efficiency II the loop then costs about 21 a second against 28 regenerated, so packs should stop draining RF. Not tried in game (test 24).
  - It needs 30 Intelligence and RF has 27, so Magnified Area I comes off War Banner first. That banner is rarely up in packs.
  - Rage I shows 0 in the sim because the engine can't see it. By hand it's worth 1 to 3% on a boss and 2 to 5% in packs, which is what this swap costs.
  - Alone, in Retaliate II's place, it does slightly more than Efficiency II: 34 a second against 39. It only pays when the swing hits.
- **Not gear.** Mana never leads a gear choice (`goals.md`). If a belt bought for life and resistances also has mana, good: 100 maximum mana lifts the pool to 438 and regeneration from 28 to 37 a second.
- Gloves can roll 21 to 27 mana per kill, or 7% of physical attack damage leeched as mana. A bonus too: plain defensive gloves lose Dire Mitts' flat damage, -8% boss, -12% clear, +16% toughness.
- **3. If still short: Soul Drain on Rending Dash** for Cooldown Recovery I. The dash drops from 114 to 88 mana, and each cull gives back about 40 over 4 seconds. The dash recharges in 4.4 seconds instead of 3.4.
- **The mana flask** gives 285 a use, about 10 uses when full.
- No mana regeneration passives within 4 points of the tree.
- Not Clarity II: no Spirit for it.

**Spirit** (save of 2026-12-30 14:14). RF has 154: 100 from the campaign and 54 from Onslaught Carapace. 150 is spent:

| Spirit | On | Why |
|---|---|---|
| 30 | War Banner | Keep both supports. 25% more attack damage and 25% attack speed for 10 seconds |
| 30 | **Herald of Blood** | 20% increased Bleeding magnitude in every fight: about +2% boss. Plus explosions in packs, see below |
| 30 | **Berserk** (tier 14, red), which replaced Herald of Thunder | Level 14: Rage works 53% harder, so full Rage gives 45% more attack damage instead of 30%. That's about +11% on every attack, bosses and packs |
| 40 | **Vitality II** (tier 4, red), socketed in Berserk | 2% of life a second, doubled by Igniferis: +59 a second at 1,477 life |
| 20 | **Vitality I** in Blood of the Arena, in place of Clarity I (2026-12-30) | +31 life a second with Igniferis, for 6.7 mana a second. It stacks with Vitality II, a different rank. **Put Clarity I back if packs run RF dry** |

- **Herald of Blood is worth more than the sim says** (RF doubted the old 1%, 2026-12-30, and was right). PoB skips two of its lines (gem level 14, PoB data; level 71 save, area level 67):
  - **20% increased Bleeding magnitude, always on.** Added by hand, Bloodied Blade's bleed goes from 2,316 to 2,702 a second. That was +4.4% boss before the sim's bleed was corrected (2026-12-30), so about half that now.
  - **Each explosion also deals 15% of the dead enemy's Blood Loss.** With its own 411 damage, one explosion takes roughly 5% (hardly bled) to 20% (bled to death) of a normal monster's life from everything within 1.8 metres, and several can overlap. The old 1% counted one plain explosion.
  - **It doesn't spread bleeding:** the explosion "cannot cause bleeding". In packs only Bloodied Blade bleeds; Charged Slash, Blade Conduit and Rending Dash have 0% chance (PoB). So hit the pack with Bloodied Blade first. Test 21 still matters.
- **Berserk's price:** it takes 0.1% of life a second for each Rage while Rage isn't dropping (PoB data and poe2db). At 30 Rage that's 3%, 44 a second at 1,477 life. Healing in a fight is 162 a second before the drain and about 118 after it (level 62 save, by hand). Without either gem it would be about 103. So don't run Berserk without it. Test 28.
- **It needs 103 Strength at gem level 14**, and RF has it. Nothing needs 65 Dexterity any more (52 is the most, level 62 save).
- **Why Herald of Thunder goes:** one hit is about 2% of a pack (level 61 save, sim), it needs Shocked kills, and the main Shock source, Blade Conduit, is only an occasional opener. It does nothing on a boss without adds. Herald of Blood doesn't need Shock.
- **More maximum Rage is worth more with Berserk on.** Battle Trance's +14 goes from about +11% to +15% at full Rage, by hand. Weigh it at the next plan revision.
- **If Berserk's drain feels bad:** Vitality II sits inside it, so move that to one of Warmth's three open sockets first. Then take Berserk out and put Herald of Thunder back.
- **Don't build Charged Slash around Herald of Thunder** (RF asked, 2026-12-29; it was big on RF's Huntress with Lightning Spear). Lightning Spear Shocks as it clears. From Ready Stance, Charged Slash can't, with or without Elemental Focus, and dropping that support costs about 10% of pack damage. The herald tops out near 5% of a pack.
- **Next best if Vitality I goes:** Clarity II (+4 mana a second over Clarity I), and Refraction II in War Banner (+4% toughness, only while the banner stands). Cannibalism I needs 15.
- **Turned down:**
  - **Time of Need** (level 13: 262 life every 8.8 seconds, 30 a second, clears curses and elemental ailments): less healing per Spirit than Vitality II, and it needs about 29 Intelligence.
  - **Attrition:** 1% more a second on rares and bosses, too slow for how fast RF kills.
  - **Vitality I and Cannibalism I** (35 Spirit): half of Vitality II's healing, plus about 27 life a kill.
  - **Levelling the heralds and War Banner:** small, or radius only.
  - **Deadly Herald** (20 Spirit): about +1% pack.
- **"This support can't be socketed into this skill" can just mean not enough Spirit** (RF worked it out, 2026-12-21). A skill can hold several Spirit supports. Check the cost first.
- **Each Spirit support works once per rank** across the whole character (GGG developer post, 2025-08-31).
- If Onslaught Carapace goes, so does 54 of this.

**Untested idea for clear:** Eviscerate (tier 11).

## Gems: rules
- The same support can go on several skills. Two versions of one support (Elemental Armament I and II) can't share a skill.
- "Tier" is the uncut gem level needed to cut it, from PoB-PoE2 v0.26.0 (`src/Data/Gems.lua`). An uncut gem of level N cuts anything of tier N or lower. The Roman numeral isn't the tier: Rapid Attacks II is tier 4.
- **Each support costs about 5 of its colour's attribute.** `now.py` shows what you have against what you need.
- Skill gem level caps: 9 at character level 31, 10 at 36, 11 at 41.
- Sword Slash comes from the sword, not a gem. It got its third socket by itself and gets its fourth at level 64 (RF confirmed), so it never needs a Jeweller's Orb.
- Brutality halves elemental damage, so it never goes on Blade Conduit or Charged Slash.
- Blade Conduit's Shocked Ground feeds the whole sequence. Never put Elemental Focus on it: it stops the skill inflicting Shock.
- Score Heralds and clear skills against a normal enemy, not a boss.

## Gems: out, and why
| Gem | Why |
|---|---|
| Perforate | Weakest thing to weave into the loop; 20% less damage while dual wielding |
| Engage | 24% worse than Bloodied Blade as the skill that spends Parried |
| Arcane Parry | Its Spirit is better spent on Herald of Blood. Bring it back only if mana runs dry on bosses |
| Attrition | 1% more hit damage per 2 seconds; bosses die too fast |
| Blood Rage | Spends all Rage, which is worth more as damage (about 14% worse over 10 seconds) |
| Combat Frenzy | Needs Freeze, Electrocute or Pin, and only pays in fights over 20 seconds |
| Cyclone | 11% worse in the boss loop, and replaces the core skills |
| Herald of Ash | Overkill has to pass 20% of the enemy's life, and Charged Slash (about 1,100 to 2,400) doesn't one-shot a level 53 enemy (about 3,100). Its blast reaches 1.2 m. Look again if packs start dying in one hit |
| Seething Metal | Fires swords from Ready Stance, but needs Buried Blades and none of RF's skills make them. Fits the theme if one ever does |
| Defiance Banner, Wind Dancer | 30% more of a very small armour and evasion. Wind Dancer also needs about 74 Dexterity |
| Gladiator's Prowess | Swapped in for Bloodied Blade it is about a tie (+1.6%) |

## Gear
RF compares drops better than the tool. Use this for what the build needs from each slot.
- **Comparing swords quickly** (level 72 save of 2026-12-30, off-hand, sim). Score = physical DPS + 30 for each +1 to melee skills + three quarters of the elemental DPS. **The trade site's DPS already assumes 20% quality** (checked against five listings), so only multiply by 1.2 when working from the in-game tooltip of a sword with no quality. An empty socket adds about 7% more with a Greater Iron Rune. Every 10 points is about +2% boss, +1.3% clear. Damnation Razor scores about 300. % physical is already inside the DPS. +3% to critical hit chance is worth about 30 more. Attack speed is worth only about a third of the DPS it adds, so prefer a slow, hard-hitting sword: a fast base such as a Sabre scores too high.
- **Small spends that help now** (RF asked for 1 to 3 exalted, level 72 save of 2026-12-30 with Storm Hunger finished, sim). No slot has a big one.
  - **Amulet anoint: Tempered Chalice**, +8% fire resistance: +5.5% toughness, because fire is the lowest resistance (67 to 75). In this order: Diluted Liquid Ire, Diluted Liquid Greed, Diluted Liquid Guilt, about 3 exalted in all. Igniferis has no anoint, and a new one replaces the old. The better long-term ones: **Honed Blade** (Guilt, Disgust, Ire, about 15 exalted) +8% boss, nothing in packs; Inspiring Leader (Paranoia, Greed, Greed, about 11) +9% toughness, only while the banner stands, and the plan already buys it with points. All 162 recipes up to 45 exalted were scored; PoB 0.26.0 has no 1.0 recipes, so they come from the planner's newer tree file. Prices from poe.ninja that day.
  - **How to anoint** (guides for 1.0): done at the Decanter of Madness in The Withered Willow, a special place on the Atlas. It opens through Elder Madox's quest, Strange Reflection: run a map with a Mirror of Delirium, kill five map bosses while in the fog, then meet Madox at the Willow. The game log has Madox telling RF to meet them there on 2026-12-29, and no visit since. The order of the three emotions matters: the same three in another order give Grounded Chalice, Back in Action or Consistent Intake. Unconfirmed: that a unique amulet such as Igniferis is accepted, so test it in the Decanter before buying.
  - 20% quality on Onslaught Carapace is about +3%. A ring with 80 life, 55% resistance and added damage for Wrath Eye is only about +1.5% all round.
- **Swords worn: Storm Hunger and Empyrean Fang** (save of 2026-12-30 14:51, level 72). Storm Hunger is finished, with 20% quality and a Greater Iron Rune: +9% boss, +6% clear over Damnation Razor (sim). It's in the main hand and Fang in the off-hand; the sim scores both ways round the same.
- **The unicorn sword** (RF asked for a standing search, 2026-12-30). Instant buyout, one-hand sword, up to 110 Strength and 80 Dexterity, level 75, and either +2 melee skills with 340 physical DPS or +3 with 300. Falchions, 20% quality, Greater Iron Rune, against a finished Storm Hunger in the off-hand (level 72, sim, boss / clear): 150% physical, 20 to 35 added and +2 is +17% / +12%; the same with +3 is +23% / +18%; 200% with both and +2 is +30% / +22%. **It needs the added physical damage:** 200% and +3 without it is only +6% / +5%. It scores within 3% in either hand. Over 66 Dexterity means moving attribute passives.
- **Main hand:** high physical damage, and +levels to melee skills. The Kopis (Oblivion Thirst) is there now. Blood Beak's 59% increased physical and +1 work the same from the off-hand.
- **Off hand:** makes the strongest bleed, so it wants physical damage too.
  - **Buying one** (RF, 2026-12-23; sim, level 59 save, boss / clear against Oblivion Thirst, each with a Lesser Iron Rune). It needs both high physical damage and + levels to melee skills, on a Falchion if possible:

    | Sword | Boss / clear |
    |---|---|
    | 130% physical, 13 to 22 flat, +3 levels | +39% / +43% |
    | 130% physical, 13 to 22 flat, +2 levels | +33% / +36% |
    | 97% physical, 13 to 22 flat, +2 levels | +26% / +28% (Kopis +23% / +23%) |
    | 110% physical, +2 levels | +18% / +18% |
    | 110% physical, 13 to 22 flat, no levels | +17% / +19% |
    | +3 levels alone | +8% / +4% |
  - Search sent, up to 5 exalted: 170 physical damage per second and +2 levels. +3 is the most RF can wear before level 65.
  - **Two Falchions RF found, 2026-12-23. RF bought A, Damnation Razor,** and wears it in the off-hand since the save of 14:48. Sim, boss / clear against Oblivion Thirst, in the off-hand (either hand scores the same):

    | Sword | Level 59 today | Finished build, level 90 |
    |---|---|---|
    | **A**: 119% physical, 2 to 46 lightning, +2 levels, 4 life per hit, 50% chance of an extra Frenzy Charge; comes with 20% quality and a Greater Iron Rune | +31% / +38% | +17% / +22% |
    | B: 89% physical, 13 to 20 cold, +3 levels, 6.4% mana leech; no quality or rune | +21% / +22% | +16% / +14% |
    | B with 20% quality and a Lesser Iron Rune | +29% / +32% | +19% / +21% |
  - The sim gives A's life per hit and Frenzy Charges, and B's mana leech, no value.
  - **Rule of thumb:** one level to melee skills is worth about 25 to 30 points of increased physical damage on a sword like these.
- **Set 3 crossbow:** a Bombard base, for the extra grenade. The grenade scales with the crossbow's average hit, all damage types together, so that matters after the base; attack speed, crit, leech and life on hit don't.
  - Cooldown Recovery is weak here: Mortar Cannon already gives its grenade +200%, so 19% on the crossbow only speeds throws up by about 6%.
  - Rage Core (Bombard, average hit 82) beats Maelström Core (Construct, 97.5) by about 19 to 26% totem damage, if all the grenades land. That is only 1 to 2% of boss damage. Hand estimate, 2026-12-21.
- **Body: Onslaught Carapace, Runeforged Glorious Plate** (save of 2026-12-30 14:14; bought that day as Fate Veil, and the Verisium Anvil renamed it, as it had turned Blood Hide into Chimeric Veil). 470 armour, 203 Runic Ward (a second pool that takes damage once life runs out), 54 Spirit, 23% cold, 19% lightning, 30% of armour applies to elemental damage, Greater Desert and Greater Glacial Runes. **+30% toughness over Chimeric Veil** (level 72, sim). RF's Exalted Orb landed 34 armour and 22% increased armour (+1% toughness), so all six modifiers are full. Only quality is left. The game asked for 105 Strength before the anvil; PoB's data says 113, so `now.py` prints SHORT at 110. RF is wearing it, so ignore that unless the game shows it in red.
- **Body: Spirit is a must** (RF, 2026-12-30). At least 40 keeps every buff. 30 to 39 works if Clarity I comes out. Never give up Herald of Blood for it. Titanrot Cataphract is a spare for physical bosses: their physical hits drop by about a third, but fire and cold hits hurt more and the 42 Spirit goes.
- **Gloves: Vengeance Touch, Ornate Gauntlets** (RF bought them for 1 exalted, worn since 2026-12-29). Physical, fire and lightning damage, 24% fire, 29% cold, 9.41% leech, a Greater Storm Rune. Against Dire Mitts with a plain Storm Rune (level 62, sim, leech not counted): +5% boss, +6% clear, +13% toughness today, +16% at endgame.
  - **The next pair must not lose damage** (RF). For a search, use a weighted sum: physical 0.525, attack speed 0.45, lightning 0.40, cold 0.25, fire 0.24 per point of average damage, melee level 4.7. This pair is about 12.4. Physical with lightning is the best mix; physical alone costs clear.
  - `trade.py` doesn't hold damage by itself: its own glove link lets it drop.
  - **The leech here means Wrath Eye is no longer the only source,** so that ring can be replaced on its other stats. The two add up (PoB).
  - **What leech is worth against regeneration** (level 74 save, level 68 enemies, PoB, 2026-12-31). Monsters resist leech more as they level: 82% at 68, 91% at 79. Leech pays over one second, and only one runs at a time. Regeneration heals double through Igniferis, about 198 a second worn, whether RF is hitting or not. Wrath Eye's 7.54% adds, while hitting:
    - Sword Slash on a boss: about 190 to 260 a second, so perhaps 100 to 200 over the loop (hand estimate). A ring would need 50 to 100 regeneration to match.
    - Bloodied Blade: 33 to 49 a second, like 17 to 24 regeneration. Charged Slash: under 10. Blade Conduit: none.
    - **A ring's best regeneration roll is 18** (36 a second). So leech wins on bosses, they're about level in packs, and regeneration wins whenever RF is dodging. Without the ring, the gloves still give 240 to 320 a second on Sword Slash. Don't pay extra for leech on the next ring: it fades by half by level 79 maps unless damage doubles.
- **Helmet: Hypnotic Star, a Goliath Greathelm** (RF bought it; worn since the save of 2026-12-23 14:25). 191 life, 141 mana, 19.8 regeneration, 35% lightning, 24% crit, 15% armour. Level 59 save, sim, against Wings of Caelyn: +28% toughness, +3% boss, +2% clear, not counting Rage. Life 1361, resistances today fire 65, cold 63, lightning 52.
  - **It has one open socket and no quality.** A Greater Storm Rune is the best fit: lightning is the lowest elemental resistance. See Runes.
  - **Rage II in Bloodied Blade now matters.** Wings of Caelyn made about 40% of RF's Rage. With Rage I alone (hand timeline): -1% on bosses and in back-to-back packs, up to about -18% in packs 4 to 6 seconds apart. With Rage II (level 4 uncut; Rage III much later, `endgame-plan.md`): nothing lost on bosses, 0 to 4% in most packs, up to 9% at 6 seconds. No Rage passives. Rage I was still in at 14:25.
  - **Dexterity is fine:** 52 is needed (level 62 save), and RF has more in every set.
- **What Intelligence costs now** (save of 2026-12-30 14:14): 15 needed, 5 for each blue support: two Magnified Area II and Elemental Focus. RF has 27, so two of the four attribute passives that pay for it (2847, 8493, 48635, 54099) could go back to Strength or Dexterity, 5 each. Each one on Strength is 10 life, about +0.9% toughness. Clarity I needs one of them back, and so does Elemental Penetration in the level 90 plan. 20 Intelligence on a ring, amulet or helmet frees all four.
- **Three uniques RF found** (2026-12-23; scored on the level 57 save of 2026-12-22 13:40; none on in that save; RF has decided on Igniferis, not yet on the other two):
  - **Igniferis is core** (RF, 2026-12-23): plan around it until something build-altering replaces it. Don't suggest an amulet swap for a plain stat gain. What follows from that, by hand, not checked in game:
    - Healing a second is twice the regeneration: (30 flat + % of life) x increased rate x 2. About 60 now, 140 at 2,000 life with Vitality II. SET 3: about 108, or 169 on low life.
    - **Regeneration on gear is a real want, not a tiebreaker** (RF, 2026-12-23). Each point heals 2 a second and is worth about 6 maximum life in a search, by a hand rule (`tools.md`). A level 47 item can carry 18 and a level 58 one 23, so one good suffix is 36 to 46 life a second. It doesn't save RF from one big hit, so life and the weak resistances (cold, lightning) still come first. Then Spirit for Vitality I and later II. Rings stop at 18.
    - Strength and Spirit that amulets usually give must come from other slots.
    - A copy from a higher item level may carry a higher Warmth level (13 needs level 52, and this one is item level 53). Unconfirmed.
  - **Igniferis** (amulet) in place of Viper Idol: **yes, first.** By hand, because the sim can't see it: its Warmth aura (level 13, PoB data) gives 26 life a second and recoups 26% of damage taken as life and 13% as mana. The amulet then turns all regeneration into a pulse every 4 seconds worth double: about 238 life a pulse, or 60 a second, against 12 now. Costs 64 life, 32 Strength and 37 Spirit. Take out Vitality I and Cannibalism I (35 Spirit; 33 needed). PoB lists no Spirit cost for Warmth: check the tooltip. After Act 5's +40 Spirit, put Vitality back in, where it counts double. That beats Time of Need (about 25 a second). SET 3's regeneration passives count double too. In play: life comes back in a chunk every 4 seconds instead of steadily. Mana barely changes (Viper Idol recoups 15%, Warmth 13%). Losing Cannibalism I costs about 20 life per kill.
  - **Venopuncture** (ring) in place of Apocalypse Grip: **yes, second.** +11% boss, +3% clear, 8% less toughness, mana regeneration 33 to 27. At level 90 +8% boss. It loses 16 Intelligence, so three GLOBAL attribute passives must be Intelligence. RF changed 2847 (was Dexterity), 8493 and 48635 at 10:39 on 2026-12-23; the log doesn't say to what. All three as Intelligence gives 27, and the gems need 24. Never in place of Wrath Eye, whose leech is about 106 life a second on a boss. Not scored:
    - **Chill is added, nothing is converted.** Normally only cold damage chills. With the ring, all damage from a hit on a bleeding enemy counts, and bleeding and shock still work. Chill slows by 30 to 50% for 8 seconds; bosses take half the slow, so 15 to 25% (PoB data). Bloodied Blade starts the bleed, so chill comes from the next hit on. Sword Slash reaches the 50% cap at level 57 by PoB's threshold. SET 1's Tainted Strike and the passive before it already strengthen chill from critical hits.
    - **The drawback:** while RF is bleeding, every hit taken can chill RF by 30 to 50% for 2 seconds. A Staunching Charm (immune to bleeding) stops it.
    - Passives that reward chilled enemies are 14 or more points away (Sigil of Ice 40803), so the plan doesn't change.
  - **The Three Dragons** (helmet): **keep it in the stash.** +20% toughness and about 4% less boss damage, and lightning hits stop shocking (Shocked Ground should still work). It needs 36 Intelligence. The three changed attribute passives give 43 with Apocalypse Grip on, but only 27 with Venopuncture, so it's this or the ring. It also takes Wings of Caelyn's 21 Dexterity, which leaves 63 of the 65 needed. Freeze would mostly matter in packs: about 28% of the bar per SET 2 hit on a normal enemy, about 1% on a boss (sim). A fair rare helmet is +32% survivability with neither problem.
  - **Rechecked on the save of 2026-12-23 12:18, with the amulet and ring worn: all three answers stand.** Taking Venopuncture back off costs 10% boss and 3% clear for 5% toughness. Viper Idol is a tie with Igniferis in the sim, which can't see Warmth's healing. The Three Dragons is +19% toughness and -3% boss, but it needs 36 Intelligence (RF has 27) and leaves 63 of 65 Dexterity.
  - Strength is 103 and the gems need 80 (same save), so a belt without Strength just fits: 82. Heft adds 5 to the need.
- **Rings (2026-12-21, level 47): Apocalypse Grip and Wrath Eye.** All three pairs with Rune Nail are within about 1% boss damage, a tie. Apocalypse Grip carries 16 Intelligence: without it RF has 12 and the gems need 24. Wrath Eye carries 25% fire resistance and the leech. Rune Nail is the spare. Before replacing Apocalypse Grip, find 12 Intelligence elsewhere.
- **Belt: Damnation Shackle** (RF bought it for 3 Orbs of Transmutation, 2026-12-23; Heavy Belt). 149 life, 34% cold resistance, 24 Strength, 3.1 regeneration, flasks gain 0.43 charges a second, 2 charm slots. **+28% toughness over Invasion Snare today, +24% at endgame** (sim, level 59 save, RF's real resistances). Life 1,015 to 1,170, cold 29% to 63%, and the biggest cold hit RF survives more than doubles. Worn since the save of 2026-12-23 13:59. Armour drops 1,134 to 788. Damage unchanged. It should last well past level 65.
  - **The flask line** gives each flask one free use about every 23 seconds, on bosses too. For the mana flask (285, +54%) that's up to 19 mana a second, against 29 from regeneration.
  - Strength goes from 103 to 106, so Heft on Sword Slash (85) fits.
  - Lightning resistance is the lowest of the three elements (17% today, -3% at endgame; cold is 63% and 43% with the belt), and **RF wants cold or lightning on gear, whichever comes** (2026-12-23). Fire is exactly at its 75% cap in Act 5 and drops to 55% at endgame.
  - **Best belt mods for RF today** (sim, a fair roll each, by toughness, against a plain belt): 110 life +10%, 16 regeneration +9.5% (32 a second with Igniferis, a hand rule), 23% cold +9%, 23% lightning +8%, 23 Strength +4%, 164 armour +2%. At endgame fire (+10%) counts too.
  - **27 regeneration** (RF asked) is 54 life a second with Igniferis, on top of about 60 now. Worth about 160 life by the hand rule, but it doesn't help against one big hit. A belt with it needs about 100 life as well to beat Damnation Shackle.
  - **Next belt, only for small currency** (RF, 2026-12-23): regeneration first, ahead of life, because Igniferis doubles it. Search sent: 23 regeneration, 80 life and 15% cold or lightning, up to 1 exalted in value, so Regals and augmentations count. By a rough model of random belts, about 9 in 10 matches beat Damnation Shackle, by 8 to 10% on average. **Regeneration alone doesn't:** without life, only about 1 in 6 do. Too few results: drop regeneration to 18 and raise the resistance to 20. The model leaves out Damnation Shackle's flask charges.
- **Belts for Igniferis** (2026-12-23, with the amulet and Venopuncture on, not yet bought): a rare with 85 life, 30 cold, 25 Strength and 20 regeneration is +19% toughness and about 40 life a second. **Goregirdle** (unique, level 24) brings 20 to 30 Strength, 10 to 20 regeneration and doubled armour: +6% toughness and about 30 life a second. Prices unknown.
- **White and blue belts aren't worth picking up** (RF doubted it, 2026-12-23, and the numbers agree). Against Invasion Snare, with the amulet and ring on: 100 life alone is +3% toughness, 80 life and 25 cold +10%, 120 life and 30 cold +17%. About 1 blue in 80 rolls 100 life with a resistance or Strength (PoB's mod weights). **Invasion Snare is still a weak slot:** no life and no elemental resistance. A yellow drop or a bought rare fixes it.
- **Belt and amulet both hold up Strength** (level 53, 2026-12-21). RF has 125 and needs 85. Invasion Snare gives 21 and Viper Idol 32, so either can go but not both, unless the new pair brings at least 13. `trade.py` checks one slot at a time and can't see this.

### Runes
- **Storm runes go in armour, not in these swords** (RF asked; level 60 save of 2026-12-23 14:48, sim). A Greater Storm Rune over Empyrean Fang's Lesser Iron: 0% boss, +2% clear. Over the Falchion's Greater Iron: -1% / +1%. Ties, and the old rune is destroyed. **In the helmet's open socket: +18% lightning resistance (52% to 70%), +10% toughness.** For the swords, only a Greater Tempered beats the iron runes: +6% / +4% in Empyrean Fang.
- **Greater runes: Greater Tempered first, in both swords** (adds 9 to 12 physical damage). Sim, live save of 2026-12-21, against Storm in Blood Beak and Lesser Iron in Viper Needle. The Balanced tree gives the same order.

  | Rune | In Blood Beak: boss / clear | In Viper Needle: boss / clear |
  |---|---|---|
  | **Greater Tempered** | +6.0% / +2.4% | +3.6% / +2.9% |
  | Tempered | +3.6% / +0.5% | +1.2% / +0.9% |
  | Greater Storm | +1.5% / +2.6% | +0.8% / +4.7% |
  | Greater Iron | +0.1% / -2.3% | +1.0% / +0.7% |
  | Greater Desert, Greater Glacial | about 0 / -1 to -2% | -1% / 0 to +1% |

  Blood Beak gains most because its 59% increased physical multiplies the added damage. Greater Iron only gives 18% against Lesser Iron's 14%.
- **From about level 50:** Farrul's Rune of the Hunt for bosses, Saqawal's Rune of the Sky for elemental damage, Perfect Storm. Not scored yet.
- A socketed rune can be overwritten, which destroys the old one. It can't be taken out.
- "Bonded" lines on runes do nothing for a Duelist.
- Current rune values are in `.advisor/planner/Data/ModRunes.lua`. The copy under `.advisor/pob` is older.

**The main sword: Empyrean Fang, a Kopis. Finished 2026-12-22**, all six modifiers full. RF made it from a blue Kopis with an Essence of Electricity, then three Exalted Orbs. 111% physical, 4 to 11 physical, 2 to 56 lightning, +2 to all melee skills, +13 Strength, +10% crit damage, 20% quality, Lesser Iron Rune. It takes Oblivion Thirst's place in Weapon 1. Level 55 save, sim, boss / clear against Oblivion Thirst and Blood Beak:
- **Off-hand: Oblivion Thirst** (worn in the save of 2026-12-22 02:38; Parry is still listed). +73% / +58% with it, +69% / +53% with Blood Beak, which heals 4 life per hit instead. Sword Slash tooltips read out on a call: Oblivion Thirst 6,159, Blood Beak 5,842, Viper Needle 5,677. Whetstones to 20% on Oblivion Thirst would make it +80% / +65%.
- **The rune is the only thing left to improve** (beside Blood Beak): Greater Tempered +82% / +63%, Tempered +76% / +59%, Greater Iron +71% / +54%, Greater Storm +68% / +58%. Only Greater Tempered beats the Lesser Iron by more than a tie (about 7% boss).
- **Never:** Chaos Orb, Orb of Annulment or a Perfect Essence (each removes a modifier at random), or a Vaal Orb.
- Bloodied Blade costs 50 mana with it and Blood Beak, 45 with Oblivion Thirst.
- **For the next blue sword:** quality first, then one essence, which makes it rare, then Exalted Orbs. An Essence of Abrasion cost far too much this time.

**When to craft a sword and when to buy** (RF raised it, 2026-12-23; the coach agrees). Buy by default. Spend Exalted Orbs only on a sword that already has both rare parts: about 100% physical or more, and + levels to melee skills. Empyrean Fang had both. Most Exalted Orb results add little.
- **Dusk Gutter**, a Kopis RF made with an Essence of Electricity (70% physical, 2 to 60 lightning, 9 mana per kill, no socket, 0% quality), has neither. In the off-hand against Oblivion Thirst (level 57 save of 2026-12-22 13:40, sim, boss / clear): +3% / +5% as it is, a tie; 20% quality +7% / +10%; quality and an Iron Rune +9% / +12%. One Exalted Orb on top of as it is: flat physical +9% / +12%, + levels +13% / +16%, attack speed +6% / +10%. Everything landing well: +22% / +28%. A fair bought sword is +22 to 26% boss for up to 3 exalted.
- So wear it if RF wants the mana, and spend nothing more on it.

**Essences on swords** (sim, level 48 save, 2026-12-21). An ordinary essence turns a Magic item into a Rare one, so it can't improve either worn sword. Each figure is that roll added to Viper Needle, boss / clear:
- **Essence of Abrasion** (12 to 22 physical): +14% / +9%. The one to use.
- Essence of Ice (18 to 29 cold): +6.5% / +7%, or +3.4% / +4% at level 90. Brutality II halves elemental damage on Sword Slash and Bloodied Blade.
- Essence of Haste (18% attack speed): +4% / +6%.
- **Cutlass** (level 45) has 27% more base damage per second than Slaughter Blade, so a Magic Cutlass is the one to look for. The rare Torment Song (27% physical, 2026-12-21) was 7 to 8% behind both worn swords as it is, 2 to 3% behind with a Greater Storm Rune, and about 11% ahead only if an Exalted Orb lands flat physical.
- **Maelström Sever, a Runic Shortsword, is the one to craft on** (RF pasted it, 2026-12-21; sim, level 52 save, in place of Viper Needle, boss / clear). Its base allows 2 sockets where the others get 1; it has none yet. It has 1 prefix and 3 suffixes, so two Exalted Orbs can only add prefixes. Both worn swords are finished: Viper Needle is full and Blood Beak is corrupted.
  - As it is: -8% / -11%. Two Storm runes: -2% / +1%, a tie. Two Greater Storm: +2% / +6%. Two Greater Tempered: +5% / 0%.
  - Two Storm runes and one middling prefix: % physical +26% / +19%, flat physical +8% / +7%, lightning +6% / +13%, cold +3% / +6%, accuracy -2% / +1%.
  - All 21 pairs of prefixes with two Storm runes: 16 are over +10% with middling rolls, 6 with low rolls, none behind. Real odds aren't known.
  - **Order:** Exalted Orbs first, sockets (Artificer's Orbs) and runes only if it lands well. It would cost Viper Needle's 27 life per kill for 19 mana per kill.
- **Falchion** (level 57) has 75 base damage a second against the Kopis's 60, but 5% crit against 8% (PoB data, not scored). At level 58 RF can use it, so it's the white or blue sword to look for.
- **Kopis** (level 51) was the strongest plain base before that: 60 base damage per second and 8% crit, against Slaughter Blade's 49 and 5% (PoB data).
- **Oblivion Thirst, a Kopis,** was in Weapon 1 until Empyrean Fang, with a Lesser Iron Rune, no quality yet (save of 2026-12-22 00:49). 35% physical, 79 accuracy, 33% crit, 8% attack speed, small fire and lightning. All six modifiers and its one socket are filled, so only whetstones and a better rune can improve it. 20% quality: +9% / +6%. Storm instead of Lesser Iron is a tie.
- **Off-hand: Blood Beak, not Viper Needle** (RF argued for it on 2026-12-22 from the in-game tooltip and the healing, and the sim agrees it costs nothing; the swap isn't confirmed yet). Level 53 save, beside the Kopis, boss / clear against Viper Needle:
  - Blood Beak as it is: +1% / -2%. With a Greater Storm Rune, which Viper Needle has: +2% / 0%. Which hand holds which sword makes no difference.
  - Healing: Blood Beak gives 4 life per enemy hit, by its own hits only (PoB treats it so; not checked in game). That's about 5 to 10 life a second on a boss (hand estimate), where Viper Needle gives nothing. Viper Needle's 27 per kill heals more in packs, unless an enemy takes about 7 Blood Beak hits to die.
  - Viper Needle can take quality and Blood Beak can't. At 20% it would be ahead by about 4% / 7% with the Kopis finished, for about 20 whetstones. The Kopis comes first.
- **When Sever replaces Blood Beak** (Kopis at 20% quality, boss / clear against Blood Beak there): as pasted -7% / -7%, two Storm runes -2% / +3%. One middling prefix, no runes, then with two Storm runes: % physical +9% / +9%, then +16% / +19%; flat physical -1% / -1%, then +4% / +9%; lightning -2% / +4%, then +4% / +14%. Flat physical and lightning together: +4% / +10%, then +10% / +20%. So only % physical, or two good damage prefixes.
- The big one is % physical: 97% adds +31% / +22%. So use Abrasion on a Magic sword that already has 85% or more. That pair alone beats Viper Needle by +26% / +15% on the same base with the same rune.

### Jewel
- The Ruby on the way to Spirit of Daresso: Empowered Attacks deal 18% increased damage. That beats the Emerald with 3% attack speed as long as Intimidate's empowered hits land on Bloodied Blade and Sword Slash, which is test 4 in `open-tests.md`.

## Defences: the build's weak side
- At level 47: 851 life, low armour and evasion, resistances about 10 to 15% each. The save always carries the endgame penalty, so `now.py` prints today's and endgame's.
- The tree has almost no defence today. The level 71 dual-sword build RF compared against has six defensive passives.
- In order: resistances on the rings, boots and belt, which cost no passives; then Saqawal's Hide and Talon, the first 4 points of the Balanced plan. The plan adds more later, but life has to come from gear (`endgame-plan.md`).
- **Unclaimed on 2026-12-20:** the shrine in the Spires of Deshar (Act 2), +10% lightning resistance for good. Check that RF has taken it.
- Sustain comes from Pit Fighter's leech, Conviction's leech on kill, and life per hit and per kill on the swords.
