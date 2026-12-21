# Gear, runes and defences

Current as of the level 47 save on 2026-12-21. RF compares gear better than the tool does, so use this for sockets, mechanics and what the build needs, not to rank every drop.

## Worn
| Slot | Item | Matters because |
|---|---|---|
| Main hand | **Blood Beak** (Slaughter Blade, corrupted) | 59% increased physical, +1 to all melee skills. Storm Rune |
| Off hand | **Viper Needle** (Slaughter Blade) | Added physical and lightning, 21% increased physical. Lesser Iron Rune. Makes the strongest bleed |
| Set 3 | **Rage Core** (Bombard Crossbow) | Grenade skills fire one more projectile. Two empty sockets |
| Body | **Blood Hide** (Scale Mail) | +42 Spirit, some fire and cold resistance |
| Helmet | Wings of Caelyn (unique) | Rage on melee hit |
| Spare body | Titanrot Cataphract | For physical bosses only: boss physical hits drop by about a third, but fire and cold hits hurt more and 42 Spirit goes |

## Runes
- The Storm Rune in Blood Beak is right: about +1.1% in the boss sim and +2.8% on Charged Slash over Lesser Iron.
- Keep physical in Viper Needle. Storm there lowers Sword Slash and Bloodied Blade.
- **Upgrade to watch for:** a regular Tempered Rune beats Storm in Blood Beak, and is the upgrade for Viper Needle too. Greater versions later. From about level 50: Perfect Storm, Farrul's Rune of the Hunt for bosses, Saqawal's Rune of the Sky for the lightning theme.
- A socketed rune can be overwritten, which destroys the old one. It can't be taken out.
- "Bonded" lines on runes do nothing for a Duelist.
- Current rune values are in `.advisor/planner/Data/ModRunes.lua`. The copy under `.advisor/pob` is older.

## Jewels
One socket so far, on the way to Spirit of Daresso.
- It holds a Ruby: Empowered Attacks deal 18% increased damage. That beats the Emerald with 3% attack speed as long as Intimidate's empowered hits land on Bloodied Blade and Sword Slash, which is test 4 in `open-tests.md`.

## Defences: the build's weak side
- 851 life, 388 armour, 416 evasion at level 47.
- Resistances are about 10 to 15% each. PoB lists them about 30 lower (fire −19, cold −15, lightning −20) because its importer always applies the endgame penalty.
- The tree has almost no defence. The level 71 dual-sword build RF compared against has six defensive passives.
- In order: resistances on the rings, boots and belt, which cost no passives; then Saqawal's Hide (3 points); then the endgame plan's defence step.
- **Unclaimed on 2026-12-20:** the shrine in the Spires of Deshar (Act 2), +10% lightning resistance for good. Check that RF has taken it.
- Sustain comes from Pit Fighter's leech, Conviction's leech on kill, and life per hit and per kill on the swords.
