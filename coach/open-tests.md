# Open tests and questions

Things the build leans on that nobody has checked in game, in order of how much depends on the answer. When one is answered, move it to `decisions.md` with the date and fix the docs that relied on it.

## Quick checks in game
| # | Test | How | What it decides |
|---|---|---|---|
| 1 | Is Herald of Thunder on? | Look at its buff icon. It needs 65 Dexterity. RF had 64, and after refunding passives on 2026-12-21 has 79, so it should now be on in every set | Whether 30 Spirit is doing anything |
| 2 | Does the first hit after a parry remove Parried? | Parry, hit once with Sword Slash, watch the Parried icon | The rule that nothing goes between Parry and Bloodied Blade |
| 3 | Does Parried last through Intimidate? | Parry → Intimidate → Bloodied Blade. Does it still explode and enter Blood Stance? | Whether Intimidate goes after or before the parry |
| 4 | Which attacks does Intimidate empower? | Same sequence; watch which hits release shockwaves | The same, and the Ruby jewel pick |
| 7 | Does Shocked Ground keep a boss Shocked? | Blade Conduit under a boss; watch the Shock icon | Blade Conduit as the opener in place of Charged Slash |
| 8 | Does Glory carry into a boss room? | Fill it on the last pack, then enter | Opening every boss with War Banner |
| 9 | What does an Echo do? | With Spirit of Daresso, watch for a full free repeat of Sword Slash | Its value: about +9% if it is a full repeat |
| 10 | How many times do Charged Slash's bolts chain? | Compare the gem tooltip with and without Volt or Chain I | The full screen clear goal |
| 11 | Do stances survive a set swap? | Enter Ready Stance in set 1, swap to set 2, use Charged Slash | Chaining across sets |
| 12 | Can Blood Beak's rune be overwritten while corrupted? | RF changed it from Lesser Iron to Storm between saves, so probably yes. Confirm | Future rune upgrades |
| 13 | Does Blood Stance count as Ready Stance? | Parry, Bloodied Blade, Sword Slash, about 15 times, and watch for a repeated Sword Slash. Spirit of Daresso gives a 20% chance from Ready Stance only | About half of Balanced's boss gain (+142% or +67%), and whether the Initiative group goes GLOBAL or SET 2 (it helps packs either way). **Run it before milestone M2 (about level 55)** |
| 16 | Intimidate bound to set 2 only, cast before the parry | Set 2's Ruin mastery should empower one more attack, and Parry swaps back to set 1 before anything else. Check that the empowers last until the boss swings, and whether Parry uses one up | Whether Intimidate moves to set 2 only. Cast after the parry from set 2, it would swap sets between Bloodied Blade and Sword Slash, so don't |
| 17 | Determination instead of Ruin on set 2 | **RF has Determination on set 2 now** (save of 2026-12-22 02:01); not yet said whether it stays. First, with Ruin on: in a spread-out pack, do enemies a step outside Charged Slash's spin take damage? If they clearly do, splash is pulling its weight and Ruin stays. If not, check what changing a mastery costs, then clear a few maps with each | Which set 2 mastery to keep. See decisions.md, "Conviction on set 1, Ruin on set 2" |
| 18 | Does Life Recovery rate speed up the life flask? | In set 3, read the life flask's healing per second or duration before and after taking Hale Heart (SET 3) | If not, Hale Heart's 3 points go to the flask charges path (+40 a second) or Knight of Chitus |
| 15 | Does Echoing Strikes copy Charged Slash's spin and bolts? | Cut it from a spare level 11 uncut skill gem into Mortar Cannon's slot. Blade Conduit, hold Bloodied Blade, Rending Dash, Echoing Strikes, Charged Slash. Watch for extra spins and bolts, then try a lone rare | Whether Frenzy gets a real use in packs |
| 19 | Does Blood Beak grant Parry from the off-hand? | RF thought only Viper Needle might (2026-12-22). GGG's character data still listed Parry with the Kopis and Blood Beak in hand (save of 02:01), so probably yes. Put Blood Beak in the off-hand and look for Parry in the skill list | If not, Viper Needle stays: the two tie on damage, and the boss opener needs the parry |
| 20 | How much does Igniferis's Warmth aura heal? (It costs no Spirit: RF, 2026-12-23) | Get hurt and watch life jump every 4 seconds (about 238 by hand) | Whether Igniferis replaces Viper Idol |
| 21 | Does Herald of Blood still explode with Venopuncture on? | The ring makes bleeding enemies shatter when killed. Clear a pack and watch for the blood explosions | Whether Venopuncture stays on for packs |
| 22 | Does RF's stun bar last from the parry until the first Sword Slash lands? | No gem needed to check. Parry a boss, play the normal sequence, with and without Intimidate, and see whether the bar is still showing when Sword Slash hits. RF hasn't found the bar yet, and no source says where it is | Before level 64: whether Retaliate II or Close Combat II gets Sword Slash's fourth socket |
| 24 | Does Efficiency II fix mana in packs? | Spam the pack loop without the mana flask | If yes, done. If no: Mana Leech for Rage I (`build.md`, Mana) |
| 27 | How much Rage does RF have on reaching the next pack? | Look at the Rage number while clearing a map, best after Rage II is in and the helmet is swapped | Above 20: fine. Near 0: look at the Rage passives again (`endgame-plan.md`) |
| 25 | How often is Innervate up? | Put it on Blade Conduit in place of Close Combat I. Cast into packs and watch for its buff icon | Up most of the time: it stays, about +16% in packs. Rarely: Close Combat I goes back |
| 26 | Does Ancestral Advantage boost Sword Slash? | Only with a spare level 3. Put it in Bloodied Blade in place of Brutality II. Parry, Bloodied Blade, Sword Slash, and see whether Sword Slash looks or hits bigger | About +7% boss if its bleed gets the boost too, about -3% if not |

