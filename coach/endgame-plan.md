# Mithrilborne endgame plan (level 90 target)

Built 2026-12-21 from the level 47 save (11:08 AM headless refresh). This is a working plan, not a fixed one: re-run the search when the gear, the patch or the goals change, and adjust the path as results come in.

- **Data:** `coach/endgame-plan.json`. Every planned node with its set, milestone and note, plus the ascendancy and the gems.
- **In-game build file:** `python build_file.py coach/endgame-plan.json "<BuildPlanner>/Mithrilborne - Exiles Advisor.build"`.
- **PoB plan:** add `--pob .advisor/planner/Builds/Live/Mithrilborne.xml .advisor/planner/Builds/Mithrilborne-endgame.xml`. That gives one tree per milestone, after the save's own tree.

The goals still hold (see `coach/goals.md`): dual-wield swords as the identity, set II for lightning clear, set III for the crossbow.

## Point budget
- **Level 90 gives 114 passive points:** 89 from levels, 24 from quests, and 1 from the ascendancy's Passive Points node.
- **Each weapon set caps at 30 nodes:** 24 weapon set points from quests, plus Manifold Master's 6. A set point buys one node in every set, so you only pay for the biggest set. PoB counts it the same way (`Modules/Build.lua`, `maxWeaponSets` and `weaponSetPointsShared`).
- **Target:** 84 global, set I 30, set II 30, set III 18. Set III is smaller than the other two, so all of its nodes are free.
- **At level 47:** global 44, set I 16, set II 16, set III 3, for 60 points used. That leaves 54 points to spend, plus 15 free set III slots.

Milestone levels assume the 11 remaining quest points arrive by about level 65. Each milestone adds to the one before.

| Milestone | Points from now | About level |
|---|---|---|
| M1 | 13 | 55 |
| M2 | 29 | 65 |
| M3 | 39 | 75 |
| M4 | 54 | 90 |

## How the tree was chosen
- **Engine:** PoB-PoE2 v0.26.0, headless, on the level 47 save with the gear as it is.
- **Settings:** character level 90, a level 83 boss, the −60% endgame resistance penalty, and enemy Bleeding on. A custom mod caps your elemental resistances, as endgame gear will.
- **Search:** greedy value per point. Each step added the notable (or 1-point node) with the best gain per point, including the path to it. All three main skills were measured in their own sets: Sword Slash and Bloodied Blade in set I, Charged Slash in set II.
- **Scores:**
  - Global nodes: 45% boss damage (Sword Slash 80%, Bloodied Blade 20%), 30% clear (Charged Slash hit) and 25% EHP.
  - Set I: boss damage. Set II: clear.
  - Defence: a separate EHP-only search, trimmed to the picks that hold up without conditions.
- **Ordering:** the milestones put the best value per point first, under the rule that every node connects to what is already taken.

## The tree, by milestone
Node ids are PoB/tree ids. Notables are bold. "via" lists the path nodes before the notable.

### M1: next 13 points, about level 55
- **Global** (9 nodes):
  - Bleeding Damage (21721), Attack Damage against Bleeding Enemies (55066 and 19796). These are the three bleeding-enemy nodes, now global. They were never taken in set I.
  - **Saqawal's Hide** (35743) via 59281 → 14394.
  - Attack Damage (19223); Dual Wielding Damage (65424 and 63267).
- **Set III (crossbow)** (3 nodes, free): **Grenadier** (58714) via 36169 → 48429.

### M2: about level 65
- **Global** (17 nodes):
  - **Unexpected Finesse** (31189) via 56978 → 64665 → 51847 → 33974.
  - Attack Speed (97 and 52442).
  - **Flash Storm** (12337) via 21274 → 39298 → 38814 → 17118 → 62510 → 56818 → 51336 → 53965.
  - Lightning Penetration (5295).
- **Set I (bosses)** (3 nodes): **Passthrough Rounds** (56016) via 12465 → 30040. It's the +20% physical that matters here; the pierce never comes up.
- **Set II (packs)** (3 nodes): Electrocute Buildup (4046 and 29402); 5961, the first node toward Lightning Rod.
- **Set III (crossbow)** (12 nodes, free): **Volatile Grenades** (17882) via 18115 → 48856, once the global node 21274 connects it; **Trained Turrets** (57785) via 23153 → 23996; **Specialised Shots** (14602) via 54985; **Demolitionist** (38570) via 23373 → 23428 → 47623.

