# The build: weapon sets, sequences and passives

Current as of 2026-12-21, from the level 47 save (11:08 AM) and RF's own in-game checks. Reasons and rejected ideas are in `decisions.md`. Things marked **unverified** are listed in `open-tests.md`. The complete endgame path belongs in `endgame-plan.md`; where the two differ, that file wins on what to take next.

## The three sets
| Set | Weapons | Job | Mastery |
|---|---|---|---|
| **1** | Blood Beak + Viper Needle | Bosses, rares and the parry | Conviction: Physical Damage with Hits is Lucky, Final Strikes can be performed twice, 20% of Blood Loss leeched on killing blow |
| **2** | The same two swords | Packs | Ruin: Strikes deal Splash Damage, 1 Glory per kill, warcries Empower one more attack |
| **3** | Bombard Crossbow "Rage Core" (grenade skills fire one more projectile) | Support: a grenade totem placed before the fight | None in the 11:08 save |

### Which set each skill fires from
| Skill | Bound to | Why |
|---|---|---|
| Parry | **Set 1 only** | It needs dual swords, so it can never share a set with the crossbow |
| Intimidate | Set 1 | Part of the boss sequence |
| Bloodied Blade, Sword Slash, Charged Slash, Blade Conduit | Unbound | They fire from whichever sword set is in hand |
| Rending Dash | Unbound | It culls, and Cull the Hordes is a set 1 passive, so on bosses it should fire from set 1 |
| Mortar Cannon (Explosive Grenade socketed inside) | Set 3 only | |
| War Banner, Herald of Blood, Herald of Thunder, Blood of the Arena | All three sets | War Banner bound to set 3 alone built no Glory (RF tested) |

The character import doesn't show bindings. Ask RF; don't infer them from the save.

## How weapon sets work
- A skill bound to one set swaps you to that set when you press it. An unbound skill fires from the current set.
- Any weapon can sit in any mix of sets (RF confirmed). Each mastery can be in one set only (RF confirmed), and it isn't tied to the weapon held.
- **A weapon set point buys one node in each set.** You pay for the biggest set only. Smaller sets fill up to that size for free.
- **A set passive only helps skills fired from that set.** Moving a skill to another set costs it every node it leaves behind.
- A node only one set uses belongs in that set. A node both sword sets use belongs in the global tree.
- Manifold Master turns 6 passive points into weapon set points. Sets 1 and 2 use them, so it pays for itself even if set 3 does nothing.

## Boss sequence
**Before the fight (set 3):** place Mortar Cannon while walking in, then swap to set 1. Don't recast it mid-fight; that is break-even at best.

**Opener:** Blade Conduit → **Parry** → Intimidate → **Bloodied Blade** → **Sword Slash**
1. **Blade Conduit** leaves Shocked Ground under the boss while you wait for its swing.
2. **Parry** the swing. The boss is Parried: it takes 50% more attack damage.
3. **Intimidate.** Uniques count as 20 power, so it empowers at least 2 attacks. RF wants those to be the next two.
4. **Bloodied Blade** spends Parried and puts you in Blood Stance.
5. **Sword Slash** right away. From Blood Stance it releases a blood wave that sets the big bleed.

**Loop:** Bloodied Blade → Sword Slash. Use Blade Conduit and Intimidate on cooldown, after a Sword Slash.

**Finish:** Rending Dash when the boss is in cull range.

Rules:
- **Nothing that hits goes between Parry and Bloodied Blade.** The first hit after a parry probably removes Parried (unverified). A warcry isn't a hit.
- **Nothing at all goes between Bloodied Blade and Sword Slash.** It ends Blood Stance and loses the bleed.
- Don't use Charged Slash on bosses. RF dropped the old "Charged Slash until Shocked" opener.

**The Intimidate question.** RF chose Intimidate after the parry. An earlier sim scored that 25% worse over the first 6 seconds, because the 0.8 second cast eats into the Parried window. That sim doesn't count Intimidate's empowered shockwaves, which are the whole reason for the order, so it can't settle it. If Parried runs out before Bloodied Blade lands, cast Intimidate before the parry instead.

**Frenzy opener:** kill something with Rending Dash just before the boss. The Frenzy Charge lets Bloodied Blade enter Blood Stance with no parry. Open Bloodied Blade → Sword Slash, and save the parry for about 8 seconds in, when the bleed ends. Sim: +19% over the first 10 seconds against opening with neither, about the same as a parry.

