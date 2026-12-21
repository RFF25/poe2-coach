# Skills and support gems for Mithrilborne

Checked 2026-12-20 on the level 33 save (headless refresh, 6:56 PM). Numbers come from the app's fight sim: a level 33 boss, 20 seconds, opening with a parry, supports up to tier 2. Gem tiers and requirements come from PoB-PoE2 v0.26.0 (`src/Data/Gems.lua`). Set plan and passives: `coach/weapon-sets.md`.

## Rules that shape the layout
- **Duplicate supports are allowed** since 0.3 (The Third Edict). The same support can sit on several skills. Two supports of one family (Elemental Armament I and II) can't share one skill.
- **Uncut gems.** An uncut skill gem of level N cuts any skill of tier N or lower, at level N, or raises an owned skill to N. An uncut support gem of level N cuts a support of tier N or lower. The Roman numeral is not the tier (Rapid Attacks II is tier 4).
- **Gem level caps by character level:** gem 9 needs level 31, gem 10 needs 36, gem 11 needs 41. At level 33 the cap is 9.
- **Spirit costs don't grow with level.** War Banner and Arcane Parry stay 30 each (60 of 61 Spirit).

## What the sim found
Base fight score = current setup. Each line was scored on its own copy of the save.

| Change | Boss damage |
|---|---|
| Sword Slash: Elemental Armament II + Lightning Attunement (instead of Rapid Attacks I + Elemental Armament I) | **+11.0%** |
| Sword Slash: Brutality II + Rapid Attacks I (all physical) | +11.0% (a tie, and it gives up the elemental theme) |
| Sword Slash: Lightning Attunement + Rapid Attacks I | +5.1% |
| Sword Slash: Elemental Armament II + Rapid Attacks I | +1.3% |
| Every skill gem raised to 9 | +4.1% (Bloodied Blade hits 323 → 385) |
| All of the above together, Perforate removed | **+15.1%** |
| Add Blade Conduit 9, woven on cooldown | +8.8% on today's save, +12.4% on the upgraded one |

Other weave values on the upgraded save (each added alone to the Sword Slash / Bloodied Blade loop): Bloodied Blade +20%, Intimidate +16%, Rending Dash +9%, Charged Slash +7%, Perforate negative. Bloodied Blade keeps Rapid Attacks I + Rage I (the sim's best pair). Brutality II there adds 0.4%, so leave it.

Elemental Armament II with Lightning Attunement is a real pair: Attunement adds lightning, and Armament multiplies elemental damage. Either alone is worth half or less.

**Blade Conduit** (tier 9 sword skill): a lightning nova of 219% damage around you with both swords, 100% converted to lightning, 6 second cooldown, leaves Shocked Ground for 4 seconds. It's the biggest single hit available (573 against Sword Slash's 408). The sim uses a plain one-hit model for it and doesn't count the Shocked Ground, so its real value is higher. **Unverified in game:** that a boss standing in Shocked Ground stays Shocked, which would make it a better Shock opener than Charged Slash.

## Recommended layout
| Bound to | Skill | Supports | Job |
|---|---|---|---|
| I only | Parry | Steadfast I, Prolonged Duration I | Boss opener |
| Any set | Bloodied Blade | Rapid Attacks I, Rage I | Parried spender, pack opener |
| Any set | **Blade Conduit (new, 9)** | Elemental Armament I, Rapid Attacks I (both freed from Sword Slash and Perforate) | Shock + nova in both sets |
| Weapon (both) | Sword Slash | **Elemental Armament II, Lightning Attunement** | Filler from Ready/Blood Stance |
| II (and I as opener) | Charged Slash | Lightning Attunement, Elemental Armament II | Clear spin + chains |
| Both | Intimidate | Raging Cry, Tireless | Weave on cooldown |
| Both | Rending Dash | Life Drain, Sharpened Blades | Gap closer, +9% when woven |
| All | War Banner (Magnified Area I), Arcane Parry | unchanged | Spirit buffs |
| **Remove** | Perforate | frees Retaliate I and Rapid Attacks I | |

**Superseded: see "Opener, corrected 2026-12-20" below.** Boss order to try: Blade Conduit (Shock + Shocked Ground) → Intimidate → Parry → Bloodied Blade → Sword Slash from Blood Stance, then the Bloodied Blade / Sword Slash loop with Intimidate and Blade Conduit on cooldown. Keep Charged Slash as the opener if Shocked Ground doesn't hold the Shock.

