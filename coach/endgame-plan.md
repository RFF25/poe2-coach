# Mithrilborne endgame plan: Balanced (level 90 target)

RF chose Balanced over Damage first and Tougher on 2026-12-21. Built from the level 47 save of 12:46 and re-measured on the level 48 save of 13:14, which has the same passives. Adjust the path as results come in.

- **Data:** `coach/endgame-plan.json`. Every node with its set, milestone and note, plus the ascendancy, gems and Path of Building (PoB) notes.
- **To write the in-game file and the PoB plan:** see `tools.md`.
- **Progress:** `python now.py` lists what is missing from the next milestone.

How to play it is in `build.md`. The goals are in `goals.md`. Swords do the core damage, all three sets are used, and the elemental part is the lightning on Charged Slash, Blade Conduit and the Heralds. The tree itself no longer invests much in lightning; what that costs is in `decisions.md`.

## Know these first
- **About half the boss gain rests on one unchecked thing: does Blood Stance count as Ready Stance?** An online database says yes. If it doesn't, the boss gain at level 90 is **+67% instead of +142%**. Clear and toughness don't change. The in-game test is number 13 in `open-tests.md`. **Run it before M2.**
- **Bloodied Blade's mana cost has no fix yet**: about 154 of 500 mana at level 90.
- **The biggest physical hit RF survives barely moves**: +4% in set 1 at M4. Passives here add armour, evasion and resistances. Life has to come from gear.
- **Set 3 is the shield for now** (RF, 2026-12-21), and still open to better ideas. See "Set 3" in `build.md`.

## What the tree is worth
Against the passives RF has now. Level 90, a level 83 boss, fair level 90 gear and the planned supports (all assumed). Boss is the fight sim, clear is set 2 on packs, toughness is the average of the four biggest hits and the hit pool, half with resistances short of the cap and half with better gear.

| Milestone | Points from now | About level | Boss | Clear | Toughness |
|---|---|---|---|---|---|
| M1 | 16 | 60 | +25% | +18% | +13% |
| M2 | 30 | 65 | +73% | +43% | +14% |
| M3 | 39 | 75 | +88% | +52% | +32% |
| **M4** | 55 | 90 | **+142%** | **+88%** | **+36%** |
| Old plan at M4 | 54 | 90 | +67% | +89% | +13% |

M1 and M2 were re-measured on 2026-12-22 (level 55 save) after the reorder below. The order before it scored +20% / +18% / +11% and +73% / +43% / +16% the same way. On today's gear, set 2's toughness is +30% at M1 (was +10%) and +37% at M2 (was +28%).

On the 12:46 save, before a gear change added lightning resistance, M4 toughness read +40% and the old plan's +15%.

At M4, in set 1: biggest physical hit 2,089 to 2,178, fire 3,661 to 5,078, lightning 4,489 to 7,901, hit pool 3,831 to 5,547. In set 2 the hit pool is 7,517.

## Points
- **Level 90 gives 114 points:** 89 from levels, 24 from quests, 1 from the ascendancy. The plan uses all of them: 84 GLOBAL plus 30 set points.
- **Each set caps at 30:** 24 from quests plus Manifold Master's 6. One set point buys a node in every set, so only the biggest set costs anything.
- **Taken at level 48:** GLOBAL 43, SET 1 16, SET 2 16, SET 3 12. The refunds in this plan are set 3's 12 old grenade passives and the four on loan to set 2 (see M1). Letting the search refund anything gained under 1%.

## The tree, by milestone
Take them in this order; each one connects when its turn comes. Notables are bold.