### M3: about level 75
- **Global** (5 nodes): Attack Speed (14254); **Gem Enthusiast** (32976) via 364 → 6287 → 14428. Its 5% life needs at least 10 red supports socketed, which the gem plan below has.
- **Set I (bosses)** (5 nodes): Attack Speed (63445); toward **Swift Flight**: 51048 → 43843 → 17417 → 3652.
- **Set II (packs)** (5 nodes): **Lightning Rod** (44566) via 11315 → 48846; Elemental Attack Damage (8697 and 30905).

### M4: about level 90
- **Global** (9 nodes): **Jewel Socket** (59740) via 19129 → 9290; Strength (34202); **Prolonged Assault** (19442) via 14340 → 26786 → 30820 → 25170.
- **Set I (bosses)** (6 nodes): **Swift Flight** (56714); Attack Speed (49231); **Blurred Motion** (42177) via 5049 → 11153; Critical Hit Damage (33946).
- **Set II (packs)** (6 nodes): Lightning Damage (54675); **Bond of the Wolf** (5191) via 34201 → 20952 → 28142 → 46961. It's the attack speed that matters; you have no companions.

**Dependency to keep:** set II's Lightning Rod line (5961, 54675) connects through the global Lightning Penetration node (5295). Don't refund 5295 while set II uses that line.

## What the tree is worth (PoB, level 47 gear, tree changes only)
| Milestone | Sword Slash | Bloodied Blade | Charged Slash hit (set II) | EHP | Life |
|---|---|---|---|---|---|
| M1 | +20% | +23% | +20% | +7% | 1,367 |
| M2 | +52% | +63% | +120% | +7% | 1,367 |
| M3 | +65% | +77% | +157% | +13% | 1,442 |
| M4 | +94% | +112% | +198% | +14% | 1,458 |

- **Defence is thin on the tree.** The PoE2 tree has little % life, so most survival has to come from gear: life, resistances, armour and evasion. The tree's defence is Saqawal's Hide, Gem Enthusiast, Karui Artefacts (+200 life) and the jewel socket.
- **Inspiring Leader isn't in the plan.** It gives +25% to all elemental resistances while a banner is up, 6 points away via 4661, toward jewel socket 20785. The search capped resistances, so it couldn't see that value. If gear can't cap your resistances, take it before Prolonged Assault.
- **Rejected:**
  - Lightning Rod as a global node. It's worth more in set II, where it went.
  - Perfectly Placed Knife: about 0.9% per point.
  - Careful Consideration: its evasion only counts if you haven't been hit recently.
  - Ramako's Solstice: 7 points for 8% attack speed while a totem is up. The Onslaught it grants is probably for allies only.
  - The Rage cluster: earlier verdict, about +11% for 8 points.

## Ascendancy: the last 4 points
Taken (level 47): start, Formative Years (Pit Fighter), Armour and Evasion, Passive Points, Manifold Master. The free masteries are Conviction in set I and Ruin in set II.

| When | Node | Why |
|---|---|---|
| Now, free | **Set III mastery: Pinpoint** (49122) | +20% cooldown recovery. Mortar Cannon and the grenade both run on cooldowns. Unverified: whether the totem keeps it after you swap back. |
| 3rd trial | Attack Damage (27144), Traditions of Combat (34566): choose **Karui** | +15% attack damage, then the culture choice |
| 4th trial | **Karui Artefacts** (49874), Attack Speed (42459) | +200 life, attacks gain physical damage from their life cost, mana flasks grant Guard; +4% attack speed |

- **Brinerot is out.** Its Conduit of the Stormy Seas, with Lightning Strikes and The Storm Lord, is the most lightning-themed option, but the skill throws your weapon, and you can't attack with it until you recall it (gamerfuzion's Master at Arms guide; PoB's skill text says "Reusing this Skill recalls your weapon"). That breaks dual wield in the middle of a fight.
- **Defensive Styles** (Restraint, from Rage) costs 30% of Rage's effect, and Rage is part of your damage, so it's not in the plan.
- **Vaal Artefacts** (−30% attribute requirements, a chance to aggravate bleeding) is the alternative culture if attributes get tight.

## Gems and supports (5 supports each at the end)
PoB, level 47 gear, skill gems at 20/20%. Gains are against your current supports.

