# Weapon sets for Mithrilborne (Master at Arms)

Exact text comes from PoB-PoE2 v0.26.0 data (`src/TreeData/1_0/tree.lua`, `src/Data/Gems.lua`). Lines marked **unverified** are reasoning that still needs an in-game check or a Combat lab test.

## How the mechanics work
- **Skills are bound to sets.** In each skill gem's details, tick set I, II or III. Using a skill bound to another set swaps to that set automatically, so you rarely press the swap key yourself.
- **Weapon-set passives** are nodes allocated to one set only. They work only while that set is held. Each set has its own pool (poe2db: "dedicated Passive Skill Points that can be allocated differently in each Weapon Set"). Filling set I's pool costs set II nothing.
- **One weapon can be locked to more than one set** in 1.0 (conquestcapped's 1.0 passive-tree guide: "Lock your weapon to both sets in the inventory and you keep two passive trees with the same weapon"). Early Access did not allow it. **Unverified in game:** check that set III can share as well.
- Each weapon-set point buys one node in each set. Those nodes only work while their set is active. You still need an unspent passive point to allocate one.
- **Manifold Master** (taken): "Gain an additional Weapon Set. Select 1 free Weapon Mastery for each Weapon Set. Martial Weapons have 20% reduced Attribute Requirements. 6 Passive Skill Points become Weapon Set Skill Points."
- **The Weapon Masteries** are free, one per set, and active only on that set. The ones that matter here:
  - Determination: Intimidate enemies in your Presence on kill. Parried Debuff lasts +1 second. Strikes are Vampirically Boosted once every 6 seconds.
  - Conviction: Physical Hits are Lucky. Final Strikes can be performed twice in succession. 20% of Blood Loss is Leeched as Life on Killing Blow.
  - Ruin: Strikes deal Splash Damage. Generate 1 Glory on kill. Warcries Empower an additional Attack.
  - Bombardment: Repeatable Attacks get a 20% chance to Repeat again. Projectiles have 50% additional chance to Chain. +1 Poison.
  - Pinpoint: 20% increased Cooldown Recovery Rate. 20% more Ignite duration. 20% less Movement Speed Penalty from using Skills while moving.
  - Malice and Consideration fit this build less.
- **Unverified across a swap:** whether Ready or Blood Stance and charges survive it, and how long the swap takes. Until tested, keep each combo chain inside one set.

## Core split (decided 2026-12-20, from the level 30 save)
RF's layout: **set I** is dual wield for bosses and single targets, and **Parry lives only here**. **Set II** is dual wield for area damage and clearing. **Set III** is a ranged buff and debuff niche, to be decided later. The same swords are locked to sets I and II.

### Masteries
- Set I: **Conviction** (already taken). Physical Hits are Lucky, which suits a physical bleed boss set. Final Strikes can be performed twice. The tree already stretches Parried by +40%, so Determination's +1s matters less. Test Conviction against Determination in Combat lab before changing.
- Set II: **Ruin**. Strikes deal Splash Damage, and warcries Empower an additional Attack.

### Skills and supports
Checked with the app's fight sim on the level 30 save: boss level 30, 20-second fight opening with a parry. Damage per use: Sword Slash 282, Bloodied Blade 270, Charged Slash 249, Perforate 162, Rending Dash 147.

| Bound to | Skill | Supports | Sim verdict |
|---|---|---|---|
| I only | Parry | Steadfast I, Prolonged Duration I | Opens the fight |
| I only | Arcane Parry | drop Brutality I | Buff, not scored |
| I only | Bloodied Blade | Rapid Attacks I, Rage I | **The Parried spender.** +10.6% when added to the loop |
| Both | Sword Slash | Rapid Attacks I, Elemental Armament I | Filler in both sets, used from Ready or Blood Stance |
| Both | Charged Slash | Lightning Attunement, Elemental Armament II | Applies Shock before the parry |
| Both | Rending Dash, Intimidate, War Banner | unchanged | Intimidate +7.3%, Rending Dash +3.8% |
| Drop | Perforate | | **−2.4% when added.** 162 per use against Sword Slash's 282 at the same speed |
| Don't add | Engage | | **−24%** against Bloodied Blade as the Parried spender |

Boss order: Charged Slash until the boss is Shocked (usually 1) → Intimidate → Parry the boss's swing → Bloodied Blade (consumes Parried, enters Blood Stance) → Sword Slash from Blood Stance. Loop: hold Bloodied Blade into Ready Stance → Sword Slash from Ready Stance, and weave in Intimidate on cooldown. Don't refresh Shock with Charged Slash inside the loop. Even with a guaranteed Shock, it costs 1.5 to 4.5% over 20 seconds because it breaks the Ready Stance rhythm. Re-apply it only in downtime. One Shocking Charged Slash before the parry is worth +16% over the first 6 seconds. (PoB rates Charged Slash at an 18.6% Shock chance per use against a level 30 boss. In play it has Shocked in one hit.) Shock and Intimidate go on before the parry, while you wait for the boss to swing. In the sim, casting Intimidate after the parry costs 25% of the first 6 seconds' damage, because its 0.8s cast eats the 2.8s Parried window. Cast after the Charged Slashes, its empowered shockwaves (not modelled) land on Bloodied Blade and Sword Slash while the boss takes Parried's +50% attack damage.

### Passives (sim-ranked 2026-12-20, level 30 save)
Method: the app's fight sim adds each reachable branch, up to 8 points away, to the level 30 save and scores the boss fight with the current rotation. Gains are boss damage over 20 seconds. Set II branches can't be scored this way, because the sim doesn't model clear, so they are ranked by reasoning.

**What the sim overturned:** Volatile Catalyst (~+1% for 2 points), Bleeding Out (+0.9% for 4) and Electrocuting Exposure (+1% for 4) are poor buys. Generic attack damage and the Rare/Unique cluster are far better. One caveat: the sim opens with a single parry. Repeated parries in a real fight would make Parried magnitude worth more, but not enough to change the order. The app's passive search also holds Parried fixed, so Parried nodes always score zero there. That's a known gap.

**Strength nodes:** keep all 8. You have 72 Strength against 45 required, so 27 is spare. But 7 of the 8 are path nodes to the branches below, and the 8th (the tip) is where both set branches start.

**Audit of existing global nodes (the only candidates to move):**
- Adrenaline Rush: clear only. Move it to set II now (see above).
- Full Counter and Parry Debuff Duration: Parry is set I only, so these only work in set I. Moving them frees 2 global points (~+7% via 1-point nodes), but it costs 2 set I points, and Giantslayer's last two nodes are worth ~14%. Move them only once set I has points beyond the Giantslayer branch.
- Cross Strike shows 0% in the sim only because the sim assumes every hit lands. Its accuracy and movement speed help both sets, so keep it global.
- Remorseless, Heavy Weaponry, Ricochet, Blade Flurry, Coated Arms, and the dual-wield, one-handed, melee and attack nodes help both sword sets. Keep them global.

**Full Counter, for now:** keep it global. Cutting Parried duration by 40% costs about 5% damage. Moving it into set I would spend set I points better used on Giantslayer.

**Shared trunk, global:** the +5 Strength node (2847) after the chain's tip starts both set branches. Take it globally, so neither set pays for it twice.

**Set I pool (boss), in order: the Giantslayer branch, 6 points, +25% boss damage**
From the trunk node: Attribute (55802) → Attribute (58814) → Attack Damage (+16% vs Rare/Unique) → Attack Damage (+16% vs Rare/Unique) → Attack Speed (+4% while a Rare/Unique is in your Presence) → **Giantslayer** (+30% damage with Hits against Rare/Unique).
Every node here only works on rares and uniques, which makes it the ideal set I material.
After that: the second Attack Speed (Rare/Unique) node (+19.7% at 7 points in total), then the Ready Stance cluster to **Initiative** (+14.7% for 7).

**Set II pool (clear), in order**
1. From the trunk node: Attribute (54099) → Attack Area ×3 (+6% each) → **Authority** (+15% attack area, +10% cooldown recovery). 5 points. With Ruin's splash, area is what clears.
2. **Adrenaline Rush**, refunded from global and retaken here (8% attack speed and 4% movement speed on kill). It's worth 0% on bosses in the sim, so it's a set II node. This frees 1 global point, worth +3.7% via a 1-point node. It's a removable leaf.
3. Lightning Damage (+12%, 1 point, next to your Strength chain).
4. Later: Lightning ×3 → Shock Chance → **Spreading Shocks** (Shock spreads to nearby enemies), for the elemental side.

**Global points, next ~12 levels, in order**
1. The trunk node (2847). 1 point.
2. Four 1-point nodes next to your tree: Attack Damage, Melee Damage and Dual Wielding Damage ×2. **+3.7% each.**
3. Attribute → Attack Damage and Accuracy ×3 → **Unexpected Finesse** (+20% attack damage). 5 points, **+16%**.
4. Armour and Evasion ×2 → **Saqawal's Hide** (+7% Lightning Resistance in total). 3 points. Take it sooner if resistances run short.
5. Then **Prolonged Assault** (5 points, +11.5%).

### Level 32 update: where sets I and II go next (2026-12-20)
**How set points are paid for.** Each passive point spent as a weapon set point buys one node in set I *and* one in set II. You pay for the bigger set, and the smaller set's spare slots are free. PoB counts it the same way (`Build.lua`, `EstimatePlayerProgress`). At level 32, set I has 4 nodes and set II has 2 (plus each set's free mastery), so **set II has 2 free slots right now**. The cap on set points comes from quest books plus Manifold Master's 6. Check the in-game counter before going past ~10.