## Numbers to look up in game
- **Where RF's extra +5% to each element comes from.** Settled by RF's sheet on 2026-12-23: 29% cold and 17% lightning in Act 5, a -40% penalty plus 5%. Probably the three tests in Act 4's Halls of the Dead. `now.py` adds it by hand (`MISSED`). The 69% cold RF read earlier was a temporary buff.
- Do set 3's flask passives count on a flask drunk behind the shield? After taking Desperate Times (SET 3), compare the flask's healing in set 3 and set 1 below 35% life.
- The weapon set point maximum. The level 90 plan assumes 30 for each set, from PoB's own count.
- Can a Greater Essence go on an item level 52 sword? One forum report says a greater essence worked on an act 2 item; one guide says item level caps it (2026-12-22).
- Does one whetstone add more to a blue sword than a yellow one? Older guides say 2% against 1%; a newer one says rarity no longer matters. Use one on the blue Kopis and read the quality.
- How much quality one Blacksmith's Whetstone adds to a rare sword. One web source says 1%, so about 20 for the full 20%; the wiki blocked the check (2026-12-22). Use one on the Kopis and read the quality.
- What the passive tooltip leaves out: it doesn't list every skill a node affects. Compare gem tooltip damage between sets instead.

## Questions for RF
- Is there a Merchant's Tab under Manage Shop at Ange? If not, any old Premium tab or leftover points? (`selling.md`)
- What should go in Mortar Cannon's skill slot, now that the shield is in set 3?
- Heavy Swing, then Heft, on Sword Slash: yes or no?
- Has the Spires of Deshar shrine been claimed?
- Concentrated Area on Sword Slash: does the tooltip damage go up about 30%, and is the shorter reach a problem?

## Next revision of the endgame plan
- **Build it around Igniferis** (RF's core amulet since 2026-12-23), once test 20 passes. Find Spirit for Vitality II, cover the Strength an amulet usually gives, and check whether "% of life" regeneration passives now earn their points. The plan still assumes a normal amulet. Candidates, by hand:
  - **In the Thick of It** (35028): regenerate 2.5% of life a second while surrounded (5 enemies within 3 metres). 3 points in SET 3 through 11257 and 22556: about 67 life a second now, 135 at 2,000 life. In SET 1, SET 2 or GLOBAL it takes 5 points, through armour passives: about 50 now, 100 at 2,000 life.
  - One point each in SET 3: 39759 (10% increased rate) and 14926 (0.2% of life).
- A guide site (poe2duelist.com, 2026-12-18) also says Blood Stance counts as Ready Stance. That supports test 13 but doesn't replace it.
- If test 13 fails, search again with Ready Stance off for Sword Slash. Flash Storm and Lightning Rod come back into play.
- Look at set 3 again when better gear or a new idea comes up. The totem's two unrun tests (does it keep firing, and keep set 3's passives, after a swap) only matter if the crossbow comes back.
- Weigh Battle Trance (+14 maximum Rage for 7 points, or +8 as an amulet anoint for none) against M3 and M4 points, now that Rage II keeps Rage full (`build.md`, Passive rules).
- Find Intelligence on gear, or drop a blue support: the plan still needs 30, and RF doesn't want passives on it.
- Find an answer to Bloodied Blade's mana cost with its level 90 supports (about 154 of 500). First candidates: Efficiency II (40% less, one socket), and mana on the belt and gloves. No weapon runes (RF). `build.md`, Mana.
- Re-run with better weapons at each milestone.

## Fixes the app needs
- `sequence.lua` may give Engage 1 Frenzy Charge where the data says 2 at gem levels 11 and 12 (from the Frenzy research, not checked).
- `sequence.lua` keeps Parried until a consuming skill lands. If test 2 says any hit removes it, fix that.
- The app never sets "enemy is Bleeding", so passives against bleeding enemies score 0.
- Intimidate's shockwaves, War Banner, Mortar Cannon and Spirit of Daresso aren't scored.