## What to cut from RF's stash (2026-12-21)
Stash: uncut skill gems 9, 9, 8, 6; uncut support gems 3, 3, 2, 2, 2; one Lesser Jeweller's Orb (sets a skill gem to 3 support sockets).

**Rule found along the way:** each socketed support costs about 5 of its colour's attribute (the save's requirements match: 8 red supports = 40 Str, 6 green = 30 Dex). With 7 Int, Magnified Area I on War Banner is the only blue support you can run. Blue picks like Elemental Penetration need that slot.

**Jeweller's Orb → Bloodied Blade, third support Brutality II.** Fight sim, against today's save:
| Option | Boss damage |
|---|---|
| Recommended layout, no orb | +15.5% |
| + orb on Bloodied Blade, Brutality II (hit 385 → 471) | **+20.9%** |
| + orb on Blade Conduit, Elemental Penetration (War Banner gives up Magnified Area) | +17.0% |
| Elemental Penetration replacing Rapid Attacks I on Blade Conduit, no orb | +17.0% (same, so this one doesn't need the orb) |
| + orb on Blade Conduit, Cooldown Recovery I | +15.5% |
Sword Slash comes from the weapon, not a gem, so the orb can't target it (Jeweller's Orbs work on skill gems; unverified for weapon skills). Bloodied Blade is core in both sets for the rest of the game.

**Uncut skill gems**
1. 9 → Blade Conduit (new).
2. 9 → Bloodied Blade 6 → 9.
3. 8 → Charged Slash 7 → 8. For bosses, Intimidate 8 and Charged Slash 8 are both worth about 1%, so the tie goes to set II's main clear skill, which the sim can't score.
4. The level 6 gem is an **uncut spirit gem** (RF, 2026-12-21). See Spirit below.

## Spirit (61, War Banner + Arcane Parry = 60, both on all three sets)
- **Arcane Parry only works with Parry, and Parry is set I only.** In sets II and III it reserves 30 Spirit for nothing.
- **Spirit is reserved per weapon set** (community guides, e.g. conquestcapped's Spirit guide: a persistent skill assigned to a set needs enough unreserved Spirit in that set; not official text, **unverified in game**). If that holds, binding Arcane Parry to set I alone frees 30 Spirit in sets II and III.
- **Level 6 spirit gem → Herald of Thunder, bound to set II only.** It's tier 4, costs 30, and fits the elemental clear: kill a Shocked enemy (Blade Conduit is the pack Shock; Charged Slash only Shocks when it's not used from Ready Stance) and your next attack hits release lightning bolts around them.
- Don't spend it on Arcane Parry 5 → 6. That only raises Arcane Wave from 158% to 170% damage, and the Spirit cost stays 30.
- **Next spirit gem:** Herald of Blood, see the last section. (Attrition was the earlier pick, at double its real value.)
- Set III keeps War Banner and 30 free Spirit for a debuff skill once the weapon is chosen.
- Test in game: unbind Arcane Parry from sets II and III, cut Herald of Thunder, bind it to set II and check it activates.