## Pack sequence (set 2)
1. **Rending Dash** in. Each kill gives a Frenzy Charge.
2. **Blade Conduit** in the middle of the pack.
3. **Bloodied Blade**, held, for Ready Stance.
4. **Charged Slash**: the spin plus 5 lightning bolts that chain.
5. Repeat 3 and 4. Small packs only need 3 and 4.

- From Ready Stance, Charged Slash can't Shock. Herald of Thunder needs a Shocked kill, so Blade Conduit's Shocked Ground has to supply it.
- Damage is roughly half spin, half bolts. Area scales the spin; lightning scales both.
- After a parry you're in set 1. Swap by hand to clear with set 2's passives.

## Passives in the save (level 47)
Global tree, plus 16 nodes in set 1, 16 in set 2 and 3 in set 3, not counting masteries.
- **Global:** the sword path through a jewel socket to Spirit of Daresso, dual-wield, one-handed, melee and attack nodes, and the Strength path that links them.
- **Set 1:** the Rare/Unique cluster with Giantslayer, Cull the Hordes, the physical line to Quick Sand, and Sand in the Eyes.
- **Set 2:** Authority, Crushing Judgement, Adrenaline Rush, Ripping Blade, Heavy Blade, and four +12% lightning nodes.
- **Set 3:** Grenade Damage, Grenade Area, Cluster Bombs. It has 13 free slots.
- **Ascendancy:** Manifold Master, then Pit Fighter (reached through Formative Years; grants Blood of the Arena). Four points left.

**Not in the save, although the 12-21 plan counted on it:** the bleeding-enemy line for set 1 (21721 → 55066 → 19796). Full Counter and Parry Debuff Duration are refunded.

## Passives next
### Set points (one buy for each set)
- **Set 1:** 21721 → 55066 → 19796, +12% attack damage each against bleeding enemies. About **+9.3%** boss damage for 3 slots (level 44 sim with the boss bleeding). Stop before Bleeding Out (18308, about +1.2%).
- **Set 2:** 4046 → 29402, +12% lightning each. Stop before Coursing Energy (50687). Then either the projectile line 49406 → 51944 toward Shrapnel (55060), or Flash Storm.
- **Set 3:** bank the slots. If the Cluster Bombs test passes: 36169 → 48429 → Grenadier (58714), +1 grenade cooldown use.
  - No Utility Ordnance (17303) until Sulphite Grenade: it takes 80% off grenade damage.
  - No Flash Grenade ever: Sand in the Eyes turns your own Blind on you.

### Global points
1. Attack Damage 19223, Melee Damage 53996, Dual Wielding Damage 65424 and 63267. One point each, about +3 to 4% each.
2. **Unexpected Finesse** (31189, 5 points), about +11%.
3. **Initiative** (23227, 7 points), about +11%. Both sword sets live in Ready Stance.
4. **Prolonged Assault** (19442, 5 points).
5. **Saqawal's Hide** (3 points, lightning resistance). Take it earlier if resistances are hurting.
6. **Wasting** (51213) after Prolonged Assault, about +12% for 8 more points, passing a jewel socket.

Spirit of Daresso scores 0 in the sim because PoB doesn't read "Echoed". By hand it's about +9%.

### Ascendancy, last 4 points
Advice so far: **Abundance** (leech can overflow maximum life), then **Vaal Artefacts** (hits can aggravate bleeding) or **Karui Artefacts** (+200 life, the safe pick). The endgame plan makes the final call.

### Skip
- Sword Range 10783 and 9762: +0.1 m and no damage; they lead nowhere.
- The Rage cluster and Battle Trance: about 1.4% per point, only at full Rage.
- Combatant (11037), Coagulation (9290), and Parried magnitude or duration nodes: Parried is used up by one hit.

## Set 3's long-term goal: the Sulphite station
**Mortar Cannon firing Sulphite Grenade.** Standing in its blast gives you 30% of damage as extra lightning and +15% to all resistances. Estimate: **+25 to 30% boss damage**. The swords still do the damage, and it pushes the build toward lightning.
- Sulphite is tier 0, so it probably can't be cut from an uncut gem. **It has to be found. Watch for it.**
- Until then the station runs Explosive Grenade: about +7% if placed before the fight (hand estimate).
- When it arrives, spend set 3's banked slots on grenade cooldown: 23373 → 17026 → Utility Ordnance (17303), then Grenadier.

## Node names for a Duelist
Some nodes change name by class. In game: 11037 is Combatant, 44836 is Effortless Grace, 14572 and 57039 are Block and Parry Debuff Magnitude, 38779 is Stun Threshold.