**Rule that follows:** a node that only one set uses belongs in that set, not in the global tree. Re-taking it there costs no extra points (refund 1 global, spend 1 set point), and it gives the other set one more free slot. A node both sets use stays global, because putting it in each set would spend two set slots.

**The bottom Strength trunk (2847 → 55802 → 58814).** Today only set I uses it, to reach Giantslayer. The other Strength nodes (21755, 48635, 49657, 52125, 54282, 56608, 58109, 63526) are paths for the global tree, so keep those.
- **Keep 2847 global.** Set II's Authority branch starts from it.
- **Move 55802 and 58814 into set I** (refund them globally, re-take them as set I nodes). It costs no points, and set II gets 2 more free slots, 4 in total. In game you may have to unallocate the four set I nodes beyond them first, then re-take everything in set I. At level 32 that only costs a little gold.

**Set II (clear), in order**
1. Now, with the 4 free slots: Attribute (54099) → Attack Area ×3 (36522, 9737, 24813), for +18% attack area. With Ruin, splash area is what clears packs.
2. The next point you spend on a set node: **Authority** (20397) in set II, for +15% area and 10% cooldown recovery, and Attack Damage vs Rare/Unique (52354, +16%) in set I.
3. Then the lightning side, for the elemental goal: 55802 and 58814 again (as set II nodes) → Lightning ×2 → Lightning Penetration → **Flash Storm** (+30% shock chance, 15% lightning penetration). That's 6 set II slots, paid for as set I grows.
4. Later: **Spreading Shocks**, 7 points from 58109.

**Set II route, revised after the refund (2026-12-20).** RF moved the Giantslayer trunk into set I. Set II has 6 open slots, and its clear is Bloodied Blade into Charged Slash. From Ready Stance, Charged Slash is a spin that is 75% lightning, plus 5 chaining lightning projectiles. Both the spin and Bloodied Blade are area damage. With 54099 global (also the first step to Daresso), spend the 6 slots as:
- Attack Area (36522) → **Area Damage** (3999, +10% attack area damage) → Attack Area (4577) → **Authority**. This is the same 4 points as the 3× Attack Area route. It gives up 6% area for 10% area damage.
- Then from 3999: Area Damage and Armour Break (37665) → **Crushing Judgement** (+25% attack area damage). 2 points.

Total: +27% attack area, +41% attack area damage, +10% cooldown recovery.

Next for set II:
- The lightning line from 54099 (4784, 54200, 62323: +36% lightning, 3 points), which also hits the projectiles.
- Ripping Blade once the Daresso path reaches 37963.
- Spreading Shocks later.

Skip:
- Shock chance nodes. Charged Slash already has 325% more shock chance.
- Blade Capacitor and Blade Transistor, unless something creates Buried Blades.
- Flash Storm in set II. With 55802 and 58814 now in set I, set II would have to buy both again.

**Next points, one ranked list (level 33 save, 2026-12-20).** Every level gives one passive point. You can spend it globally, or as a weapon set point while you're under the Weapon Set Point maximum (quest books plus Manifold Master's 6). A set point buys one node in set I **and** one in set II (and set III), so it beats a 1-point global node whenever both sets have a decent node to take. Sets I and II are level at 8 points each.
1. Set point: I Attack Damage vs Rare/Unique (52354, +16%) | II Lightning Damage (4784, +12%)
2. Set point: I Attack Speed vs Rare/Unique (41171) | II Lightning Damage (54200, +12%)
3. Set point: I Attack Speed vs Rare/Unique (6596) | II Lightning Damage (62323, +12%)
4. to 7. Global 1-point nodes: Attack Damage (19223), Melee Damage (53996), Dual Wielding Damage (65424, then 63267). +3.7% each, both sword sets.
8. Set point: I Cull the Hordes (36341, from 41171) | II Area Damage (59480, +10%). Cull the Hordes raises the culling threshold. **Rending Dash culls**, so it's the source. Culling Strike culls Rare enemies at 10% life and Unique ones at 5% (PoB `Misc.lua`), and Cull the Hordes raises that to 14% and 7%. It counts only when Rending Dash fires from set I, so leave Rending Dash unbound (in both sets). Habit: Rending Dash a boss or rare when the game highlights it as cullable.
9. to 15. Global: the Daresso path (8493 → … → Spirit of Daresso, 7 points).
16. Set point: II Ripping Blade (59263, now next to 37963). Revisit set I's pick then: Initiative or Grandstanding.
Then Unexpected Finesse, then Prolonged Assault.

