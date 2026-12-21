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

Boss order to try: Blade Conduit (Shock + Shocked Ground) → Intimidate → Parry → Bloodied Blade → Sword Slash from Blood Stance, then the Bloodied Blade / Sword Slash loop with Intimidate and Blade Conduit on cooldown. Keep Charged Slash as the opener if Shocked Ground doesn't hold the Shock.

## What to cut, in order
1. Uncut skill gem 9 → **Blade Conduit**.
2. Uncut support gem 2 → **Elemental Armament II** (for Sword Slash).
3. Uncut support gem 1 or 2 → **Lightning Attunement** (a second copy, for Sword Slash).
4. Uncut skill gems 7 to 9 → raise **Bloodied Blade** (6), then Intimidate (6), Charged Slash (7), Rending Dash (7).
5. Leave War Banner and Arcane Parry for last. Their Spirit cost doesn't change, and the sim doesn't score them.

Still to fill in from RF: which skills are bound to set II in game, and the uncut gems in the stash (type and level).
