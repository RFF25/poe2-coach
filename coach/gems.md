# Skill gems, supports and Spirit

Current as of 2026-12-21, from the level 47 save (11:08 AM). Which set each skill fires from is in `weapon-sets.md`. "Tier" is the uncut gem level needed to cut it, from PoB-PoE2 v0.26.0 (`src/Data/Gems.lua`).

## What's socketed now
| Skill (level) | Supports |
|---|---|
| Sword Slash (weapon attack) | Close Combat I, Brutality II, Rapid Attacks I |
| Bloodied Blade (11) | Rapid Attacks I, Rage I, Brutality II |
| Charged Slash (11) | Lightning Attunement, Elemental Armament II, Volt |
| Blade Conduit (11) | Elemental Armament II, Elemental Penetration, Lightning Attunement |
| Rending Dash (11) | Brutality II, Cooldown Recovery I |
| Intimidate (11) | Raging Cry, Tireless |
| Parry | Steadfast I, Brutality I |
| War Banner (10) | Magnified Area I, Prolonged Duration I |
| Herald of Blood (11) | Magnified Area II, Lightning Attunement |
| Herald of Thunder (10) | Elemental Armament I, Lightning Attunement |
| Blood of the Arena | Clarity I |
| Mortar Cannon (11) | Explosive Grenade (11), socketed inside |

**Spirit:** War Banner, Herald of Blood and Herald of Thunder at 30 each, plus Clarity I at 10. That's 100 of 102.

**Check first:** Herald of Thunder 10 needs 65 Dexterity and the save shows 64, so it is probably switched off. One point of Dexterity fixes it.

## What to cut next
This is for the sockets you have now. The final five supports for each skill are in `endgame-plan.md`. Boss gains are from the fight sim; clear gains are PoB hit values.
1. **Heavy Swing** (tier 4, red) on Sword Slash, replacing Rapid Attacks I: **+17 to 20% boss damage** (level 47).
2. **Heft** (tier 5, red) on Sword Slash, replacing Close Combat I, so it runs Brutality II + Heavy Swing + Heft: **+26 to 29%** in total. Needs 70 Strength; RF has 68.
   - Why it wins: the loop uses one Sword Slash per Bloodied Blade, so a bigger hit beats a faster one. Earlier sims only searched low-tier supports and missed it.
   - At five sockets, Heavy Swing gives way to Close Combat II, Chaos Attunement and Culling Strike II. Heft stays, so if only one of the two gets cut, cut Heft.
   - RF hasn't said yes or no yet.
3. **Chain I** (tier 1, green) on Charged Slash, replacing Lightning Attunement: one more bounce, 30% less damage after chaining.
4. Third sockets, in order: **Herald of Blood + Chaos Attunement** (tier 3, blue), **Intimidate + Infernal Empowerment** (owned), **Rending Dash + Close Combat I** (tier 3, green).
5. **Open Wound** (tier 1, red) on Bloodied Blade in place of Brutality II: about +5% in the seconds after a parry, by hand.
6. Third socket on Herald of Thunder: Elemental Focus (tier 3, blue).

**All Gemcutter's Prisms go to Charged Slash.** Quality gives +0.1 chains per 1%, so +2 chains at 20% with no damage penalty. This is the best step toward RF's full screen clear.

**At 110 Spirit:** Deadly Herald (+20 Spirit) on Herald of Blood, only with a third socket. Or Vitality I on Blood of the Arena instead of Clarity I.

**Untested idea for clear:** Eviscerate (tier 11). RF has spare level 11 uncut skill gems, so trying it is cheap.

## Rules that shape the layout
- The same support can go on several skills. Two versions of one support (Elemental Armament I and II) can't share a skill.
- An uncut gem of level N cuts anything of tier N or lower. The Roman numeral isn't the tier: Rapid Attacks II is tier 4.
- **Each support costs about 5 of its colour's attribute.** Now: 12 red (60 of 68 Strength), 9 green (45 of 64 Dexterity), 4 blue (20 of 27 Intelligence).
- Skill gem level caps: 9 at character level 31, 10 at 36, 11 at 41.
- Sword Slash comes from the sword, not a gem. It gets its third socket by itself once another skill has three (RF confirmed), so it never needs a Jeweller's Orb.
- Brutality halves elemental damage, so it never goes on Blade Conduit, Charged Slash or Herald of Thunder.
- Blade Conduit's Shocked Ground feeds the whole sequence. Never put Elemental Focus on it: it stops the skill inflicting Shock.
- Score Heralds and clear skills against a normal enemy, not a boss.

## Out, and why
| Gem | Why |
|---|---|
| Perforate | Weakest thing to weave into the loop; 20% less damage while dual wielding |
| Engage | 24% worse than Bloodied Blade as the skill that spends Parried |
| Arcane Parry | Its Spirit is better spent on Herald of Blood. Bring it back only if mana runs dry on bosses |
| Attrition | 1% more hit damage per 2 seconds; bosses die too fast |
| Blood Rage | Spends all Rage, which is worth more as damage (about 14% worse over 10 seconds) |
| Combat Frenzy | Needs Freeze, Electrocute or Pin, and only pays in fights over 20 seconds |
| Cyclone | 11% worse in the boss loop, and replaces the core skills |
| Gladiator's Prowess | Swapped in for Bloodied Blade it is about a tie (+1.6%) |