When the set point counter is full, skip the set lines and carry on with the global ones.

**Settled: "Attack Area Damage" does reach Charged Slash (2026-12-21).** RF's in-game check: Charged Slash's tooltip damage is 256 bound to set I and 290 bound to set II (+13%). The only unconditional damage set II adds is the +41% attack area damage. Set I's Conviction (Lucky physical) applies only to the quarter of the damage still physical, so the gain fits area damage applying. The passive alt tooltip just doesn't list it, and it lists no skills at all for area size nodes.

**Charged Slash's damage split.** Measured in PoB on the level 33 save, per hit on one target: Ready Stance spin 200 (75% lightning), each projectile 97 (100% lightning; 5 projectiles that chain 3 times), plain slash 175. Bloodied Blade hits for 61 and 69 per part, so Charged Slash carries set II's clear.
- **Tight pack, everything inside the spin:** the spin does about two thirds of the damage.
- **Spread pack:** the projectiles reach further and do about 60%.
- So it's roughly 50/50. Area damage and area size scale the spin (and Bloodied Blade). Lightning scales both halves, which is why the lightning line is set II's next buy. Keep the area route as taken.

PoB 0.26 leaves these skills' area flag blank, so the app's sim can't value area damage for them yet. That's a known gap.

**Level 42 plan (2026-12-21, headless save at 00:17).** The Rare/Unique cluster, Cull the Hordes, the set II area route and the three lightning nodes are done. Sets I and II are level at 12 set points each. The Daresso path is taken up to Sword Damage 37963. Set III has 0 nodes, so 12 free slots are waiting on its weapon.
1. **Global: finish Spirit of Daresso** (Jewel Socket 2491, then Daresso: 2 points), and socket a jewel. Charged Slash's spin is also a sword skill used from Ready Stance, so the echo helps clear too.
2. **Global 1-pointers:** Sword Damage 38564 (next to the socket), Attack Damage 19223 and Melee Damage 53996. About +4% each.
3. **Set points for clear:** set II takes **Ripping Blade** (59263, off 37963; up to +20% sword attack speed from kills), then **Heavy Blade** (27290, after 38564; up to +30% sword area from kills). These ramp with kills, which suits clearing. Set I's picks: see "Set I path after the cluster" below (replaces the earlier Parried magnitude and Volatile Catalyst picks).
4. **Global big nodes:** Unexpected Finesse (5 points, +16% in the level 30 sim), then the Ready Stance line from 56608 to **Initiative**. That's 7 points: +15% damage ×2 if you used a Ready Stance skill recently, +10% while Readied, and 5% of damage as extra physical. Both sets live in Ready Stance, and the level 30 sim scored it +14.7%. Prolonged Assault comes after.

**Set I (boss), in order:** 52354 (Attack Damage vs Rare/Unique), then 6596 (Attack Speed vs Rare/Unique), then 35118 → **Cull the Hordes** (36341). After that, **Initiative** (7 points from 56608) or **Grandstanding** (3 points from 58109; Intimidate is in both sets, so weigh taking it globally).

**Why not keep the whole trunk global and go Flash Storm first?** That works and costs the same once both branches are in. Through level ~65, with both branches, both layouts cost about 14 points. But the global trunk makes set II pay for Authority with 3 more points before set I needs them. Moving the two nodes now gets set II to Authority sooner, for the same points in the long run.