### M1: about level 60
- **GLOBAL** (10): Armour and Evasion 59281, Armour and Evasion 1221, **Saqawal's Hide** 35743, **Saqawal's Talon** 62237, Bleeding Damage 21721, Attack Damage against Bleeding Enemies 55066 and 19796, Attribute 64471, Dual Wielding Damage 63267, Attack Damage 19223.
- **SET 1** (6): **Bleeding Out** 18308 (needs the bleeding nodes above), Attribute 51048, Critical Hit Damage 33946, Critical Hit Damage against Bleeding Enemies 57227, Non-Damaging Ailment Effect 23259, **Tainted Strike** 22864.
- **SET 2** (2, free alongside set 1's): Electrocute Buildup 4046 and 29402. Both are lightning damage for a Duelist.
- **SET 2, on loan until M3** (4, free alongside set 1's): Attribute 28175, Banner Glory Gained 48026, Banner Area 20842, **Inspiring Leader** 4661. They hang on GLOBAL 64471.
- **SET 3** (18, free alongside): Attribute 28370 and 7628, Life Regeneration on Low Life 23650 and 13562, **Desperate Times** 56616; Life Regeneration 11916, **Hard to Kill** 50609; Armour and Evasion 24009 and 34433, **Defiance** 32354; Attribute 41646 and 48670, Life Regeneration 11329 and 48035, **Hale Heart** 15374; Attribute 51299, Flask Duration 7922, Life Flask Recovery 45962. The first 4 need no refund.

Saqawal's pair comes first because defence is the weak side. By damage per point it would come last.

**Why set 2 borrows Inspiring Leader** (2026-12-22). RF ran out of set 2 passives at level 55: the rest of set 2's plan hung on GLOBAL 56978, which came near the end of M2. Every set 2 route within five points was scored on that save. This one gives **+22% toughness in set 2**, with War Banner up 60% of the time, against +5% toughness and +2% clear for the first five points of the planned line. It fades as gear caps resistances, so check them at M3. Blade Capacitor 21816 does nothing here: it needs five Buried Blades, and none of RF's skills make them.

### M2: about level 65
**Run test 13 first.** If Blood Stance doesn't count, take 56978 and M3's GLOBAL nodes now, and SET 1's M4 nodes in place of Slicing Stance. Then revisit the Initiative group with the coach.
- **GLOBAL** (9): Attribute 15182, then 56978 (it opens set 2's line), 54818 and 2864, Readied Stance Damage and Critical Damage 39564, Readied Stance Damage 62039, **Deadly Flourish** 49618, Readied Stance Damage 3516, **Initiative** 23227.
- **SET 1** (5): Bleeding Damage 65322, 58718 and 35015, **Slicing Stance** 33216, Physical Damage 33613.
- **SET 2** (5): Attribute 21274, Deflection 24963 and 32555, **Brinerot Ferocity** 9535, Deflection 42169.
- **SET 3** (8, free): Life Flask Recovery 48589, **Heavy Drinker** 15617; Armour applies to Elemental Damage 61657, 17750 and 658; Armour and Evasion 36170, **Backup Plan** 53853, Armour and Evasion 14394.

### M3: about level 75
- **First, end the loan:** refund 28175, 48026, 20842 and 4661 from SET 2. Inspiring Leader comes back below as GLOBAL. If gear has capped elemental resistances, skip it.
- **SET 2** (4, paid for by that refund): **Redblade Discipline** 61309, Armour and Evasion 1019 and 45037, **Insulated Treads** 9736.
- **GLOBAL** (9): Readied Stance Damage 7094, Bleeding Damage 48811, **Champion of Theopolis** 23537, Bleeding Damage 38971, Readied Stance Damage 40318, **Master of the Arena** 55483, **Jewel Socket** 20785, **Inspiring Leader** 4661, Readied Stance Damage 16234.

Inspiring Leader gives +25% to all elemental resistances while War Banner stands; the numbers assume 60% of a fight. Master of the Arena is only the way to the jewel socket: it needs Sand Stance, which the build never enters.

### M4: about level 90
- **GLOBAL** (13): Readied Stance Damage 51422, Attack Damage and Accuracy 64665, 51847 and 33974, **Unexpected Finesse** 31189, Dual Wielding Damage 65424, Melee Damage 53996, **Champion of Sarn** 43370 (only a way through), Readied Stance Damage 21507, Attack Speed 97, 14254 and 52442, Critical Damage while Readied 38663.
- **SET 1** (3): Fire Damage 52746, **Smoke Inhalation** 54148 (for the longer bleed), Bleeding Duration 62194.
- **SET 2** (3): Armour and Evasion 21438, **Strong Chin** 10998, **Path of the Renegade** 51850.
- **SET 3** (4, free): **Knight of Tarcus** 1861, Armour applies to Elemental Damage 65324, **Knight of Izaro** 9863, Armour and Evasion 49280.

**Why Smoke Inhalation** (RF asked, 2026-12-21). Nothing here ignites. It's taken for its second line, 15% longer damaging ailments, and bleeding is one: the big bleed goes from 8.3 to 9.3 seconds. The Fire Damage node before it is worth nothing and is the only way in. Together the two are +3% boss damage, and all three SET 1 points here are +4% (level 51 save, sim, 20-second fight). Every other 1 to 3 point route within reach was scored. The only equal one is **the crit route**, Attribute 14340, Critical Damage 26319, Critical Hit Damage 30990: also +4%, and better in the opening burst (+4% against +2%). That's a tie, so choose between them with the gear RF has when these points come up.

### Links to keep
- SET 2's whole defence line hangs on GLOBAL 56978 and SET 2 21274. Don't refund either.
- SET 1's Bleeding Out hangs on the GLOBAL bleeding-enemy nodes.
- The whole Initiative group, and 38663, hangs on GLOBAL 2864.

## Attributes
The seven attribute nodes each give 5 of one attribute. Pick what the gems are short of at the time. The final supports need about 80 Strength, 80 Dexterity and 40 Intelligence. On the level 48 gear RF has 104, 79 and 28, so today that means one Dexterity, then three Intelligence. **It leans on leveling gear** (Apocalypse Grip and Viper Idol), so check again after each gear change. A SET 1 or SET 2 attribute only counts in that set.

## Ascendancy: the last 4 points
Taken: start, Formative Years (Pit Fighter), Armour and Evasion, Passive Points, Manifold Master, with Conviction in set 1 and Ruin in set 2.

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
Unchanged from the first plan, and RF has no open skill slot, so nothing here adds a skill. PoB, level 47 gear, skill gems at 20/20%. Gains are against the level 47 supports.

**Not solved: mana.** With these supports and a level 19 gem, Bloodied Blade costs about 154 of 500 mana. The damage numbers in this plan ignore that. It has to come from gear, flasks or cheaper supports.

| Skill | Bound to | Supports, in the order to add them | Gain |
|---|---|---|---|
| Sword Slash (weapon skill) | Weapon (set 1 use) | Brutality II, Heft, Close Combat II, Chaos Attunement, Culling Strike II | DPS +51%, per use +66% |
| Bloodied Blade | Unbound | Brutality II, Heft, Close Combat II, Chaos Attunement, Open Wound | +69% |
| Charged Slash | Unbound (clear from set 2) | Elemental Penetration, Lightning Attunement, Elemental Armament II, Elemental Focus, Volt | hit +75% |
| Blade Conduit | Unbound | Elemental Penetration, Cooldown Recovery II, Elemental Armament II, Lightning Attunement, Close Combat II | hit +57% |
| Parry | Set 1 | Steadfast I, Brutality I (unchanged, not simmed) | |
| Intimidate | Set 1 | Raging Cry, Tireless (unchanged) | |
| Rending Dash | Unbound | Brutality II, Cooldown Recovery I (unchanged) | |
| War Banner | All sets | Magnified Area I, Prolonged Duration I (unchanged) | |
| Herald of Thunder | All sets | Elemental Armament I, Lightning Attunement | |
| Herald of Blood | All sets | Magnified Area II, Lightning Attunement | |

- **Sword Slash:**
  - Heavy Swing (the Ditzualist borrow) wins at 3 supports, but with 5 sockets Culling Strike II and Chaos Attunement beat it, even per use.
  - All the supports together need about 80 Strength, 80 Dexterity and 40 Intelligence (PoB). See "Attributes" below.
  - Heft and Close Combat II are tier 5, so they need level 5 or higher uncut supports.
- **Charged Slash:** Elemental Focus adds the most damage, but it stops the skill from inflicting elemental ailments. The readied version never shocks anyway, and Blade Conduit stays the Shock source. If reach matters more than damage, swap it for Chain I (hit −34%). Gem quality still adds +0.1 chains per 1%.
- **Blade Conduit:** no Elemental Focus, because it's the Shock source for Herald of Thunder.
- **Excluded from the search** because PoB overrates them:
  - Hourglass: it puts a long cooldown on the filler.
  - Ambrosia: PoB assumes full flasks.
  - Overabundance, Deliberation and Perfection: conditional.
- **Open Wound** is in Bloodied Blade's fifth socket because it debuffs bleeding enemies (an earlier hand estimate was +5% over the 10 seconds after a parry). PoB doesn't model it.

## Jewels
Sockets: 2491 is taken; 20785 comes at M3. Mods that roll on Rubies and Emeralds, from PoB's data, measured on the M4 tree with a middling roll:

| Mod | Base | Boss | Clear |
|---|---|---|---|
| 15% critical damage bonus | Ruby or Emerald | +2.1% | +0.9% |
| 10% bleeding magnitude | Ruby | +1.9% | 0 |
| 10% sword damage, or 10% attack damage | Ruby | +1.4% | +1.5% |
| 7% bleeding duration | Ruby | +1.3% | 0 |
| 3% attack speed | Emerald | +0.8% | +1.9% |
| 10% lightning damage | Emerald | +0.1% | +1.3% |

- **Look for a Ruby** with sword or attack damage, bleeding magnitude, critical damage and bleeding duration: about +7% boss damage.
- Jewels don't roll life, attributes or plain resistances, and 15% armour or evasion adds under 1% toughness. Defence comes from gear.

## How it was chosen
- **Search:** `plan_search/` (see its README). It measures every passive in reach on the current tree, finds the best connected tree inside the budget, and repeats. Two random starts agreed within about 1%.
- **Weights:** boss 55, clear 45, and 1% toughness counted as 0.75% damage. Damage first and Tougher are the same search with other weights.
- **Order:** best value per point, with four things pinned by hand: Saqawal's pair in M1, the Initiative group and 56978 in M2, Inspiring Leader in M3. Pinning the Initiative group lifts boss damage at M2 from +45% to +67% for the same clear and toughness.

| Left out | Why |
|---|---|
| Wasting (51213) | +7.4% boss and +4.5% clear, but 10 points away |
| Prolonged Assault (19442) | +2.3% boss for 5 points |
| Flash Storm, Lightning Rod | About 7% more clear, for 19% less boss damage and 10% less toughness (`decisions.md`). If test 13 fails they come back into play |

## Not verified
- Test 13 in `open-tests.md`: Ready Stance. And whether set 3's flask passives count behind the shield.
- Milestone levels depend on when quest points arrive.
- **The cap of 30 per set.** PoB warns that SET 1 and SET 2 are one over, because it adds the free mastery to that count, though its point total treats the mastery as free. If the game does stop at 29, leave out Bleeding Duration 62194 (SET 1) and Path of the Renegade 51850 (SET 2), and spend the point on GLOBAL.
- The level 90 gear is an assumption: +560 life, about 800 armour and evasion, better swords. Re-run the search when real gear changes a lot.
- Consideration and the Karui choice aren't in PoB's tree export. Pick them by hand in the planner.
