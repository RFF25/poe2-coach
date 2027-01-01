# Mithrilborne endgame plan: Balanced (level 90 target)

RF chose Balanced over Damage first and Tougher on 2026-12-21. Built from the level 47 save of 12:46 and re-measured on the level 48 save of 13:14, which has the same passives. Adjust the path as results come in.

- **Data:** `coach/endgame-plan.json`. Every node with its set, milestone and note, plus the ascendancy, gems and Path of Building (PoB) notes.
- **To write the in-game file and the PoB plan:** see `tools.md`.
- **Progress:** `python now.py` lists what is missing from the next milestone.

How to play it is in `build.md`. The goals are in `goals.md`. Swords do the core damage, all three sets are used, and the elemental part is the lightning on Charged Slash, Blade Conduit and the Heralds. The tree itself no longer invests much in lightning; what that costs is in `decisions.md`.

## Know these first
- **Blood Stance counts as Ready Stance** (settled 2026-12-23). About half the level 90 boss gain rests on it. The game's Ready Stance keyword text says Blood and Sand Stance "otherwise function identically to, and count as, Ready Stance" (poe2db, `Ready_Stance`).
- **Bloodied Blade's mana cost has no fix yet**: about 154 of 500 mana at level 90.
- **The biggest physical hit RF survives barely moves**: +4% in set 1 at M4. Passives here add armour, evasion and resistances. Life has to come from gear.
- **Set 3 is the shield for now** (RF, 2026-12-21), and still open to better ideas. See "Set 3" in `build.md`.

## What the tree is worth
Against the passives RF has now. Level 90, a level 83 boss, fair level 90 gear and the planned supports (all assumed). Boss is the fight sim, clear is set 2 on packs, toughness is the average of the four biggest hits and the hit pool, half with resistances short of the cap and half with better gear.

| Milestone | Points from now | About level | Boss | Clear | Toughness |
|---|---|---|---|---|---|
| M1 | 16 | 60 | +30% | +24% | +11% |
| M2 | 30 | 65 | +86% | +63% | +11% |
| M3 (as it was, before 4 points moved in from M4) | 39 | 75 | +105% | +71% | +15% |
| **M4** | 55 | 90 | **+158%** | **+119%** | **+15%** |
| Old plan at M4 | 54 | 90 | +67% | +89% | +13% |

Measured on 2026-12-22 (level 55 save, the new swords). The plan before that day's set 2 change scored +158% / +95% / +25% at M4 the same way. **So set 2's new line buys about 12% more pack damage and costs about 8% toughness by level 90**, all of it in set 2. The last row is older and used other gear, so compare it with nothing here.

On the 12:46 save, before a gear change added lightning resistance, M4 toughness read +40% and the old plan's +15%.

At M4, in set 1: biggest physical hit 2,089 to 2,178, fire 3,661 to 5,078, lightning 4,489 to 7,901, hit pool 3,831 to 5,547. In set 2 the hit pool is 7,517.

## Points
- **Level 90 gives 114 points:** 89 from levels, 24 from quests, 1 from the ascendancy. The plan uses all of them: 84 GLOBAL plus 30 set points.
- **Each set caps at 30:** 24 from quests plus Manifold Master's 6. One set point buys a node in every set, so only the biggest set costs anything.
- **Taken at level 48:** GLOBAL 43, SET 1 16, SET 2 16, SET 3 12. The only refunds in this plan are set 3's 12 old grenade passives. Letting the search refund anything gained under 1%.

## The tree, by milestone
Take them in this order; each one connects when its turn comes. Notables are bold.