**Global sword path to Spirit of Daresso (RF's pick, 2026-12-20).** 8 points from 2847: Attribute (54099) → Attribute (8493) → Sword Damage 12% (45824) → Sword Speed 3% (61441) → Sword Speed 3% (54138) → Sword Damage 12% (37963) → Jewel Socket (2491) → **Spirit of Daresso** (46565: sword skills used from Ready Stance have a 20% chance to be Echoed). Hand estimate, ±30%:
- The four sword nodes are worth about +15% boss damage.
- Daresso is worth about +9%. Sword Slash from Ready Stance is about half the boss loop, and this assumes an echo is a free full repeat.
- A jewel adds 4 to 8%.
- That's about 3 to 3.5% per point, in every set. The 1-point nodes give 3.7%, Unexpected Finesse 3.2% and Prolonged Assault 2.3%.

PoB 0.26 doesn't parse "Echoed" (`ModCache.lua` leaves it unsupported), so the app's sim scores Daresso at 0. Global order: the four 1-point nodes, then this path, then Unexpected Finesse, then Prolonged Assault.

The path makes 54099 shared, so set II's Authority branch then costs 4 points (36522, 9737, 24813, 20397). Ripping Blade (59263, 1 point off 37963; up to +20% sword attack speed from kills) becomes a cheap set II node, and Heavy Blade (27290) a later one. 55802 and 58814 are not on this path, so the advice to move them into set I stands.

**Set III stays open for a crossbow or bow (RF, 2026-12-20).** Set points pay for the biggest set, so set III gets free slots up to the size of set I or set II, whichever is bigger. As long as set III stays no bigger than that, it costs no passive points. It doesn't compete with sets I and II for points. Its catch is reach, not cost.
- The sword nodes, Daresso, and the dual-wield, one-handed and melee nodes do nothing for set III. Generic attack damage, Unexpected Finesse and **Prolonged Assault** (+16% skill effect duration, buffs expire 10% slower) do help it. For a buff/debuff set, Prolonged Assault is worth more than its 2.3% per point for sets I and II suggests.
- Keep set III's pool flexible with weapon-agnostic debuff nodes until the weapon is picked: Exposure/Slow ×2 → **Alchemical Oil** (+40% exposure effect), 3 points from 54282.
- Reach decides the parked weapon comparison. Crossbow nodes are 1 to 4 points from the trunk. Crossbow Damage (3717) sits next to 55802, and Bolt Speed → Specialised Shots sits next to 63526. The nearest bow notable is 12 points away. If set III goes crossbow, it would re-take 55802 in its own pool. That's free while set III is the smallest set.

**Set III, decided (2026-12-21, level 42): the banner and warcry set.** RF keeps Manifold Master and wants set III to earn its place without becoming a 2H bleed set (the meta drift) or a damage set.
- **Weapon:** see "Set III utility, in depth" below. Correction: the masteries are not tied to the weapon held (sets I and II already run the spear-themed Conviction and the mace-themed Ruin on swords), so the crossbow is not needed for Pinpoint.
- **Skills, set III only:** **War Banner** (place it) and **Intimidate**. Both are already in all three sets. Binding them to set III makes each use swap in, apply its effect with set III's passives, and the next sword skill swaps back.
- **Set III's 12 free slots** (free while set III stays the smallest set):
  - Warcry Duration ×2 → **Grandstanding** (3, from 58109): +20% Intimidate effect, +20% warcry duration and area.
  - From 56608: Attribute 15182 → Banner Duration ×2 → **Bannerman** (4): banner buffs linger 2s after leaving the area. Then Banner Duration → **Reinforced Rallying** (2 more): +15% banner aura magnitude, and it removes damaging ailments when you place a banner.
  - 3 slots spare. **Inspiring Leader** (+25% all elemental resistances from the banner, 5 from 8493) comes once set points grow.
- **When to swap in:** at the start of a boss or big fight, Intimidate (set III) before the Parry, as already planned. Place War Banner whenever Glory is full.
- **Must test first:** do the banner aura and Intimidate keep set III's bonuses after you swap away, or recalculate from the set in hand? Set III slots cost no points, so allocate Grandstanding and the banner line and test. With the banner placed from set III, compare Sword Slash's tooltip damage in set I inside the banner against outside it, with and without Reinforced Rallying. If the bonus drops when you swap, the plan fails. In that case, fall back to keeping both skills in all sets, and leave set III parked.

Rejected: a 2H bleed set III (Bloodied Blade's set I bleed already wins the "strongest bleed" race, and it's the meta drift), and a cold or elemental burst (a damage skill, and Freeze and Electrocute can't lock bosses at their poise).

**Set III, revised (2026-12-21): no strong boss setup skill yet. Park it.** Measured in PoB against a level 35 boss:
- **Electrocute (Voltaic Grenade, Electrocuting Arrow):** a boss's poise is base × 6 (unique), and × 3.13 more for map bosses. A Charged Slash hit carries about 150 lightning and builds about 0.8 to 2.4% Electrocute, so it takes 40 to 130 such hits. It won't proc on bosses, though it's fine on rares.
- **Heavy Stun:** 0.7% per Sword Slash hit.
- **Armour break (Armour Breaker, mace):** boss armour at level 35 is only 295, so breaking it adds about 5 to 10% to physical hits. That grows with monster armour later.
- **Exposure:** bosses take 50% less exposure effect.
- **Sulphite Grenade** (crossbow) would be the real answer. Its blast gives you 30% of damage as extra lightning and +15% all resistances. But it is Tier 0 in the gem data, which probably means it can't be cut from an uncut gem.

**Better use of the level 9 uncut skill gem** (level 34 save): Bloodied Blade is already level 9. Options:
- Charged Slash, 8 to 9: +6% per hit (469 → 496).
- Rending Dash, 7 to 9: +13%.
- Intimidate, 6 to 9: a stronger buff, not measurable in PoB here.

The gems thread prefers Charged Slash or Intimidate.

**~Level 65 target.** Global: the four 1-point nodes, the Daresso path, Unexpected Finesse, Saqawal's Hide and Prolonged Assault (~25 points). Set II: Adrenaline Rush, Movement Speed, Authority, Flash Storm, Spreading Shocks (~20 set slots). Set I: the Rare/Unique cluster, Cull the Hordes, Initiative and Grandstanding, filling the slots set II's growth pays for. This needs a set point cap of ~20, which the quest books should reach by then.

## While leveling (one pair of swords, locked to sets I and II)
With the same swords in both sets, the sets differ only by **set passives, mastery and which skills are bound to them**. So split them by situation: boss or packs.

| Set | Weapons | Job | Mastery | Set-passive pool | Bound skills |
|---|---|---|---|---|---|
| I · Duel | Your swords | Bosses and rares: parry, payoff, bleed | Determination (Parried 3s, Vampiric Boost every 6s) | Single-target: bleed, physical, crit, parry and stun nodes | Parry, Engage, Bloodied Blade, Perforate |
| II · Storm | The same swords | Packs and the elemental side | Ruin (Strikes deal Splash Damage, warcries empower an extra attack) | Lightning, elemental, area, attack speed, Shock | Charged Slash, Rending Dash, Intimidate, Sword Slash |
| III · Crossbow | Dyad Crossbow | Opener: Shock or Freeze from range | Bombardment | Projectile and crossbow nodes | Galvanic Rounds, Permafrost Bolts |

- Nodes that help the swords in every situation (sword damage, dual wield, life) stay **global**, because both sword sets use them. Only situation-specific nodes go into a set's pool.
- Ruin's splash turns every Strike into area damage, which is the biggest leveling clear boost available.
- Bind skills so that a normal pack never leaves set II and a boss mostly stays in set I. Each auto-swap costs a little time.

## Later: a dedicated Storm pair
| Set | Weapons | Job | Mastery | Skills |
|---|---|---|---|---|
| I · Duel | Dual swords (current pair) | Single-target parry sequence | Determination (Parried 2s → 3s) | Parry, Engage, Bloodied Blade, Perforate, Sword Slash |
| II · Storm (set III while leveling) | A second pair of swords with added Lightning damage | Lightning burst and clear | Ruin | Charged Slash, Rending Dash, Intimidate; Blade Conduit at level 31; Shock and Awe later |
| III · Crossbow (set II while leveling) | Dyad Crossbow (owned) | Opener and primer from range | Bombardment (Pinpoint if cooldowns matter more) | Galvanic Rounds (Shock, chains), Permafrost Bolts (Freeze), Crossbow Shot |

Why: sets I and II keep dual wield as the core (goal 1). Set II and the crossbow make it elemental, with lightning as the spine (goal 3). The crossbow is a different weapon that sets up the swords: it Shocks or Freezes before you close in, and later it feeds the Conduit (goal 4).

### Boss loop (first draft, to test)
1. Set III: Galvanic Rounds from range to apply Shock. Use Permafrost Bolts instead when you need a Freeze window.
2. Set I: Parry the next hit. Parried now lasts 3s. Then Engage (consumes Parried and grants Frenzy) or Bloodied Blade (consumes Parried for the bleed explosion), then Perforate or Sword Slash.
3. Set II: Intimidate (Ruin empowers an extra attack), then Charged Slash. Use it from Ready Stance for chaining lightning projectiles.

### Ascendancy path for an elemental swordsman (next 6 points)
- Attack Speed → **Lessons in War**. Pick the **Conduit of the Stormy Seas** warband: "Charge your weapon and hurl it at the target location, creating an electrified Conduit. Striking the Conduit Triggers Living Conduits ... Projectiles that pass through the Conduit cause it to Trigger deadly Brinerot Arcs."
- Then **Lightning Strikes** (Strikes within its radius also Trigger Brinerot Arc; every sword skill is a Strike), **Tsoatha's Blessing** (added Lightning Attack damage equal to 30% of the thrown weapon's Lightning damage), and **The Storm Lord** or **Deadly Current**.
- This is where three sets pay off. You hurl one set's weapon, fight on with another, and crossbow bolts fired through the Conduit trigger more arcs.

## Alternatives considered
- **Spear and buckler in set III.** Disengage and Fangs of Frost also consume Parried, and Disengage leaps back and grants Frenzy. It's interesting, but it competes with the swords for the same Parried debuff, and none of the gear is owned.
- **Sword and shield in set III** (Consideration for +15% Block). This is a defensive swap, not a damage complement, so it serves goal 4 weakly.

## Tests to run in Combat lab
1. Determination versus Conviction on set I: the same boss with a 10s window, 3 runs each.
2. Whether Ready Stance survives a swap from set I to set II.
3. How long it takes from the crossbow opener to the first sword hit, compared with opening with Parry.

## Rage cluster: not now (decided 2026-12-21, level 42 tree)
- PoB 0.26: each Rage is 1% more attack damage, and base maximum Rage is 30.
- Battle Trance is 8 points from 64471: four +5 Str nodes (64471, 28175, 21762, 28304), three +2 max Rage (52556, 16347, 52373), then Battle Trance (+8). That is +14 max Rage, so 30 to 44.
- At full Rage that is 1.44 / 1.30 = about +11% damage, about 1.4% per point. It pays only while Rage sits at the cap, and boss fights start from low Rage.
- Ignore Pain is 9 points down the same line. It is mostly stun threshold, which Parry and Ready Stance already cover.
- Planned steps pay more per point: the Sword, Attack and Melee 1-pointers (about 4%), Unexpected Finesse (about 3%), Initiative (about 2%).
- Revisit when the planned list is done, or when an item or jewel adds max Rage, or when Rage holds at the cap through a whole boss fight.

## Set I path after the cluster (2026-12-21, level 44 save)
Scored with the app's boss fight sim (20 seconds, opens with a parry) on the 02:04 headless save. Set II is at 15 nodes after Ripping Blade and Heavy Blade, and set I at 13, so set I has 2 free slots now and gains one with every later set point.
0. **First: the "Attack Damage against Bleeding Enemies" line off 52125** (RF's catch). 21721 → 55066 → 19796, +12% each. With the boss marked as bleeding that is about **+9.3% for 3 slots** (3.1% per slot), better per slot than the physical line. Bloodied Blade keeps the boss bleeding for most of the fight, so the real gain is a little lower, roughly +8%. Bleeding Out (18308) next adds only about +1.2%, so stop at 19796. **App gap:** the boss sim never sets "Is the enemy Bleeding?", so these nodes scored 0 until rerun with it on.
1. **Physical line off 55802** (a set I node, so set II can't reach it): 23702 Attack Speed (+3%) → 57196 Physical Damage (+12%) → 3660 Physical Damage (+12%) → **Quick Sand** 42354 (+20% physical; the Sand Disk line does nothing). 4 slots, about +9.6% boss damage. Physical scales Sword Slash, Bloodied Blade and its bleed, which is set I's damage. Set II is mostly lightning, so this belongs in set I.
2. Then from 23702: 63445 → 43562 Attack Speed → **Sand in the Eyes** 25619 (+9% attack speed). Its drawback only matters if you Blind enemies, which the build doesn't.
- Dropped: 14572 Parried magnitude and Volatile Catalyst (about +1% for 2 points in the sim). Ready Stance nodes (Initiative, Deadly Flourish) help both sets, so they stay global picks.
- **+0.1 m Sword Range (10783, 9762): skip.** They only close a loop between 38564 and 45824 (already taken), so they lead nowhere, and they add no damage.

## Set III, final (2026-12-21): the utility set, not a split of set I
RF asked to settle set III for good. The options were: a crossbow damage set, a buff/warcry/debuff set, or splitting set I's boss role into a parry set and a bleed-max set (2H or the same two swords).

**Decision: set III is the utility set.** It binds War Banner and Intimidate, plus any future buff or debuff skill. (Weapon and mastery: see the next section.) Its passives are Grandstanding and the banner line. Pack clear stays set II and bosses stay set I.

**Why not split set I (bleed-max set III with the two swords)?** Measured in the boss sim on the level 44 save:
- Sword Slash is 72% of boss damage and Bloodied Blade 20%. Bleed is only about 10%: +10% bleed magnitude is worth about +0.7%.
- A bleed set has to fire Bloodied Blade from set III. Its hits would then lose set I's boss nodes (Rare/Unique cluster, Giantslayer, the bleeding-enemy line), costing about 5% of boss damage. Even +100% bleed magnitude only wins back about +7%.
- That nets roughly zero, adds about 22 swaps per 20-second fight (Bloodied Blade fires about 11 times), and leaves set I as just Parry and Sword Slash.
- Bleed nodes don't need their own set anyway. Set I gets a free slot every time set II grows, so the best bleed nodes can go in set I.

**A 2H bleed set III, judged on merit (RF's line: a 2H is allowed; the build must not slowly become a 2H build).** Only the strongest bleed counts, so one big 2H hit would replace Bloodied Blade's bleed, and it would keep ticking after you swap back to the swords. The catch is time. Bleeds last about 5 to 8 seconds (PoB `Misc.lua`), so a 20-second fight needs 3 or 4 applications. Each one costs a swap, a slow 2H attack and a swap back, about 1.5 seconds of Sword Slash, which is about 7k damage at the level 44 numbers. Bleed today is about 560 per second (10% of the fight). To come out ahead, the 2H bleed has to be roughly 3 to 4 times Bloodied Blade's. That takes a strong 2H and bleed passives and gems feeding it. Once the 2H does that much of the boss damage, gearing it is the best upgrade. That is exactly the slow drift RF wants to avoid. Estimate, not simmed: there is no 2H in the save. **Verdict unchanged:** a 2H isn't banned, but this role would pull the build toward it. Revisit if a strong 2H drops that does it without investment.

**What set III doesn't have to do:** Manifold Master already pays for itself through its +6 weapon set points, which sets I and II use. Set III is a bonus. If the banner test fails, keep War Banner and Intimidate unbound and leave set III parked. That is a fine outcome, not a reason to refund.

Note: Pit Fighter (Blood of the Arena) causes Blood Loss, not Bleeding. Bosses bleed from Bloodied Blade.

## Set III utility, in depth (2026-12-21)
**What "utility" means here.** Set III casts the skills that buff you or debuff the boss, and does no damage of its own. Today that's two skills:
- **Intimidate:** the enemy takes 10% increased damage (PoB config text). With Grandstanding (+20% effect) that becomes 12%, about +1.8% more damage while it's up. It also Empowers your next melee attacks to trigger a shockwave.
- **War Banner:** an aura of attack damage, attack speed and accuracy. Reinforced Rallying adds 15% aura magnitude. Bannerman makes the buff linger 2 seconds after you leave it.
- Set III's passives: Grandstanding (3), banner line (6), Inspiring Leader later. That's 9+ nodes, all in free slots.
- Honest size: about +2 to 4% boss damage, plus banner uptime in clear. Small, but free.

**Why a separate set beats leaving them unbound in sets I and II.**
- Set III's slots cost no points while it stays the smallest set. The same 9 nodes in set I or II, or global, would cost 9 real points, which are worth about 20 to 30% in 1-point damage nodes and Unexpected Finesse.
- Cost: two swaps per cast (in, then back). Intimidate is about every 8 seconds and the banner when Glory is full.
- **It only works if the effect stays after you swap back.** Intimidate's debuff and the Empowered attack count are set when the warcry is used, so they likely stay. A banner aura may recalculate from whatever you're holding. Cooldown Recovery is a live rate, so Pinpoint probably stops helping once you swap back, which is most of the cooldown.
- If the test fails, leave both skills unbound and park set III.

**Which weapon.** Masteries are chosen per set and not tied to the weapon. Utility skills need no weapon type. So the weapon barely matters, and these are the deciding factors:
1. **The same two swords, locked to set III as well** (best, if the game allows a weapon in three sets; it allows two). No extra item. Global sword and dual-wield nodes still apply. An unbound sword skill like Rending Dash still works if you press it mid-swap.
2. **The crossbow you own.** Fine as a placeholder. It adds nothing unless you use crossbow skills. Pressing an unbound sword skill while holding it forces another swap.
3. **A 2H.** Adds nothing to a utility role, and it's an item to gear.

**Which mastery for set III.** Ruin ("Warcries Empower an additional Attack") is the best fit if a mastery can be taken in two sets: Intimidate from set III would Empower 2 attacks, and that count is fixed at the cast. Pinpoint is the fallback, but its cooldown recovery likely only works while set III is held.

**Tests, in order:**
1. Lock a sword to set III. Does the game allow a third lock?
2. Can set III take Ruin while set II has it?
3. Place War Banner from set III, swap to set I, and compare Sword Slash's tooltip inside and outside the banner.

## Set III test results (RF, 2026-12-21) and the revised call
1. **Weapons mix freely across sets.** Any weapon can sit in any combination of sets. So set III can hold the two swords at no gear cost.
2. **Masteries are one per set.** Set III can't take Ruin while set II has it.
3. **The banner bonus survives the swap, but War Banner bound to set III starves Glory.** Cause: War Banner is a persistent skill ("While active, Attacking enemies builds Glory", PoB skill text). Bound to set III, it's only active while set III is held, so attacks from sets I and II build no Glory for it.

**Revised call: park set III. Bind War Banner to all sets again, and leave Intimidate unbound too.**
- With the banner out, set III's job shrinks to Intimidate. Grandstanding there is about +1.8% boss damage while Intimidate is up, paid for with two swaps every 8 seconds. That is about break-even at best.
- The banner passives (Bannerman, Reinforced Rallying) only help a banner placed from set III, which now means a manual swap before each placement. Not worth set slots or global points yet.
- **Manifold Master stays.** It turns 6 passive points into weapon set points, which sets I and II use. That's its value, and set III doesn't have to earn anything.
- Revisit set III when a skill turns up whose effect is fixed at cast and is worth a swap: a bigger warcry, or a debuff with its own scaling nodes.

## Pushing harder: every boss split, judged (2026-12-21, level 44 sim)
**The rule that decides all of them.** Set slots are free up to the size of the biggest set (set II, 15 now). So set I and set III can each hold about 15 boss nodes. But a node only helps skills fired from its own set. Any skill that moves to set III takes its share of set I's generic boss nodes with it (Rare/Unique cluster, Giantslayer, the bleeding-enemy line), so set III has to copy about 13 of them before it can specialise. That leaves set III about 2 specialist slots today. Every split also adds swaps.

Sim facts: Sword Slash 76% of boss damage, Bloodied Blade 18% (hits and bleed), Blade Conduit 6%. Parried is 2.8 seconds at +50% and **is consumed by the first Bloodied Blade hit**.

| Split | What moves to set III | Upside | Cost | Verdict |
|---|---|---|---|---|
| Bleed set | Bloodied Blade plus bleed nodes | Bleed is ~10% of the fight. ~2 spare slots of bleed magnitude ≈ +1.5% | ~26 swaps per fight (Bloodied Blade fires ~13 times); Blood and Ready Stance across a swap unverified | No |
| Parry set | Parry, Full Counter, Parried nodes, Determination mastery | Parried is consumed by one hit, so duration (and Determination's +1s) is near-worthless. +35% magnitude ≈ +11% on one hit per parry ≈ under 0.5% of the fight | 2 swaps per parry | No |
| Bleed and Parry together | Both of the above | The sum of two small upsides | Every loop swaps | No |
| Sword Slash moves out | Sword Slash plus hit nodes | None. It's 76% of the damage, so it is set I | Same swaps | No |
| Different element burst | A new cold or fire skill | Needs a new main skill | Breaks the lightning-swordsman identity | No |

**The one real structural edge** of an extra set is an extra free mastery. It only pays for effects fixed at the moment of use. Determination's fixed effect is Parried +1s, which the consume makes worthless.

**When a split would flip:** when set I runs out of good boss nodes while set II keeps growing. Set I still has the bleeding-enemy line, the physical line to Quick Sand, Sand in the Eyes and Initiative ahead of it, so that is a long way off. Re-check around level 70.

## RF's split: set III "in the thick" (Parry, Intimidate, defence), set I pure damage (2026-12-21)
RF's version differs from the splits above. Only the skills whose own damage doesn't matter (Parry, Intimidate) move. Set III gets no boss passives, and set I's damage chain (Bloodied Blade into Sword Slash) never leaves set I.

**Sim, level 44 save, boss marked as bleeding:**
- Removing Full Counter and Parry Debuff Duration from set I: **0.0% change.** Parried drops from 2.8 to 2.0 seconds, but the first Bloodied Blade hit uses it up either way.
- Spending the 2 freed set I slots on 21721 and 55066 (attack damage vs bleeding): **+6.1%** (112,695 → 119,589 over 20 seconds).

**The catch, second-order:** that +6.1% doesn't need the split. Refunding the two parry nodes from set I gets it with no set III at all. So the split itself is only worth what set III adds on top:
- Defence that is live while set III is held, which is exactly while you wait to parry a boss swing.
- Intimidate with Grandstanding (about +1.8% while up).
- Parried magnitude (under +0.5%).
- Against that: 2 swaps per parry. And if the auto-swap delays Parry, mistimed parries.

**Verdict:**
1. **Do now, no split needed:** refund Full Counter (20827) and Parry Debuff Duration (29558) from set I, and take 21721 and 55066 there. Free +6%.
2. **Then trial RF's split.** It's the first split that passes the rule. Set III slots are free, so it costs nothing to try.
   - Bind Parry and Intimidate to set III only. Hold the two swords there (or a sword and a buckler for block).
   - Set III nodes, about 11: Full Counter and 29558 (Parry area hits more enemies, which is the "AoE debuff" idea), 14572 and 57039 → Volatile Catalyst (Parried magnitude and block), 4846 → 46092 → Grandstanding, 38779 → Feel no Pain (20% stun threshold).
   - Mastery: Consideration (+15% block) while parrying.
   - **Swap into set III before the boss swings** (manual swap while you wait), so Parry fires instantly. Bloodied Blade then swaps you back to set I.
   - Keep it if parry timing feels the same and the swaps don't break the rhythm. Drop it if they do. Step 1's gain stays either way.

## "Deploy once, lasts the fight" skills for set III (RF's idea, 2026-12-21)
Checked against PoB-PoE2 v0.26.0 skill and gem data. "Tier" is the uncut gem level needed; RF has a level 9 uncut.

| Skill | Weapon | Tier | What it leaves behind | Fit |
|---|---|---|---|---|
| Artillery Ballista | Crossbow | — | Totem, 12s, Pinning and Maiming bolts | Bosses resist Pin (poise). 12s means ~2 recasts per fight, so 4 swaps. Scales off crossbow, projectile and totem nodes the build doesn't have. **No** |
| Siege Ballista | Crossbow | — | Totem, 12s, exploding bolts | A damage skill with the same scaling problem. **No** |
| Mortar Cannon + Sulphite Grenade | Crossbow | 11 + 0 | Totem, 12s, firing Sulphite: you gain 30% of damage as extra Lightning and +15% all resistances while in the blast | **The best idea on the list**, and fully elemental-swordsman. Blocked for now: Sulphite is tier 0 (not from uncut gems) and Mortar Cannon needs a level 11 uncut. Revisit if a Sulphite gem turns up |
| Ancestral Warrior Totem | Mace | — | Totem using a socketed mace skill | Needs endurance charges and mace skills. **No** |
| Storm Lance | Spear | — | Lodged spear that zaps lightning | Damage, short-lived. **No** |
| Bloodhound's Mark | Any | 9 | Mark that lasts **as long as the target has Blood Loss**. Pit Fighter puts Blood Loss on every physical hit, so it lasts the whole fight. Blood Loss builds Heavy Stun (300%), and a Heavy Stun triggers a Blood Explosion | Fits the concept exactly, works with swords, no set III needed. But boss poise is huge (Sword Slash builds ~0.7% Heavy Stun per hit at level 35), so even with the mark expect ~1 Heavy Stun per 60+ hits. **Watch it for long fights, don't buy yet** |
| Curses (Vulnerability, Elemental Weakness) | Any | — | Curse for a duration | Bosses take 50% less curse effect, and boss armour is tiny at this level. **No** |

**Do totems keep working after you swap away?** Not in the data. One-minute test if it ever matters: place a ballista from set III, swap to set I, and watch whether it keeps firing.

**Verdict:** no crossbow totem for now. The concept is right, but the totems that exist are 12-second damage or Pin tools, and the one that fits (Mortar Cannon with Sulphite) is gated by gems. Set III's live candidate stays the "in the thick" Parry and defence trial.

**Off to the side (for sets I and II, not set III):** Shock and Awe (one- or two-handed sword) builds Glory by Shocking, then buffs your swords with lightning for a duration (added lightning plus Charged Bolts on melee hit). It's the elemental-swordsman version of War Banner. Worth a look when choosing gems.

## Spending 2 leftover weapon set points (2026-12-21)
- **Both points: 21721 then 55066, in set I *and* set II.** That's +12% attack damage against bleeding enemies per node.
  - Set I: +6.1% boss damage in the sim.
  - Set II: the clear opens with Bloodied Blade, so Charged Slash mostly hits bleeding enemies. Projectiles that chain into fresh packs don't get it.
- Not Coagulation (9290). In the sim it only reaches 6.6% for 4 points, against 9.3% for 3 points to 19796. The notable itself adds almost nothing: it scales Blood Ground, which the build barely makes.
- Flash Storm for set II is 6 points from set II's tree (it would re-buy 55802 and 58814), so it's not a 2-point option.
- Mortar Cannon does nothing on its own. It's a totem that fires a socketed grenade skill with faster cooldowns. Sulphite Grenade is the crossbow grenade whose blast gives 30% of damage as extra lightning. It's tier 0, so it can't be cut from an uncut gem.

## Long-term set III: the Sulphite station (2026-12-21)
**The strongest set III play found: a crossbow with Mortar Cannon firing Sulphite Grenade.**
- Sulphite's blast gives you and allies in it **30% of damage gained as extra Lightning**, +15% all resistances and +10% movement speed. It's a flat 30% at every gem level (PoB skill data). Its own cooldown is 4 seconds with 3 stored uses. Mortar Cannon fires it with much faster cooldown recovery, for 12 seconds.
- Estimated value: about **+25 to 30% boss damage**. That's 30% of each sword hit added as lightning. Hits are roughly 90% of boss damage, and the bleed doesn't get it. Set II's lightning nodes scale the added lightning too. PoB doesn't model the buff, so this is an estimate.
- It fits the goals. The swords still do all the damage, the crossbow only places a totem, and it pushes the build further toward an elemental swordsman.
- Cost: one swap in and out to place the totem, about every 12 seconds.

**What has to hold (pressure test):**
1. The totem keeps firing after you swap away. Untested.
2. The blasts land on you. You stand in melee next to the boss, and the totem fires at enemies, so likely yes.
3. The buff lasts long enough between blasts. Its duration isn't in the PoB data.
4. A Sulphite gem. It's tier 0, so it can't be cut from an uncut gem; it must drop or come from elsewhere. **Watch for it.** RF already has Mortar Cannon.

**Set III's free slots for it, when it happens:** grenade cooldown nodes. Utility Ordnance (23373 → 17026 → 17303) gives 40% grenade cooldown recovery, and its 80% reduced grenade damage doesn't matter for a buff grenade. Grenadier gives +1 cooldown use. Plus totem duration nodes if any are near.

**Do now:** nothing in the tree. If RF has any grenade gem, socket it in Mortar Cannon and test #1 (place it from set III, swap to set I, and watch whether it keeps firing).

Ranking of set III plays: 1. Sulphite station (long-term, gated by the gem). 2. "In the thick" Parry and defence (available now, small). 3. Parked.

## Set II next (2026-12-21)
- **Lightning line off 54282 (global Strength):** 38270 → 4046 → 29402, +12% lightning damage each. Lightning scales both halves of Charged Slash: the Ready Stance spin (75% lightning) and the projectiles (100%). RF reports most kills now come straight from Charged Slash or its projectiles. These three nodes are named "Lightning Damage" and "Electrocute Buildup", but all three give lightning damage.
- Skip Coursing Energy (50687) at the end. It needs Shocked Ground.
- After that, the choice is the projectile line, 49406 → 51944 (+10% projectile damage each) → pierce nodes → Shrapnel. Or Flash Storm, which is 6 points from set II.

## Stopgap grenade in Mortar Cannon (2026-12-21, PoB on the level 44 save)
Set III now holds a Bombard Crossbow ("Rage Core") with "Grenade Skills Fire an additional Projectile". Grenades at gem level 9, fired by hand from set III. PoB can't compute Mortar Cannon's damage (it shows 0) but gives its cooldown, 1.02 seconds. So the totem fires about 5 times as often as you could.

| Grenade | Tier | Hand-fired DPS (cooldown) | What it adds |
|---|---|---|---|
| **Explosive** | 1 | 78 (5s), ~390 per blast | Fire damage. Most damage of the cuttable ones |
| Voltaic | 7 | 35 (4s) | Lightning hits build Electrocute, which boss poise makes slow |
| Oil | 9 | 32 (4s) | Oil for fire builds |
| Flash | 3 | 25 (5s) | Blinds and stuns. **Clashes with Sand in the Eyes** (your Blind would also hit you) |
| Gas | 5 | 17 (3s) | Poison |

- Mortar Cannon with Explosive Grenade: about 390 per second **if** the totem's grenades hit like yours. That's about +7% next to the swords' ~5,600 per second in the boss sim.
- Placing it costs a swap, a cast and a swap back, about 1 second every 12 seconds. That's about 8% of sword time. **Recast mid-fight, it's break-even.**
- **Verdict: yes, with Explosive Grenade (tier 1, cheap), placed before the fight starts only.** That makes the first 12 seconds free, for about +7%. Don't recast it mid-fight.
- The real payoff: it runs test #1 of the Sulphite plan now (does the totem keep firing after you swap back to set I?).

## Spending set III's 16 points (2026-12-21)
**The rule that shapes this:** set III passives only work while set III is held. Effects fixed when you place or cast something likely keep them. Whether the totem keeps set III's bonuses after you swap away is unknown. Spend the first points on a node that shows the answer.

**1. Test first, 3 points: 52274 Grenade Damage → 3109 Grenade Area → Cluster Bombs (29514)**, +1 grenade projectile. Place Mortar Cannon from set III and count the grenades per volley. Swap to set I and count again.
- Same count: set III passives stick to the totem, so build the grenade line (step 3).
- Count drops: they don't, so grenade nodes are wasted outside set III. Put the rest into step 2.

**2. If Parry and Intimidate are bound to set III (the defence trial), about 12 points:** 29558 → Full Counter (20827), 14572, 57039 → Volatile Catalyst (11037), 4846 → 46092 → Grandstanding (14865), 38779 → Feel no Pain (44836), 9825 → Natural Immunity (934). These work for sure, because you hold set III while parrying. If you're not running the trial, skip this and keep the points for step 3.

**3. If the test passes:** 23373 → 23428 Grenade Damage; 55802 → 3717 → 35653 → Repeating Explosives (15% chance a grenade goes off twice); Grenadier (+1 cooldown use); Trained Turrets (+20% totem duration, 6 points).
- **Don't take Utility Ordnance yet.** Its 80% reduced grenade damage kills Explosive Grenade. It's for when Sulphite arrives, since a buff grenade needs no damage.
- Totem-presence notables (Fortified Location, Ramako's Solstice, Tawhoa's Cultivation) buff *you* while a totem is out. In set III that's only while you hold the crossbow, so they're near-worthless there.

**Node names for a Duelist (2026-12-21).** Some nodes are "switchable" and have a different name and stats per class. This doc used the default (Mercenary) names in places. The stats quoted were already the Duelist ones. In game:
- Volatile Catalyst (11037) is **Combatant**.
- Feel no Pain (44836) is **Effortless Grace**.
- 14572 and 57039 ("Cooldown Recovery Rate") are **Block and Parry Debuff Magnitude**.
- 38779 ("Armour and Evasion") is **Stun Threshold**.

`plan_build.py` now uses the class's names.

## In-game build planner files (.build), checked 2026-12-21
- Format: GGG's developer docs ("Build" object, version 1, experimental). A passive's `weapon_set` is "an index between 0 and 2". The docs don't map the index to a set. RF's in-game test showed:
  - **0 is set III** (blue ring)
  - **1 is set I** (red)
  - **2 is set II** (green)
  - no `weapon_set` means global
- Meta gems (Mortar Cannon) aren't supported, so the socketed grenade carries a note instead.
- RF's file: `Documents\My Games\Path of Exile 2\BuildPlanner\Mithrilborne - Exiles Advisor.build`. The game reads that folder on start.

## Set III has one job: the crossbow (2026-12-21)

RF caught a conflict: the plan put two loadouts on set III, the crossbow for Mortar Cannon and the "in the thick" Parry trial. Set III holds one pair of weapons, and Parry can't be used with a crossbow. In PoB-PoE2 v0.26.0, `ParrySwordPlayer` is DualWieldOnly, OnlyGrantedFromOffhand, and its weaponTypes are One Hand Sword and Two Hand Sword. So the two plans can't share the set.

**Decision: set III is the crossbow.** The Parry trial is dropped, and this replaces the step 2 defence nodes and the ranking above.
- The Parry trial bought defence only. The sim found no damage from it, and swapping in to parry costs time in the parry window.
- The crossbow gives about +7% now with Explosive Grenade placed pre-fight. It has the strongest long-term play, the Sulphite station, and it adds the variety RF asked for without touching the swords.
- Parry and Intimidate stay bound to set I. Full Counter (20827) and Parry Debuff Duration (29558) are still refunded from set I. They were worth 0.0% there (the first Bloodied Blade hit consumes Parried), and the 2 points go to the bleeding-enemy line for +6%. That gain never depended on the trial.
- Set III passives are grenade nodes only: 52274 → 3109 → Cluster Bombs (29514) next, then 36169 → 48429 → Grenadier (58714) if the Cluster Bombs test shows the totem keeps set III passives. Leave the remaining set III points unspent until Sulphite or the test result. They cost nothing to bank, because you pay only for the biggest set.
- plan_build.py and the in-game build file were updated to match. Set III now has 6 nodes.