| Skill | Bound to | Supports, in the order to add them | Gain |
|---|---|---|---|
| Sword Slash (weapon skill) | Weapon (set I use) | Brutality II, Heft, Close Combat II, Chaos Attunement, Culling Strike II | DPS +51%, per use +66% |
| Bloodied Blade | Unbound | Brutality II, Heft, Close Combat II, Chaos Attunement, Open Wound | +69% |
| Charged Slash | Unbound (clear from set II) | Elemental Penetration, Lightning Attunement, Elemental Armament II, Elemental Focus, Volt | hit +75% |
| Blade Conduit | Unbound | Elemental Penetration, Cooldown Recovery II, Elemental Armament II, Lightning Attunement, Close Combat II | hit +57% |
| Parry | Set I | Steadfast I, Brutality I (unchanged, not simmed) | |
| Intimidate | Set I | Raging Cry, Tireless (unchanged) | |
| Rending Dash | Unbound | Brutality II, Cooldown Recovery I (unchanged) | |
| War Banner | All sets | Magnified Area I, Prolonged Duration I (unchanged) | |
| Herald of Thunder | All sets | Elemental Armament I, Lightning Attunement | |
| Herald of Blood | All sets | Magnified Area II, Lightning Attunement | |
| Mortar Cannon + Explosive Grenade | Set III | Explosive Grenade goes inside Mortar Cannon. Sulphite Grenade replaces it when found | |

- **Sword Slash:**
  - Heavy Swing (the Ditzualist borrow) wins at 3 supports, but with 5 sockets Culling Strike II and Chaos Attunement beat it, even per use.
  - Heft and Heavy Swing need about 70 Strength. The M4 tree gives 79 on today's gear.
  - Heft and Close Combat II are tier 5, so they need level 5 or higher uncut supports.
- **Charged Slash:** Elemental Focus adds the most damage, but it stops the skill from inflicting elemental ailments. The readied version never shocks anyway, and Blade Conduit stays the Shock source. If reach matters more than damage, swap it for Chain I (hit −34%). Gem quality still adds +0.1 chains per 1%.
- **Blade Conduit:** no Elemental Focus, because it's the Shock source for Herald of Thunder.
- **Excluded from the search** because PoB overrates them:
  - Hourglass: it puts a long cooldown on the filler.
  - Ambrosia: PoB assumes full flasks.
  - Overabundance, Deliberation and Perfection: conditional.
- **Open Wound** is in Bloodied Blade's fifth socket because it debuffs bleeding enemies (an earlier hand estimate was +5% over the 10 seconds after a parry). PoB doesn't model it.

## Jewels
- **Sockets:** 2491 is already taken, and 59740 comes at M4 via Coagulation.
- **Mods to look for:** attack damage, dual wield or sword damage, attack speed, and physical or lightning damage. Take resistances or attributes if gear leaves a gap. **Unverified:** which jewel bases and mods exist in 1.0. Check the trade site before buying.

## Rotation
Full detail and rules: `coach/weapon-sets.md`.
- **Boss (set I):** Blade Conduit → Parry → Intimidate → Bloodied Blade → Sword Slash, then loop Bloodied Blade into Sword Slash. Place Mortar Cannon from set III while walking in, before the fight.
- **Packs (set II):** Rending Dash → Blade Conduit → Bloodied Blade (Ready Stance) → Charged Slash.

## Known gap: Initiative was scored without Ready Stance
The search didn't switch on PoB's "Are you Readied?" or "Used a Skill from Ready Stance Recently?" settings, so **Initiative** (23227) and the three nodes before it looked worthless. Both sword sets fight from Ready Stance. The app's boss sim does count it. On the M4 tree without Prolonged Assault (level 47 gear, 2026-12-21):

| Added to that tree | Points | Boss damage | Per point |
|---|---|---|---|
| Prolonged Assault | 5 | +5.4% | 1.1% |
| **Initiative** (15182 → 54818 → 2864 → 39564 → 62039 → 3516 → 23227) | 7 | **+10.1%** | 1.4% |

So the next revision should put Initiative ahead of Prolonged Assault and find 2 more points for it. The tree above hasn't been changed yet.

## Not verified
- The milestone levels depend on when the quest points arrive.
- The value of set III nodes depends on whether the totem keeps them after a swap: the Cluster Bombs count test. If it doesn't, set III's free nodes are worth nothing, but they still cost nothing.
- The search ran on level 47 gear. Better weapons scale flat damage and percentages differently, so re-run the search at each milestone. The scripts are in `plan_search/` (see its README).
- Gem Enthusiast's 5% life needs 10 red supports socketed. Count them in game.
- Pinpoint on set III and the Karui culture choice aren't in PoB's tree export, so pick them by hand in the planner.
