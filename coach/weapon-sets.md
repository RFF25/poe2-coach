# Weapon sets for Mithrilborne (Master at Arms)

Exact text comes from PoB-PoE2 v0.26.0 data (`src/TreeData/1_0/tree.lua`, `src/Data/Gems.lua`). Lines marked **unverified** are reasoning that still needs an in-game check or a Combat lab test.

## How the mechanics work
- **Skills are bound to sets.** In each skill gem's details, tick set I, II or III. Using a skill bound to another set swaps to that set automatically, so you rarely press the swap key yourself.
- **Weapon-set passives** are nodes allocated to one set only. They work only while that set is held. Each set has its own pool (poe2db: "dedicated Passive Skill Points that can be allocated differently in each Weapon Set"). Filling set I's pool costs set II nothing.
- **An item can be equipped in only one set.** The same two swords cannot sit in sets I and II at the same time. Players have asked for this since 2024 and it hasn't been added.
- **Manifold Master** (taken): "Gain an additional Weapon Set. Select 1 free Weapon Mastery for each Weapon Set. Martial Weapons have 20% reduced Attribute Requirements. 6 Passive Skill Points become Weapon Set Skill Points."
- **The Weapon Masteries** are free, one per set, and active only on that set. The ones that matter here:
  - Determination: Intimidate enemies in your Presence on kill. Parried Debuff lasts +1 second. Strikes are Vampirically Boosted once every 6 seconds.
  - Conviction: Physical Hits are Lucky. Final Strikes can be performed twice in succession. 20% of Blood Loss is Leeched as Life on Killing Blow.
  - Ruin: Strikes deal Splash Damage. Generate 1 Glory on kill. Warcries Empower an additional Attack.
  - Bombardment: Repeatable Attacks get a 20% chance to Repeat again. Projectiles have 50% additional chance to Chain. +1 Poison.
  - Pinpoint: 20% increased Cooldown Recovery Rate. 20% more Ignite duration. 20% less Movement Speed Penalty from using Skills while moving.
  - Malice and Consideration fit this build less.
- **Unverified across a swap:** whether Ready or Blood Stance and charges survive it, and how long the swap takes. Until tested, keep each combo chain inside one set.

## While leveling (one good pair of swords)
| Set | Weapons | Mastery | Set passives |
|---|---|---|---|
| I · Duel | Your good dual swords, with every damage skill bound here | Determination | Move every sword-only node here: sword damage, dual-wield nodes, bleed, parry. That frees global points for life and resistances. |
| II · Crossbow | The Dyad Crossbow you own | Bombardment | Projectile and crossbow nodes. Only nodes this set uses. |
| III · Spare | Empty for now. Later, two cheap vendor swords with "Adds # to # Lightning Damage" | Ruin | Fill it once real swords go here. |

The main gain while leveling is moving sword-only nodes from the global tree into set I's pool. You get the same power for fewer global points. Masteries are free, so pick all three now.

## The plan: three sets, three jobs (once you own a second pair)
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