**Uncut support gems**
- 2 → Elemental Armament II (Sword Slash).
- 2 → Lightning Attunement (Sword Slash).
- 2 → Brutality II (Bloodied Blade's third socket).
- 3 → Cooldown Recovery I on Rending Dash, replacing Sharpened Blades (+59% Rending Dash damage per PoB with Brutality; not checked in the fight sim).
- 3 → hold, or Close Combat I if Sword Slash goes physical (below).

**The elemental cost on Sword Slash.** At tier 3, the fight sim's best Sword Slash pair is Brutality II + Close Combat I, **+7% boss damage** over Elemental Armament II + Lightning Attunement. The recommendation stays elemental because of goal 3. To go physical instead: lvl 2 → Brutality II (a second copy), lvl 3 → Close Combat I, and skip Elemental Armament II and Lightning Attunement.

**Not modelled yet:** Blood Beak (RF's new main hand: +1 to melee skills, high physical damage) isn't in a save. Re-check the Sword Slash choice once the sync picks it up, since more physical damage favours Brutality.

## Re-check with Blood Beak (level 34 save, 2026-12-20 7:44 PM)
RF's cuts so far: Blade Conduit 9 (no supports yet), Bloodied Blade 9 with the Jeweller's Orb and Brutality II, Charged Slash 8, Herald of Thunder 6, Cooldown Recovery I on Rending Dash. Blood Beak: 40% increased physical, +1 to melee skills, a little fire. Int is now 12, so one more blue support fits.

Fight sim, each version scored against the save as it is:
| Sword Slash supports (Perforate dropped, Blade Conduit given Elemental Armament I + Rapid Attacks I) | Boss damage | Sword Slash hit |
|---|---|---|
| Rapid Attacks I + Elemental Armament I (today) | −0.3% | 545 |
| Elemental Armament II + Lightning Attunement | +12.8% | 621 |
| Brutality II + Rapid Attacks I | +13.8% | 648 |
| **Brutality II + Close Combat I** | **+22.6%** | 729 |

**Blood Beak flipped the Sword Slash pick to physical:** Brutality II + Close Combat I beats the elemental pair by about 9%. The elemental side is carried by Blade Conduit, Charged Slash and Herald of Thunder.

Supporting Blade Conduit (Elemental Armament I + Rapid Attacks I) raises its hit from 677 to 812. Perforate now scores +6% when woven alone, the lowest of every weave (Bloodied Blade +21%, Blade Conduit +15%, Intimidate +14%, Charged Slash +12%, Rending Dash +8%), so it stays out.

Remaining stash if Elemental Armament II and Lightning Attunement weren't cut yet: support 3 → Close Combat I; support 2 → Brutality II (Sword Slash); support 2 → Elemental Penetration on Blade Conduit in place of Rapid Attacks I (+1.5% in the earlier check, and the Int now allows it).

## Final cuts (RF's last uncut supports: 3, 2, 2)
RF didn't cut Elemental Armament II or Lightning Attunement. Spare supports owned: Brutality I ×2, Charge Profusion ×2, Infernal Empowerment, Life Leech I, Sharpened Blades, Vampirism (plus Retaliate I and Rapid Attacks I from Perforate).

| Version (level 34 save, Perforate dropped) | Boss damage | Hits |
|---|---|---|
| Sword Slash Brutality I (owned) + Close Combat I | +18.0% | Sword Slash 694 |
| Sword Slash Brutality II + Close Combat I | **+22.6%** | Sword Slash 729 |
| + Blade Conduit Elemental Penetration in place of Rapid Attacks I | +21.9% (opener reshuffle), Blade Conduit woven +18% instead of +15% | Blade Conduit 812 → 1160 |
| + Blade Conduit Elemental Armament II instead of I | +0.2% more | not worth it |

- Support 3 → **Close Combat I** (Sword Slash).
- Support 2 → **Brutality II** (Sword Slash). It's worth ~4% over the spare Brutality I.
- Support 2 → **Elemental Penetration** (Blade Conduit, replacing Rapid Attacks I). Boss-neutral in the sim's opener, +43% on every Blade Conduit hit, which matters most for set II clear.

## Leftover supports (2026-12-20)
- **Herald of Thunder: leave its sockets empty for now.** Of the leftovers, PoB only lets Brutality I and Life Leech I support it. Its bolts convert 100% of physical to lightning, so Life Leech I (physical damage only) has nothing to leech, and Brutality I halves the lightning. On Blade Conduit, which converts the same way, Brutality I costs 17% of the hit and Elemental Armament I adds 20%. PoB doesn't calculate the bolt itself correctly, so this comes from the gem text and that comparison.
- Next cheap uncut support (level 1 or higher): a second Elemental Armament I or Lightning Attunement for the Herald.
- **Arcane Parry has empty sockets: Brutality I + Life Leech I.** Arcane Wave is a physical hit from the main hand (Blood Beak). Neither support has a reservation multiplier in PoB's data, so Spirit should stay at 30. PoB can't score the wave.
- The rest fit only skills whose sockets are already full. Infernal Empowerment fits Intimidate, and Charge Profusion fits Rending Dash.

## War Banner's second socket: Prolonged Duration I (2026-12-20)
- At level 6 a placed banner lasts 10 seconds and gives 25% more attack damage, 25% attack speed and 50% accuracy. It costs 100 Glory, and Glory from hitting Uniques is halved. **Prolonged Duration I (red) makes it 13 seconds.**
- **Move the copy from Parry.** Bloodied Blade spends Parried right after the parry, and Miracle Fang already adds 1 second to it. The fight sim's 2.8 second window counts neither Fang nor this support.
- Fill Parry's free socket with the second spare Brutality I (Parry hit 192 → 229 in PoB).
- Alternatives that need an uncut: Glorious Carnage (red, tier 1, +1 Glory per kill) for clear; Vitality I (red, tier 1, 1% life regeneration per second) for survival.
- Skip Precision I: PoB already shows 100% hit chance against a level 34 boss.
- None of the stash leftovers fit War Banner. The banner's own value isn't in the fight sim; these numbers are from the gem data.

## Is Bloodied Blade worth spending Parried on? Yes (2026-12-20)
Fight sim, level 34 save with the final layout, 2.8 second Parried window. Damage over the 10 seconds after a parry, against the same loop with no parry:

| What you do with Parried | Damage |
|---|---|
| Keep it, and only use skills that don't consume it | +10% |
| Bloodied Blade straight away | +30% |
| **Blade Conduit, then Bloodied Blade, then Sword Slash** | **+31%** |

- **Why:** consuming Parried puts you in Blood Stance, and the next Sword Slash fires a blood wave that always inflicts Bleeding: about 630 a second for 8 seconds, or 5,000 total. A plain Sword Slash with the +50% hits for about 1,100. The 50% also still applies to Bloodied Blade's own two strikes.
- The next press after Bloodied Blade has to be Sword Slash, or the Blood Stance payoff is lost.
- Windows of 2.8 to 5.5 seconds give the same order over 6 and 10 seconds. Over 20 seconds, squeezing in Sword Slashes before Bloodied Blade gains 1 to 2.5% at most.
- **Opener, corrected 2026-12-20:** Charged Slash (Shock) → Intimidate → Parry → **Bloodied Blade → Sword Slash**. Blade Conduit goes before the parry or after that Sword Slash, never in between. This replaces every earlier boss order in this file.
- **Why:** the first hit after a parry probably removes Parried, whichever skill it is. Greentusk's "Hits do not remove the Parried Debuff" (in PoB's data) only makes sense if hits normally do. The table above comes from a sim that keeps Parried until a consuming skill lands, so its Blade Conduit row is wrong under that rule. Not tested in game.
- **Re-run with the first hit ending Parried** (level 34, Rapid Attacks I on Sword Slash, first 10 seconds): no parry 25,166; Bloodied Blade then Sword Slash 30,115 (+20%); Blade Conduit first 24,907 (-1%, the parry is wasted); Blade Conduit between the two 25,560 (+2%, Blood Stance is lost). Under the old rule the two best orders were within about 1%, so Bloodied Blade first is right either way.
- The sim doesn't count Shocked Ground, and it treats the boss as Bleeding for the full 8 seconds.

## Upgrade priorities for new uncuts (level 34, 2026-12-20)
Sword Slash, Bloodied Blade and Blade Conduit carry the boss fight, and both gem skills are already 9 (the cap until level 36). In the fight sim, no other single level 9 upgrade moves boss damage by even 1%, so these go to clear and utility.

**Uncut skill gems**
1. Any level 5 to 8 → **Galvanic Rounds** (tier 5), which opens set III. RF has no crossbow skill yet. Don't spend a 9 on it unless nothing lower drops.
2. Level 9 → **Charged Slash** 8 → 9 (+6% hit): set II's main clear skill. First because RF's goal is a full screen clear from it.
3. Level 9 → **Intimidate** 6 → 9: its shockwaves hit 21% harder (62% → 75%) in both sword sets, which the sim doesn't count. Mana cost goes from 33 to 42.
4. Level 9 → **Rending Dash** 7 → 9 (+13% hit).
5. From level 36, level 10s → Bloodied Blade, then Blade Conduit (+5 to 6% each), then Charged Slash.
- Don't unlock: Gladiator's Prowess (−0.5% woven in), Cyclone (−11%), Engage, Perforate, Haemorrhage. Echoing Strikes needs Frenzy Charges. Rending Dash makes them on kills, but Bloodied Blade spends them too, so it's a possible later clear pick and not a priority.

**Uncut support gems, level 3** (each also cuts any lower tier; use level 2s where the tier allows)
1. **Elemental Armament II** (tier 2) → Blade Conduit (hit 1160 → 1209), which frees Elemental Armament I for Herald of Thunder.
2. **Brutality II** (tier 2) → Rending Dash, replacing Life Drain (+25% damage per PoB).
3. **Lasting Shock** (tier 2, green) → Galvanic Rounds, once it's unlocked. The spare Rapid Attacks I fills its other socket.
4. **Glorious Carnage** (tier 1) → War Banner, only if RF wants more banners while clearing. It would replace Magnified Area I.
- Chaos Attunement on Sword Slash is the only real tier 3 upgrade (+2% boss damage over Close Combat I), but it's a third blue support and Int is 12. Revisit at about 17 Int.

**Uncut spirit gem:** Herald of Blood, see the last section.

## Pack rotation, set II (2026-12-20, from the skill text; the sim doesn't score clear)
1. **Rending Dash** in. Each enemy it kills gives a Frenzy Charge.
2. **Blade Conduit** in the middle of the pack: Shock, plus Shocked Ground for 4 seconds.
3. **Bloodied Blade**, held, for Ready Stance.
4. **Charged Slash** from Ready Stance: the spin plus 5 lightning projectiles that chain 3 times.
5. Repeat 3 and 4 until Blade Conduit is back (6 seconds). Small packs only need 3 and 4.

- **Blade Conduit goes first because the readied Charged Slash can't Shock** (both its spin and its projectiles are flagged `never_shock`). Herald of Thunder needs a Shocked kill, so Blade Conduit has to supply it.
- Don't put Blade Conduit between Bloodied Blade and Charged Slash. It isn't flagged to keep Ready Stance, so it probably drops it (unverified). Rending Dash is flagged to keep it.
- With a Frenzy Charge, Bloodied Blade explodes every enemy it hits and enters Blood Stance, not Ready Stance. **Unverified:** whether Charged Slash still spins from Blood Stance. If not, follow with Sword Slash.
- Bloodied Blade, Charged Slash and Blade Conduit are unbound, so they stay in whichever set is active. **Keep Rending Dash unbound too** (settled in the passive-tree thread, replacing the earlier advice to bind it to set II): it culls, so on bosses it should fire from set I with Cull the Hordes. To clear with set II's area passives after a Parry, start the pack with a skill bound to set II, or swap by hand.

### Is Herald of Thunder pulling its weight? (2026-12-20)
Shock chance per use against a normal level 34 enemy, per PoB: Charged Slash without Ready Stance 28%, **from Ready Stance 0%**, Blade Conduit's hit 11%, Sword Slash, Bloodied Blade and Rending Dash under 1%. So with only Bloodied Blade into Charged Slash, the Herald almost never triggers.
- What makes it work here is Blade Conduit's **Shocked Ground** (4 of every 6 seconds), not the nova hit. Kill enemies while they stand in it.
- With Blade Conduit on cooldown, one Charged Slash without Ready Stance is the next best Shock.
- Each trigger covers the next 2 attack hits, for bolts of 47% weapon damage at level 6. It goes to 3 hits at level 11 (character level 41).
- Keep it for now, since its 30 Spirit in set II has no other use yet. If bolts are still rare with Blade Conduit first, look at Herald of Blood (tier 4, 30 Spirit) with the next uncut spirit gem, since the build bleeds more than it Shocks.

## Third socket priorities (2026-12-20)
Bloodied Blade already has its third socket. Fight sim, level 34 save with the final layout.

| Order | Skill | Third support | Gain |
|---|---|---|---|
| Now, no orb needed | Sword Slash | Rapid Attacks I (owned) | **+5.1% boss.** RF confirmed in game (2026-12-20) that Sword Slash goes to 3 sockets on its own once any other skill has 3 |
| 1 | Charged Slash | Chain I (tier 1, green) | +1 bounce, -30% damage after the first bounce. Replaces the earlier Close Combat I pick: RF wants the bolts to bounce more and further |
| 2 | Blade Conduit | Lightning Attunement (tier 1, green) | Hit 1160 → 1325, about +1% boss, more Shock and clear |
| 3 | Intimidate | Infernal Empowerment (owned) | Empowered kills combust. Not scored |
| 4 | Rending Dash | A Brutality | Hit +19 to 25%, tiny on bosses |

- Charged Slash is ahead of Blade Conduit (2026-12-20) because RF uses it constantly for clear. Blade Conduit is still about 1% better on bosses.
- Not on Blade Conduit: Cooldown Recovery I or Close Combat I. Both lower the fight score by about 3%, probably from the extra mana.
- Skip Parry, Arcane Parry, War Banner and Herald of Thunder.
- **First Greater Jeweller's Orb (4 sockets) → Bloodied Blade with Open Wound.** Sword Slash may follow to 4 the same way (unverified).

**Open Wound** (tier 1, red: enemies bleeding from the skill take 15% more physical damage from all sources) is the best next support cut. On Bloodied Blade in place of Brutality II it's worth about +5% over the 8 to 10 seconds after a parry and +1.3% over 20 seconds with one parry. As a fourth support it's about +9% and +5%. Estimate: added to a copy of the sim by hand, assuming 90% of the damage is physical and that Bloodied Blade's explosion bleed carries it.

## Charged Slash: more bounces, further away (2026-12-20)
RF's complaint is reach, not damage. A bolt only chains to an enemy within about 6 metres (PoE2 wiki), so more chains is the way to reach further. Base is 3 chains.
1. **Volt** (tier 2, green) replaces Lightning Attunement: 4 charge per metre moved, up to 40. At full charge (10 metres), +1 chain and 40% of damage gained as Lightning. Mana cost +20%.
2. **Chain I** (tier 1, green) in the third socket: +1 chain every time, 30% less damage after chaining. Take it out first if later bounces stop killing.
- Final set: Elemental Armament II, Volt, Chain I. That's 5 chains on the first slash into a pack and 4 if RF hasn't moved.
- Skip Chain II (+2 chains, -50%), Projectile Acceleration (speed only) and Ricochet I (terrain only).
- PoB accepts all of these on Charged Slash but doesn't show the extra chains, so they need an in-game tooltip check. The passives that give lightning skills a chance to chain are more than 22 points away.

### Goal: full screen clear from Charged Slash (RF, 2026-12-20)
- **Quality is the best upgrade: 0.1 chains per 1%, so +2 chains at 20% with no damage penalty** (PoB data). The gem is at 0%. The PoE2 wiki says a Gemcutter's Prism adds 5% (older guides say 1%), so 2 prisms per chain. All prisms go here.
- Order: Volt, prisms, Chain I with the next Jeweller's Orb, level 9 uncut, then Multishot II (tier 2: +2 bolts, -25% damage, -20% attack speed) if it ever gets a fourth socket.
- With the first four, 5 bolts chain 7 times instead of 3: up to 40 hits per slash instead of 20. Each chain needs another enemy within about 6 metres, and the bolts only come from Ready Stance.
- To test later: Echoing Strikes (tier 9, 11.2 second cooldown, needs a Frenzy Charge). Charged Slash is tagged Strike, but whether the afterimages throw bolts is unconfirmed.

## Level 10 uncut spirit gem → Herald of Blood (2026-12-20)
Cut a 4th spirit gem, don't upgrade. **Herald of Blood 10** goes on set I (replacing Arcane Parry) and set III. Needs character level 36, 37 Str and 37 Dex.
- **Attrition is out.** RF kills bosses fast, and earlier notes here had it at double its real value. It's 1% more hit damage per **2** seconds (PoB stat text), so the average over a fight is about 1% at 5 seconds, 2.5% at 10, 5% at 20 and 15% at 60. The full 49% takes 98 seconds. Only worth it again if fights regularly run past 30 seconds.
- Herald of Blood 10: 16% increased bleed magnitude, and enemies with Blood Loss explode on death (PoB hit about 190, plus 15% of their Blood Loss). Bleed is about 5,000 of the 30,115 damage in the 10 seconds after a parry, so up to about +2.5% on bosses by hand. It gains most from the two-handed bleed set and from Blood of the Arena (Pit Fighter), which makes every physical hit cause Blood Loss.
- Herald of Ash is weak for now: it needs overkill of 20% of an enemy's life. A normal level 36 monster has about 920 life, and one Charged Slash hit is about 235.
- Upgrades compared: War Banner 6 → 10 only gains area (radius 47 → 51). Arcane Parry 5 → 10: wave 158% → 217%, mana leech 6% → 7%. Herald of Thunder 6 → 10: bolts 47% → 62%, but it needs 65 Dex (RF has 57).
- Spirit per set (30 each, 61 total): I = War Banner + Herald of Blood; II = War Banner + Herald of Thunder; III = War Banner + Herald of Blood.
- Cost: Arcane Parry's 4 seconds of mana leech after a parry. Put it back in set I if mana runs dry on bosses.
- **Fast kills:** War Banner (25% more attack damage, 25% attack speed, 10 seconds) is worth far more than this slot. Fill Glory on the last pack and place it as the boss starts. Unverified: whether Glory carries into the boss room.
- RF hasn't confirmed Herald of Thunder is lit in set II, which would prove Spirit is counted per set.

## Frenzy Charges and Combat Frenzy (2026-12-20)
RF's two starter builds paired Herald of Blood with Combat Frenzy. **A Frenzy Charge is a parry without parrying:** Bloodied Blade spends it to explode on every enemy it hits and enter Blood Stance, so Sword Slash lands its blood wave bleed.
- **Combat Frenzy** (tier 8, 30 Spirit): a charge on Freeze, Electrocute or Pin, every 7.1 seconds at level 10. RF inflicts none of these. It needs 65 Dex at level 10 (RF has 57). The starter version puts the Pin support on Rending Dash.
- Skip it for now and keep Herald of Blood. Revisit for long bosses, bosses RF can't parry, or the two-handed bleed set, once RF has 65 Dex and Pin (tier 1, green) on Rending Dash.
- Rending Dash already gives a charge per kill, so packs don't need Combat Frenzy.
- **Free version:** kill something with Rending Dash just before the boss (charges last 15 seconds by default in PoB), open with Bloodied Blade → Sword Slash, and save the parry for when that bleed ends (8 seconds). Only the strongest bleed counts.
- **Skip Blood Rage.** It spends all Rage, which is worth up to +31% damage on Sword Slash.

Scratch copy of the sim, first hit ends Parried, Rapid Attacks I on Sword Slash:

| Case | 10s | 20s | 40s |
|---|---|---|---|
| No parry | 25,166 | 51,335 | 102,009 |
| No parry, start with 1 charge | 29,925 | 56,094 | 106,768 |
| Parry | 30,115 | 56,284 | 106,958 |
| Parry + a charge every 7.1s (best case for Combat Frenzy) | 29,666 | 60,893 | 122,556 |
| No parry + Blood Rage (0.6s cast, at 20+ Rage) | 21,750 | 48,184 | 101,930 |

The Combat Frenzy row assumes every Pin lands and doesn't charge for the time spent on Rending Dash, so the real gain is lower.

## Herald of Blood supports (level 40 save, 2026-12-20 23:17)
RF is cutting Herald of Blood 10 now, in place of Arcane Parry. **Supports: Magnified Area I (blue, tier 1) + Brutality I (red, moved from Arcane Parry).**
- Explosion hit per PoB, one support at a time, base 311: Deadly Herald +33%, Brutality II +29%, Brutality I +22%, Chaos Attunement +22%, Lightning Attunement +18%, Close Combat I +13%. Magnified Area I adds 35% area.
- **Deadly Herald costs 20 extra Spirit.** RF has 72, and War Banner + Herald of Blood use 60, so it doesn't fit.
- Third socket: Chaos Attunement (blue, tier 3). All green and blue: Lightning Attunement instead of Brutality I.
- If mana runs short without Arcane Parry's leech: Clarity I (blue, 30% increased mana regeneration, 10 Spirit) instead of Brutality I.
- The supports don't change the 16% bleed bonus, so they only help clear.
- **Attributes at level 40:** Str 68, Dex 64, Int 27. There were 14 red supports, which need 70 Str, so one may be disabled. After this swap it's 13 reds (65). Room for about 6 more greens and 3 more blues, counting Magnified Area I.
- Level 40 layout in the save: Sword Slash 10 [Close Combat I, Brutality II, Rapid Attacks I], Bloodied Blade 10 [Rapid Attacks I, Rage I, Brutality II], Charged Slash 10 [Lightning Attunement, Elemental Armament II, Volt], Blade Conduit 9 [Elemental Armament II, Elemental Penetration], Rending Dash 10 [Brutality II, Cooldown Recovery I], Intimidate 9 [Raging Cry, Tireless], War Banner 9 [Magnified Area I, Prolonged Duration I], Herald of Thunder 6 [Elemental Armament I], Parry 10 [Steadfast I, Brutality I].

## 102 Spirit layout (level 42 save, 2026-12-21 00:17)
**All sets: War Banner + Herald of Blood + Herald of Thunder** (90 of 102). RF owns all three. Both Heralds matter most in set II, where packs die. This replaces the earlier per-set lists.
- Herald of Blood 10 has no supports in this save: add Brutality I (from Arcane Parry; 13 reds need 65 Str, RF has 68) and Magnified Area I. Herald of Thunder has room for Lightning Attunement next to Elemental Armament I.
- Arcane Parry stays out, and Clarity isn't needed. In the sim, endless mana adds 0% to the boss loop and at most about 2% over 10 to 40 seconds with Blade Conduit and Intimidate woven in (274 mana, 20.8 a second).
- On fast bosses the third slot adds almost nothing.
- At 110 Spirit: Deadly Herald on Herald of Blood (+20 Spirit, +33% explosion hit).
- Next uncut spirit gem: Combat Frenzy for set I, only for bosses over 20 seconds, with Pin on Rending Dash. RF has 64 Dex: level 9 needs 57, level 10 needs 65.
- Without Blood Hide (42 Spirit), about 60 is left: War Banner + Herald of Blood. That makes Titanrot workable for physical bosses.

## Herald supports, socket by socket (level 42 save, 2026-12-21)
Replaces the earlier Herald of Blood support picks. Scored against normal level 42 pack monsters, because the Heralds fire on kills.

| Gem | Socket 1 | Socket 2 | Socket 3 |
|---|---|---|---|
| Herald of Blood | Magnified Area I (blue, +35% area) | Lightning Attunement (green, +30%) | Chaos Attunement (blue, tier 3; +53% with Lightning Attunement) |
| Herald of Thunder | Elemental Armament I (red, owned) | Lightning Attunement (green; +48% for the pair) | Elemental Focus (blue, tier 3; about 25% more on top, by hand) |

- Cut now: 2x Lightning Attunement and 1x Magnified Area I (all tier 1). Brutality I (+22%) fills in on Herald of Blood until then.
- Attributes with the two-socket setup: 12 red (60 of 68 Str), 8 green (40 of 64 Dex), 3 blue (15 of 27 Int). Both third sockets take blue to 25.
- **Deadly Herald at 110 Spirit needs a third socket.** With Lightning Attunement and Magnified Area I it's +75%. In place of Lightning Attunement it's only +36% against +30%.
- Elemental Penetration on Herald of Thunder is +43% against a boss but 0% against normal monsters. Concentrated Area is +36% on Herald of Blood but halves the area.
- If only one gets done, do Herald of Blood first. Herald of Thunder needs a Shocked kill.

## Blood of the Arena supports (level 44 save, 2026-12-21 01:28)
RF took Pit Fighter. Blood of the Arena reserves no Spirit in PoB, and takes persistent buff supports, which nearly all cost Spirit. RF has 12 of 102 spare.
- **Now: Clarity I** (blue, tier 1, 10 Spirit): 30% increased mana regeneration. Small, but the Spirit is unused.
- Skip Precision I (10 Spirit): Sword Slash's hit chance is already 100% against a boss.
- At 110 Spirit: Vitality I (red, 20 Spirit, about 8 life a second) instead of Clarity I. It competes with Deadly Herald for the same Spirit.
- Cannibalism I costs 15 Spirit (2% of life on kill). Physical Mastery (blue, tier 5) costs none but only adds one level, about 1% more leech.
- Nothing available makes its Blood Loss bigger.
- **Herald of Thunder is level 10 now and needs 65 Dex. RF has 64, so it's probably disabled.**
- Herald of Blood has Magnified Area II and an empty socket. Herald of Thunder has Elemental Armament I and an empty socket. Lightning Attunement goes in both, Herald of Blood first.

## Next third socket: Blade Conduit (level 44 save, 2026-12-21 02:04)
Three sockets already: Sword Slash, Bloodied Blade, Charged Slash.
1. **Blade Conduit + Lightning Attunement** (tier 1, green): hit +23%, 1,114 → about 1,375 on a boss and 868 → about 1,070 on a normal monster. About +1% over a boss fight, by hand. It's the boss opener now (Shocked Ground before the parry) and a pack hit.
   - One uncut, two upgrades: move Charged Slash's Lightning Attunement here, and cut Chain I for Charged Slash.
   - Not Elemental Focus (+25%): the skill can't inflict Shock with it, and whether that also affects the Shocked Ground is unknown.
2. Herald of Blood + Chaos Attunement (tier 3, blue): about +18% explosion hit on top of Lightning Attunement.
3. Intimidate + Infernal Empowerment (owned): not scored.
4. Rending Dash + Close Combat I (tier 3, green): +13% hit.
- RF has since added Lightning Attunement to both Heralds and Clarity I to Blood of the Arena. Blade Conduit and Intimidate are level 10. Still 64 Dex, so Herald of Thunder 10 (65 Dex) is probably off.