### M1: about level 60
- **GLOBAL** (10): Armour and Evasion 59281, Armour and Evasion 1221, **Saqawal's Hide** 35743, **Saqawal's Talon** 62237, Bleeding Damage 21721, Attack Damage against Bleeding Enemies 55066 and 19796, Dual Wielding Damage 63267, Attack Damage 19223, Dual Wielding Damage 65424.
- **SET 1** (6): **Bleeding Out** 18308 (needs the bleeding nodes above), Attribute 51048, Critical Hit Damage 33946, Critical Hit Damage against Bleeding Enemies 57227, Non-Damaging Ailment Effect 23259, **Tainted Strike** 22864.
- **SET 2** (2, free alongside set 1's): Electrocute Buildup 4046 and 29402. Both are lightning damage for a Duelist.
- **SET 2, the pack line** (4, free alongside set 1's): Attack Area 9737 and 24813, Attribute 14340 and 26786. It needs no GLOBAL point.
- **SET 3** (18, free alongside): Attribute 28370 and 7628, Life Regeneration on Low Life 23650 and 13562, **Desperate Times** 56616; Life Regeneration 11916, **Hard to Kill** 50609; Armour and Evasion 24009 and 34433, **Defiance** 32354; Attribute 41646 and 48670, Life Regeneration 11329 and 48035, **Hale Heart** 15374; Attribute 51299, Flask Duration 7922, Life Flask Recovery 45962. The first 4 need no refund.

Saqawal's pair comes first because defence is the weak side. By damage per point it would come last.

**Why set 2 takes the pack line** (RF, 2026-12-22). RF finds a banner branch underwhelming for set 2: War Banner is mostly down while clearing. That removes the case for Inspiring Leader there, which only works while it stands. Set 2 now goes for area, attack damage and lightning damage: all 12 points together are +19% clear and +8% area on today's gear (sim), with nothing to refund later.
- It starts slowly: the first four points are +3% clear and +8% area, because two are attributes.
- **It replaced the defence line** (Brinerot Ferocity, Redblade Discipline, Insulated Treads, Strong Chin, Path of the Renegade): +19% toughness in set 2 and +2% clear at level 90. By this plan's own weights the two are a tie, so RF's preference decided it. **If RF still dies in packs at about level 60, spend M2's and M4's SET 2 points on that line instead:** 56978 (as SET 2, from 40341), 21274, 24963, 32555, 9535, then 1019, 45037, 9736.
- **No passive in reach adds bounces.** The ones that do (Branching Bolts 37806 and two before it, one more bounce in all) are 25 or more points away. Bounces come from Charged Slash's quality, Volt and Chain I.
- Blade Capacitor 21816 does nothing here: it needs five Buried Blades, and none of RF's skills make them.

### M2: about level 65
**No test needed first:** Blood Stance counts (top of this file). The seven GLOBAL points from 54818 to Initiative are +19% boss, +18% clear and 6% more area on RF's gear at level 60. The first five, up to Deadly Flourish, are +13% / +10% (save of 2026-12-23 14:48, sim).
- **GLOBAL** (10): Attribute 15182, 54818 and 2864, Readied Stance Damage and Critical Damage 39564, Readied Stance Damage 62039, **Deadly Flourish** 49618, Readied Stance Damage 3516, **Initiative** 23227, Critical Damage while Readied 38663, Melee Damage 53996.
  - **38663 comes first of what is left** (moved up from M4 on 2026-12-29): +3.1% boss and +1.7% clear for one point, against +1.6% and +1.2% for Melee Damage and about +1.4% and +0.6% a point for the way to Champion of Theopolis (level 68 save, sim).
- **SET 1** (5): Bleeding Damage 65322, 58718 and 35015, **Slicing Stance** 33216, Physical Damage 33613.
- **SET 2** (5): Attack Damage and Skill Duration 30820 and 25170, **Prolonged Assault** 19442, Lightning Damage 64352 and 44345.
  - **Why Prolonged Assault first** (RF asked, 2026-12-23; level 60 save, sim, with the Deadly Flourish group taken). The three points are 32% increased attack damage: +5.7% clear, 1.9% a point. The two Lightning Damage nodes are 1.6% a point. Every notable within 7 points of SET 2 was scored, and the next best is about 1.0% a point. It only counts the damage: 32% longer skill effects (Shocked Ground, War Banner) and buffs expiring 10% slower are extra.
  - It adds no reach. The nearest notable that does is Catapult, 6 points for about 7% more area. For defence instead, Armour and Evasion 50124 is one point for +2.0% toughness in SET 2.
- **SET 3** (8, free): Life Flask Recovery 48589, **Heavy Drinker** 15617; Armour applies to Elemental Damage 61657, 17750 and 658; Armour and Evasion 36170, **Backup Plan** 53853, Armour and Evasion 14394.

**The last weapon set points** (moved here from M4 on 2026-12-29, because RF's quest points arrived by level 66). They fill all three sets at 30, and every point after them is GLOBAL.
- **SET 1** (3): Bleeding Duration 13425 and 315, **Aggravation** 6655 (RF, 2026-12-30). RF first took Bleeding Duration 62194, Attack Speed 49231, and Projectile Speed and Physical Damage 43843, so refund those three.
  - **Why Aggravation:** attack hits aggravate a bleed older than 4 seconds, and an aggravated bleed deals 100% more (poe2db, PoB). RF's big bleed lasts about 8 seconds, so its second half doubles. With the refund counted: **+9% boss** at level 73 and at 90, opening -1% now and +3% at 90. Hand-added to a scratch copy of `sequence.lua`, on a boss that stands still. A moving boss already takes the 100%, so the real gain is smaller. Untested in game. SET 1 only, because it needs a long bleed on a boss.
- **SET 2** (3): Lightning Damage 48833, Critical Damage 26319, Critical Hit Damage 30990.
- **SET 3** (4, free): **Knight of Tarcus** 1861, Armour applies to Elemental Damage 65324, **Knight of Izaro** 9863, Armour and Evasion 49280.

**Before Aggravation: why not Smoke Inhalation** (RF, 2026-12-29: not worth two points, since the Fire Damage node before it does nothing). Every one and two point option next to SET 1 was scored. Against leaving the two points empty (sim):

| Pair | Boss now | Opening now | Boss at 90 | Opening at 90 |
|---|---|---|---|---|
| **63445 + 43843** (chosen; RF took 49231 for 63445, the same 3%) | +2.6% | +4.7% | +1.8% | +4.1% |
| Fire Damage 52746 + Smoke Inhalation 54148 | +2.7% | +0.9% | +2.5% | +0.8% |
| Two Attack Speed, 63445 + 49231 | +2.0% | +6.3% | +1.5% | +4.5% |

- **Bigger passives a point or two out of reach** (RF asked, 2026-12-29; level 67 save, sim). Every notable within 5 points of SET 1 was scored, and the best six again with SET 1's cheapest refunds. All tie with the chosen pair, now and at level 90, so nothing changes:
  - **Blurred Motion** 42177 (4 points, refund 2): -2% boss, +2% opening now; -1% and -1% at 90. The sim never misses and doesn't count evasion while moving, so its accuracy and evasion are extra.
  - **Swift Flight** 56714 (4 points, refund 2) and **Passthrough Rounds** 56016 (3 points, refund 1): +1% boss, opening level. Swift Flight starts with 43843, so it stays open.
  - **Deterioration** 14343 (5 points, refund 3): +1% boss, -2% opening.
  - **Gem Enthusiast** 32976 (4 points, refund 2): +7% toughness in SET 1 for -5% boss.
  - Refunding **Cull the Hordes** 36341 makes each about 1 to 2% better in the sim, because the sim can't see it. It ends a rare at 14% life instead of 10% and a boss at 7% instead of 5%, which is worth at least as much. Keep it.
- For defence instead, once GLOBAL 52442 is taken: Armour and Evasion 34061 and **Untouchable** 56910 are +2.5% toughness in SET 1.
- Critical Damage while Readied 38663 is the best single point (+3.1% boss now), but it stays GLOBAL. Moving it to SET 1 gained nothing by level 90 and cost set 2 1.6% clear.
- **Not strike range** (RF asked, 2026-12-29): Sword Range 10783 and 9762 are +0.1 m each, with no damage. Unerring Impact 38888 is +0.3 m, two points past Melee Damage 53996.
- SET 2's three are +4.0% clear on the level 66 save, and nothing clearly beats them.

### M3: about level 79
- **GLOBAL** (13): Attribute 64471, Readied Stance Damage 7094, Bleeding Damage 48811, **Champion of Theopolis** 23537, Bleeding Damage 38971, Readied Stance Damage 40318, 16234 and 51422, **Champion of Sarn** 43370, **Master of the Arena** 55483, **Jewel Socket** 20785, Readied Stance Damage 21507, **Inspiring Leader** 4661.
- **The near jewel socket is a spare, not the plan** (2026-12-30): Bleeding Duration 19129, Coagulation 9290, Jewel Socket 59740. With a middling Ruby the three are +4.6% boss and +2.8% clear, against about +5.7% and +3.4% for three average points on the Champion route (level 71 save, sim). It ties with the three Attack Speed passives in M4. **A great jewel changes that:** three top bonuses, or the best Emerald below, make the three points about +5 to 7% boss and +4 to 5% clear, ahead of the first three on the Champion route (+4.3%, +2.3%). Once RF owns one, move the socket to the front in place of those Attack Speed passives. It was the plan for a few hours, on a bleed number that was 2.75 times too high (`tools.md`).
- **Bleeding duration is close to a trap here** (RF, 2026-12-30: packs die at once, and RF reapplies bleeds on bosses). Only the strongest bleed deals damage. That is Sword Slash from Blood Stance, after a parry or a spent Frenzy Charge: about 15,000 a second for 8.7 seconds, seven times Bloodied Blade's own (level 71 save, sim). Longer only pays when the next one comes later than that. 5% duration is about +0.4% boss and nothing in packs.
- **Champion of Sarn is only a key** (RF asked, 2026-12-30). The game locks Master of the Arena until both Champions are taken (PoB tree data), and the jewel socket is behind it. Until that day the plan had Champion of Sarn in M4, so RF would have got stuck at Master of the Arena. Neither does anything here: only Sand Scour and Gladiator's Prowess enter Sand Stance, and RF uses neither.
- **Why the branch still earns its points** (level 90, sim). Champion of Sarn, 21507, Master of the Arena and the socket are +11% boss and +6% clear for 4 points with a strong Ruby (20% attack damage, 15% critical damage bonus, 15% bleeding magnitude), about +7% and +4% with a middling one, and only +2% and +2% with no jewel. Other points nearby give about 1 to 1.5% toughness each and almost no damage. So have the Ruby before taking Champion of Sarn.
- **Inspiring Leader** gives +25% to all elemental resistances while War Banner stands; the numbers assume 60% of a boss fight. RF says it is mostly down in packs, so skip it if gear has capped resistances.
- **The other way to Inspiring Leader** (2026-12-30): Attribute 28175, Banner Glory Gained 48026, Banner Area 20842, then 4661 and the socket 20785, with no Champion of Sarn or Master of the Arena. It ends about 2% lower for boss and packs, a tie. Take it if elemental damage on bosses becomes the problem: Inspiring Leader is then 4 points away (+23% toughness while the banner stands, level 71 save).

### M4: about level 90
- **GLOBAL** (8): Attribute 56978, Attack Damage and Accuracy 64665, 51847 and 33974, **Unexpected Finesse** 31189, Attack Speed 97, 14254 and 52442.

### Checked and left out (2026-12-30, level 71 save, sim)
- **Battle Dance** 3608: 35% increased attack damage while moving, 3 points (27240, 58827). RF moves during Bloodied Blade and Charged Slash, so it is +0.7% boss and +4.6% clear at level 90 as GLOBAL points. In SET 2, in place of its three weakest passives, it is +2.4% clear: a tie. If Sword Slash counts as moving it is about +5.5% boss and +5.4% clear today, and it beats Unexpected Finesse a point (`open-tests.md`, 29).
  - **The math** (level 72 save, 2026-12-30, sim): Charged Slash already has about 578% increased damage on the spin and 454% on the projectiles, so 35% more makes 678 into 713, or +5.4% clear. The two passives before it add no damage. Together the three lower the movement penalty by 1% (5% more, 3% and 3% less).
  - **As a SET 2 swap** for Movement Speed 40341, Critical Damage 26319 and Critical Hit Damage 30990 (they're worth 2.4% clear): +2.9% clear, no boss change. Nothing else tried for those three points beats it; three Attack Speed passives come close (+2.7%). **It also costs 2% running speed after a kill**, which RF values more than the damage, so leave it out. It breaks even if RF moves for about 45% of Charged Slash. **As GLOBAL points it loses** to the next three on the Champion route (+4.4% boss, +2.3% clear, +1% toughness).
- **Passives the sim scores at zero** (RF asked, 2026-12-30; level 73 save, all 376 within 3 points). 247 score zero. Most really do nothing here (accuracy: RF never misses; crossbow, grenade, companion, banner, two-handed). These do something:
  - **Aggravation** 6655: in the plan since 2026-12-30 (M2, SET 1). Keep Cull the Hordes 36341, which also scores zero.
  - **Running speed.** Today 126% of base, 136% in set 2 after a kill. **Momentum** 44765 (11066, 26663): +5% faster everywhere, because the body armour's base slows RF by 5%, and slows on RF are 21% weaker. **Light on your Feet** 55131 (32564, 37519): +4%, and no Hinder or Maim. **Tactical Retreat** 17825 (28175, 46931): +7% and about +4% damage, only with 5 enemies within 3 metres. Each is 3 points from GLOBAL.
  - **Walking in Ready Stance.** The stance halves speed. **Ready to Strike** 52308 (29675, 38737) makes that 72% instead of 50%, so 45% faster while holding Bloodied Blade. The first point alone is 10% faster.
  - **Movement matters most in SET 2** (RF, 2026-12-30: that's where RF crosses the map and clears trash). SET 2 swaps, measured at level 73 with the after-kill speed on; level 90 is within half a percent:

    | In | Out | Running speed in set 2 | Clear |
    |---|---|---|---|
    | **Momentum** 44765 (11066, 26663) | Critical Damage 26319, Critical Hit Damage 30990, Area Damage 59480 | +5.3% | -3.6% |
    | Light on your Feet 55131 (32564, 37519) | the same three | +3.5% | -3.6% |
    | Both | those, and Lightning Damage 48833, 44345, 64352 | +9.0% | -7.5% |
    | Blur 35987 (four attributes first) | those three, 48833, 44345 | +2.8% | -6.2% |

    **RF turned Momentum down** (2026-12-30): three points is too much for 5% speed and weaker slows, which are rare. So SET 2 stays as it is; the others here are worse value. Keep Movement Speed 40341 and 62051 (about 2% each after a kill, for one point) and Adrenaline Rush 17340. A body armour with no speed penalty would make Momentum useless.
  - **Natural Immunity** 934 (9825), 2 points: 23% harder to stun, 29% harder to freeze, shock or ignite.
  - Small: Unerring Impact 38888 (+0.3 m reach, 2 points), Life on Kill 65523 (1% life a kill, 2 points), Life Leech 21468 (8% more leech, 1 point).
- **Refunding freely** (44 points, bleed corrected): about -5% boss, +11% clear and +4% toughness against this plan at level 90. It gives up Spirit of Daresso, which the sim can't see. Not worth it.

### Links to keep
- SET 2's pack line hangs on SET 2 14340 and 26786. Don't refund either.
- SET 1's Bleeding Out hangs on the GLOBAL bleeding-enemy nodes.
- The whole Initiative group, and 38663, hangs on GLOBAL 2864.

## Attributes
The eight attribute nodes each give 5 of one attribute. Pick what the gems are short of at the time. The final supports need about 95 Strength, 75 Dexterity and 30 Intelligence. Strength and Dexterity are one pool (`goals.md`). On the level 48 gear RF has 104, 79 and 28, so today that means one Dexterity, then three Intelligence. **It leans on leveling gear** (Apocalypse Grip and Viper Idol), so check again after each gear change. A SET 1 or SET 2 attribute only counts in that set.

## Ascendancy: the last 4 points
Taken: start, Formative Years (Pit Fighter), Armour and Evasion, Passive Points, Manifold Master, with Conviction in set 1 and Determination in set 2.

| When | Node | Why |
|---|---|---|
| Now, free | **SET 3 mastery: Consideration** (18262) | +15% block chance and 10% increased Spirit. The Spirit only counts in set 3, so don't spend it |
| 3rd trial | Attack Damage (27144), Traditions of Combat (34566): choose **Karui** | +15% attack damage, then the culture choice |
| 4th trial | **Karui Artefacts** (49874), Attack Speed (42459) | +200 life: about +20% toughness now, +10% at level 90. Attacks also gain physical damage from their life cost, and mana flasks grant Guard. +4% attack speed |

- **Get these early.** On today's life total, Karui Artefacts is worth more toughness than any passive in the plan.
- **Not chosen: Defensive Styles** (57008), 2 points. Its Bait and Switch option softens one hit by 40% and grants a Frenzy Charge for Bloodied Blade. The sim can't score it.
- **Brinerot is out.** Its lightning skill throws your weapon until you recall it, which breaks dual wield mid-fight.
- **Vaal Artefacts** (30% lower attribute requirements) is the fallback if attributes get tight.

## Gems and supports (5 supports each at the end)
Unchanged from the first plan, except Sword Slash (2026-12-23). RF has no open skill slot, so nothing here adds a skill. PoB, level 47 gear, skill gems at 20/20%. Gains are against the level 47 supports.

**Not solved: mana.** With these supports and a level 19 gem, Bloodied Blade costs about 154 of 500 mana. The damage numbers in this plan ignore that. It has to come from gear, flasks or cheaper supports.

| Skill | Bound to | Supports, in the order to add them | Gain |
|---|---|---|---|
| Sword Slash (weapon skill) | Weapon (set 1 use) | Brutality II, Heavy Swing, Heft, Retaliate II, Close Combat II | boss about +50% over the first plan's five, +22% if the stun buildup never lasts |
| Bloodied Blade | Unbound | Brutality II, Heft, Close Combat II, Rage III, Open Wound | +69% with Chaos Attunement in Rage II's place |
| Charged Slash | Unbound (clear from set 2) | Elemental Penetration, Lightning Attunement, Elemental Armament II, Elemental Focus, Volt | hit +75% |
| Blade Conduit | Unbound | Elemental Penetration, Elemental Armament II, Lightning Attunement, Innervate, Deliberation | see below |
| Parry | Set 1 | Steadfast II, Shattering Parry, Prolonged Duration II, Uruk's Smelting (Retaliate II until then) | about +18% boss while armour is broken (`build.md`, Open sockets), and up to +13% more from Uruk's Smelting (`build.md`, Supports the sim scores at zero) |
| Intimidate | Set 1 | Raging Cry, Corrupting Cry II (Tireless until then), Cooldown Recovery II, Reprieve | |
| Rending Dash | Unbound | Brutality II, Cooldown Recovery I, Heavy Swing, Momentum | see `build.md`, Rending Dash |
| War Banner | All sets | Magnified Area II, Prolonged Duration II, Daresso's Passion (Glorious Carnage until then) | |
| Berserk (replaced Herald of Thunder, 2026-12-29) | All sets | Vitality II: 2% of life a second, doubled by Igniferis | about +11% on every attack at full Rage, +13% at gem level 20 (`build.md`, Spirit) |
| Herald of Blood | All sets | Magnified Area II, Lightning Attunement, Bounty | |

- **Sword Slash:**
  - **Retaliate II is in the plan** (RF, 2026-12-23). The fourth socket opens by itself at level 64 (RF). Then: Brutality II, Heavy Swing, Heft, Retaliate II. Heft takes Close Combat I's socket. Against today's three that's +26 to 29% boss, counting only the one or two Sword Slashes that land before a parry's stun buildup drains; +10% if none do. Close Combat II goes in the fifth. Until 64 Bloodied Blade's open socket holds Efficiency II for mana (`build.md`, Mana).
  - **At level 64 it's a tie with Close Combat II** in the same socket (+27%). Retaliate II goes first because RF wants it and it saves a level 5 uncut. With five sockets it's clearly ahead: about 18 to 21% over Chaos Attunement.
  - **If test 22 fails** (the stun bar is usually empty when the first Sword Slash after a parry lands): Brutality II, Heavy Swing, Heft, Close Combat II, then Chaos Attunement fifth.
  - Heavy Swing stays for good. In the boss fight sim at level 90 it's worth about 22% more than Chaos Attunement in the same socket. The first plan dropped it for Culling Strike II, which the fight sim scores at zero; a cull is worth about 5% of a boss's life.
  - All the supports together need about 95 Strength, 75 Dexterity and 30 Intelligence (PoB's 80, 80 and 40, moved by hand for the new Sword Slash set). See "Attributes" below.
  - Heft and Close Combat II are tier 5, so they need level 5 or higher uncut supports. Retaliate II is tier 4.
- **Charged Slash:** Elemental Focus adds the most damage, but it stops the skill from inflicting elemental ailments. The readied version never shocks anyway, and Blade Conduit stays the Shock source. If reach matters more than damage, swap it for Chain I (hit −34%). Gem quality still adds +0.1 chains per 1%.
- **Blade Conduit is an occasional opener** (RF, 2026-12-23), so each cast has to count and its cooldown doesn't matter. Level 60 save, sim:
  - **Innervate replaces Cooldown Recovery II.** While it's up, Charged Slash does +22%, for 5 seconds after the cast. It needs a Shock (test 25). Cooldown Recovery added nothing to a cast and 30% to its mana.
  - **Deliberation replaces Close Combat II.** +20% hit at any distance and no extra mana, for a level 3 uncut. Its catch is moving slower during the cast (0.7 seconds). Close Combat II is +18% on enemies close by, fades with distance, adds 20% mana and needs a level 5.
  - **Nothing trades a longer cooldown for damage here.** Hourglass, Expanse, Excise and Execrate refuse a skill that already has a cooldown, and this one has 6 seconds. Second Wind I does fit (two casts stored, 12 seconds each), but a second cast does about what Bloodied Blade into Charged Slash does in the same time, at about 150 mana a cast.
  - Magnified Area II is the pick for a wider cast (+27% area, 3.9 to 4.3 metres), but it's blue and adds 30% mana.
  - No Elemental Focus, because Innervate needs its Shock.
- **Excluded from the search** because PoB overrates them:
  - Hourglass: it puts a long cooldown on the filler.
  - Ambrosia: PoB assumes full flasks.
  - Overabundance, Deliberation and Perfection: conditional. Deliberation is picked by hand for Blade Conduit.
- **Rage III finishes the Rage socket; Rage II holds it until then** (RF asked, 2026-12-23). Both give 5 Rage a hit. Rage III (tier 5, level 5 uncut) adds 10% attack speed while Rage isn't full: at most +2.3% boss and +3.0% clear if it never fills, and under 1% on most bosses (sim at level 59, plus a hand timeline). No downside, but it's the last level 5 to spend, after Heft and both Close Combat IIs.
- **A Rage support is in Bloodied Blade for good** (2026-12-23), in place of Chaos Attunement. The old list left the finished build with no Rage except Intimidate's, because it assumed today's Wings of Caelyn and Rage I. By hand it's about +22% boss and +19% packs, for 1% boss (sim). It also needs 5 less Intelligence.
  - **The Rage passives don't add enough on top:** 2 to 4 points are worth about +3 to 4%, and the cheapest planned points to drop for them cost about the same (sim). Without a Rage support they would be worth 5 to 8% a point, so they're the fallback if that socket is ever needed.
- **Open Wound** is in Bloodied Blade's fifth socket because it debuffs bleeding enemies (+12% boss in Brutality II's place at level 66; `build.md`, Gems). PoB doesn't model it. Use it before the fifth socket too: it goes in ahead of Brutality II, which comes back when there is room.

## Jewels
Sockets: 2491 is taken; 20785 comes at M3. A rare jewel has up to two prefixes and two suffixes. Every bonus was scored at a middling roll on the level 71 save (2026-12-30, sim, bleed corrected):

| Tier | Bonus | On | Boss | Clear |
|---|---|---|---|---|
| 1 | 11% sword damage (prefix) | Ruby | +1.8% | +1.7% |
| 1 | 10% attack damage (prefix) | Ruby, Emerald | +1.6% | +1.5% |
| 1 | 15% critical damage bonus (suffix) | Any | +1.5% | +1.2% |
| 1 | 10% melee damage (prefix) | Ruby | +1.5% | +1.2% |
| 2 | 15% damage with hits against Rare and Unique enemies (prefix) | Emerald | +2.4% | 0 |
| 2 | 3% attack speed (suffix) | Emerald | +0.8%, +3.5% in the first 6 seconds | +1.4% |
| 2 | +2 maximum Rage (prefix) | Ruby | about +1.3% | about +1.3% (hand estimate, level 59) |
| 3 | 10% physical damage (prefix) | Ruby | +1.4% | +0.1% |
| 3 | 10% elemental or lightning damage (prefix) | Any / Emerald | +0.2% | +1.4% |
| 3 | 10% ailment or bleeding magnitude (prefix) | Emerald / Ruby | +1.1 to 1.3% | 0 |
| 3 | 5% area of effect (prefix) | Ruby | 0 | +1.1% |
| 4 | Ailment magnitude with critical hits, bleeding duration or speed, shock, penetration, armour, evasion | | under 1% | under 1% |

- **Best full jewels:** Emerald with attack damage, damage against Rare and Unique, critical damage bonus and attack speed: +6.4% boss, +4.2% clear. Ruby with sword damage, attack damage and critical damage bonus: +4.9%, +4.5%.
- **Same percent, which one:** swords and attack damage tie. Melee is a little behind, because Charged Slash's bolts are projectiles.
- **Not scored:** Empowered Attacks (test 4 in `open-tests.md`), leech, Rage on hit, regeneration. PoB credits "ailments with critical hits" on every bleed, so its +1.6% is really about half that or less.
- **A Sapphire's 6% of damage taken from mana before life** is +6% toughness, but RF is short of mana. Leave it.
- Jewels don't roll life, attributes or plain resistances, and 15% armour or evasion adds under 1% toughness. Defence comes from gear.

## How it was chosen
- **Search:** `plan_search/` (see its README). It measures every passive in reach on the current tree, finds the best connected tree inside the budget, and repeats. Two random starts agreed within about 1%.
- **Weights:** boss 55, clear 45, and 1% toughness counted as 0.75% damage. Damage first and Tougher are the same search with other weights.
- **Order:** best value per point, with four things pinned by hand: Saqawal's pair in M1, the Initiative group in M2, Inspiring Leader in M3. Pinning the Initiative group lifts boss damage at M2 from +45% to +67% for the same clear and toughness.

| Left out | Why |
|---|---|
| Wasting (51213) | +7.4% boss and +4.5% clear, but 10 points away |
| Prolonged Assault (19442) in SET 1 | +2.3% boss for 5 points. It's in SET 2, for packs |
| Flash Storm, Lightning Rod | About 7% more clear, for 19% less boss damage and 10% less toughness (`decisions.md`). |

## Not verified
- Whether set 3's flask passives count behind the shield.
- Milestone levels depend on when quest points arrive.
- **The cap of 30 per set.** PoB warns that SET 1 and SET 2 are one over, because it adds the free mastery to that count, though its point total treats the mastery as free. The level 73 save holds 30 in each set plus the mastery, so the game allows it.
- The level 90 gear is an assumption: +560 life, about 800 armour and evasion, better swords. Re-run the search when real gear changes a lot.
- Consideration and the Karui choice aren't in PoB's tree export. Pick them by hand in the planner.
