# Open tests and questions

Things the build leans on that nobody has checked in game, in order of how much depends on the answer. When one is answered, move it to `decisions.md` with the date and fix the docs that relied on it.

## Quick checks in game
| # | Test | How | What it decides |
|---|---|---|---|
| 1 | Is Herald of Thunder on? | Look at its buff icon. It needs 65 Dexterity. RF had 64, and after refunding passives on 2026-12-21 has 79, so it should now be on in every set | Whether 30 Spirit is doing anything |
| 2 | Does the first hit after a parry remove Parried? | Parry, hit once with Sword Slash, watch the Parried icon | The rule that nothing goes between Parry and Bloodied Blade |
| 3 | Does Parried last through Intimidate? | Parry → Intimidate → Bloodied Blade. Does it still explode and enter Blood Stance? | Whether Intimidate goes after or before the parry |
| 4 | Which attacks does Intimidate empower? | Same sequence; watch which hits release shockwaves | The same, and the Ruby jewel pick |
| 5 | Does the grenade totem keep firing after a swap? | Place Mortar Cannon from set 3, swap to set 1, watch | Whether the crossbow is worth keeping in set 3 |
| 6 | Does the totem keep set 3's passives? | Count grenades per volley in set 3, swap to set 1, count again (Cluster Bombs adds one) | Whether set 3's banked points go into grenade nodes |
| 7 | Does Shocked Ground keep a boss Shocked? | Blade Conduit under a boss; watch the Shock icon | Blade Conduit as the opener in place of Charged Slash |
| 8 | Does Glory carry into a boss room? | Fill it on the last pack, then enter | Opening every boss with War Banner |
| 9 | What does an Echo do? | With Spirit of Daresso, watch for a full free repeat of Sword Slash | Its value: about +9% if it is a full repeat |
| 10 | How many times do Charged Slash's bolts chain? | Compare the gem tooltip with and without Volt or Chain I | The full screen clear goal |
| 11 | Do stances survive a set swap? | Enter Ready Stance in set 1, swap to set 2, use Charged Slash | Chaining across sets |
| 12 | Can Blood Beak's rune be overwritten while corrupted? | RF changed it from Lesser Iron to Storm between saves, so probably yes. Confirm | Future rune upgrades |
| 13 | Does Blood Stance count as Ready Stance? | Parry, Bloodied Blade, Sword Slash, about 15 times, and watch for a repeated Sword Slash. Spirit of Daresso gives a 20% chance from Ready Stance only | About half of Balanced's boss gain (+142% or +67%), and whether Initiative or Flash Storm is the better buy |

## Numbers to look up in game
- The weapon set point maximum. The level 90 plan assumes 30 for each set, from PoB's own count.
- What the passive tooltip leaves out: it doesn't list every skill a node affects. Compare gem tooltip damage between sets instead.

## Questions for RF
- Does set 3 stay a crossbow totem, or become a defensive sword set for the parry? The comparison is in `build.md`, "Set 3".
- Heavy Swing, then Heft, on Sword Slash: yes or no?
- Has the Spires of Deshar shrine been claimed?

## Next revision of the endgame plan
- **Give survivability a bigger share.** The search weighed global nodes 45% boss, 30% clear, 25% toughness, and the result gains only 14% toughness by level 90. RF wants all three.
- Fit Initiative in ahead of Prolonged Assault (see the plan's "Known gap"), then check the other Ready Stance nodes with those settings on.
- Look at Wasting (51213): 8 more points after Prolonged Assault, about +12% boss damage, passing a jewel socket. Comes after Unexpected Finesse and Initiative.
- Take Inspiring Leader (+25% elemental resistances near a banner) if gear can't cap resistances.
- Re-run with better weapons at each milestone.

## Fixes the app needs
- `sequence.lua` keeps Parried until a consuming skill lands. If test 2 says any hit removes it, fix that.
- The app never sets "enemy is Bleeding", so passives against bleeding enemies score 0.
- Intimidate's shockwaves, War Banner, Mortar Cannon and Spirit of Daresso aren't scored.
