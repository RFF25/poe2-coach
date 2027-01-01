# Open tests and questions

Things the build leans on that nobody has checked in game, in order of how much depends on the answer. When one is answered, move it to `decisions.md` with the date and fix the docs that relied on it.

## Quick checks in game
| # | Test | How | What it decides |
|---|---|---|---|
| 29 | Does Sword Slash count as moving? | RF sees a small step, straight after walking in Bloodied Blade's Ready Stance. In PoE 1 you are stationary the instant you stop (poewiki). No test without a "while moving" passive or item, so check when one turns up | Whether Battle Dance beats Unexpected Finesse (`endgame-plan.md`, M4) |
| 28 | Does life hold up with Berserk on? | Both are in (RF, 2026-12-29). Fight at full Rage without the flask and watch life between Igniferis's 4-second heals. Expect about 118 a second healed after the drain. Check the shield too: the drain runs until Rage starts dropping | Whether Berserk stays or Herald of Thunder comes back (`build.md`, Spirit) |
| 2 | Does the first hit after a parry remove Parried? | Parry, hit once with Sword Slash, watch the Parried icon | The rule that nothing goes between Parry and Bloodied Blade |
| 3 | Does Blood Stance survive a shout? | Parry a boss, hold Bloodied Blade, press Intimidate while still holding, then Sword Slash. Does the blood wave still come out? | If yes, that's the new boss order, and Prolonged Duration can leave Parry. If no, keep Intimidate between the parry and Bloodied Blade, and check that Bloodied Blade still explodes |
| 4 | Which attacks does Intimidate empower? | Same sequence; watch which hits release shockwaves | The same, and the Ruby jewel pick |
| 7 | Does Shocked Ground keep a boss Shocked? | Blade Conduit under a boss; watch the Shock icon | Blade Conduit as the opener in place of Charged Slash |
| 8 | Does Glory carry into a boss room? | Fill it on the last pack, then enter. It should hold for 15 seconds after the last hit, then drop 2 a second (poe2db) | Opening every boss with War Banner |
| 9 | What does an Echo do? | With Spirit of Daresso, watch for a full free repeat of Sword Slash | Its value: about +9% if it is a full repeat |
| 10 | Does Charged Slash run out of bounces or damage? | Walk 10 metres to fill Volt, slash a big pack, and look at who is left: untouched at the edge, or hurt but alive | Untouched: bounces (`build.md`, More bounces). Hurt: damage, so no Chain supports |
| 11 | Do stances survive a set swap? | Enter Ready Stance in set 1, swap to set 2, use Charged Slash | Chaining across sets |
| 12 | Can Blood Beak's rune be overwritten while corrupted? | RF changed it from Lesser Iron to Storm between saves, so probably yes. Confirm | Future rune upgrades |
| 18 | Does Life Recovery rate speed up the life flask? | In set 3, read the life flask's healing per second or duration before and after taking Hale Heart (SET 3) | If not, Hale Heart's 3 points go to the flask charges path (+40 a second) or Knight of Chitus |
| 30 | Sandblast: how often is it up in a map, and does casting it leave War Banner's Glory alone? | Cut it from an uncut skill gem of level 13 or higher into the open slot. Run a map, casting whenever it's full, then a boss with both | Whether it keeps the slot |
| 31 | Does Blade Conduit's Shocked Ground fill Shock and Awe's Glory? | With Shock and Awe slotted, cast one Blade Conduit in a pack and watch its bar. 5 for each enemy means yes; a jump of 5 or 10 means only the hit counts | Shock and Awe over Sandblast in the open slot |
| 32 | Does Shattering Parry fully break a boss's armour, and does Prolonged Duration II lengthen Parried? | Both are on Parry now (version I of Prolonged Duration, which should give 2.6 seconds). Read the Parried time on its tooltip (2 seconds before). Then parry a map boss and look for the Fully Broken Armour icon under its life bar | Icon after one parry: +18% boss is real. After two: parry twice early. If the tooltip time doesn't change, Brutality I goes back |
| 33 | Does the build file mark passives on the atlas tree? | With our build picked on the passive tree (P), open the atlas tree and look at Divined Blessing. No restart needed: the log shows the game loaded the file with the atlas ids at 15:15 on 2026-12-31 | If yes, keep the `atlas` list current. If no, delete the list from `endgame-plan.json` and rebuild |
| 34 | Does Determination only Intimidate, or fire the skill? | In set 2, kill a pack without pressing Intimidate. Does its icon go on cooldown, or do shockwaves appear? | If either happens, the data reading is wrong: Intimidate goes back to both uses, with supports picked for automatic use (`build.md`, Warcries) |
| 35 | Does War Banner refill before it runs out on a boss? | Plant it at the start and keep fighting normally. Is the next one ready when the first ends? | If yes, skip Daresso's Passion. If often not, buy it (`build.md`, Open sockets on the utility skills) |
| 36 | Does Defensive Stance give Guard on every hold of Bloodied Blade? | Put it in for Rapid Attacks II. Look for a Guard layer over the life globe each time RF holds the skill, then run a map | If it refreshes each time and RF feels safer, it stays and Rapid Attacks II is out. If the slower swing annoys RF, swap back (`build.md`, Supports the sim scores at zero) |
| 37 | Does Salvo clear more of the screen? | Put it in for Lightning Attunement on Charged Slash, keep Volt. Run to a pack for 6 seconds, then slash. Do about 11 bolts come out, and do they find enemies? | More dead at the edges: it stays, and Dominus' Grasp is worth saving for. Bolts flying off into nothing: Lightning Attunement goes back |
| 19 | Does Blood Beak grant Parry from the off-hand? | RF thought only Viper Needle might (2026-12-22). GGG's character data still listed Parry with the Kopis and Blood Beak in hand (save of 02:01), so probably yes. Put Blood Beak in the off-hand and look for Parry in the skill list | If not, Viper Needle stays: the two tie on damage, and the boss opener needs the parry |
| 20 | How much does Igniferis's Warmth aura heal? (It costs no Spirit: RF, 2026-12-23) | Get hurt and watch life jump every 4 seconds (about 238 by hand) | Whether Igniferis replaces Viper Idol |
| 21 | Does Herald of Blood still explode with Venopuncture on? | The ring makes bleeding enemies shatter when killed. Clear a pack and watch for the blood explosions | Whether Venopuncture stays on for packs |
| 22 | Does RF's stun bar last from the parry until the first Sword Slash lands? | No gem needed to check. Parry a boss, play the normal sequence, with and without Intimidate, and see whether the bar is still showing when Sword Slash hits. RF hasn't found the bar yet, and no source says where it is | Before level 64: whether Retaliate II or Close Combat II gets Sword Slash's fourth socket |
| 24 | Does Efficiency II fix mana in packs? | Spam the pack loop without the mana flask | If yes, done. If no: Mana Leech for Rage I (`build.md`, Mana) |
| 27 | How much Rage does RF have on reaching the next pack? | Look at the Rage number while clearing a map, just before the dash | Usually above 20: leave it. Usually below: Rage II on Rending Dash in Heavy Swing's place (`build.md`, Which skill carries Rage) |
| 25 | How often is Innervate up? | Put it on Blade Conduit in place of Close Combat I. Cast into packs and watch for its buff icon | Up after most big-pack casts: it stays. Fewer than about one in five: Deliberation takes the socket |
| 26 | Does Ancestral Advantage boost Sword Slash? | Only with a spare level 3. Put it in Bloodied Blade for one boss in place of Efficiency II (Brutality II has left that skill). Parry, Bloodied Blade, Sword Slash, and see whether Sword Slash looks or hits bigger | About +7% boss if its bleed gets the boost too, about -3% if not |

## Numbers to look up in game
- **Which Act 5 reward is which in the download.** The import matched 48343 to +5% life and 55625 to +40 Spirit by elimination (2026-12-29). RF has both, so it only matters for another character.
- Do set 3's flask passives count on a flask drunk behind the shield? After taking Desperate Times (SET 3), compare the flask's healing in set 3 and set 1 below 35% life.
- The weapon set point maximum. The level 90 plan assumes 30 for each set, from PoB's own count.
- Can a Greater Essence go on an item level 52 sword? One forum report says a greater essence worked on an act 2 item; one guide says item level caps it (2026-12-22).
- Does one whetstone add more to a blue sword than a yellow one? Older guides say 2% against 1%; a newer one says rarity no longer matters. Use one on the blue Kopis and read the quality.
- How much quality one Blacksmith's Whetstone adds to a rare sword. One web source says 1%, so about 20 for the full 20%; the wiki blocked the check (2026-12-22). Use one on the Kopis and read the quality.
- What the passive tooltip leaves out: it doesn't list every skill a node affects. Compare gem tooltip damage between sets instead.

## Questions for RF
- Heavy Swing, then Heft, on Sword Slash: yes or no?
- Has the Spires of Deshar shrine been claimed?
- Concentrated Area on Sword Slash: does the tooltip damage go up about 30%, and is the shorter reach a problem?

## Next revision of the endgame plan
- **Build it around Igniferis** (RF's core amulet since 2026-12-23), once test 20 passes. Cover the Strength an amulet usually gives, and check whether "% of life" regeneration passives now earn their points. The plan still assumes a normal amulet. Candidates, by hand:
  - **In the Thick of It** (35028): regenerate 2.5% of life a second while surrounded (5 enemies within 3 metres). 3 points in SET 3 through 11257 and 22556: about 67 life a second now, 135 at 2,000 life. In SET 1, SET 2 or GLOBAL it takes 5 points, through armour passives: about 50 now, 100 at 2,000 life.
  - One point each in SET 3: 39759 (10% increased rate) and 14926 (0.2% of life).
- Look at set 3 again when better gear or a new idea comes up. The totem's two unrun tests (does it keep firing, and keep set 3's passives, after a swap) only matter if the crossbow comes back.
- With Igniferis core, weigh anointing Inspiring Leader (about 11 exalted) and spending its points elsewhere, against Honed Blade (`build.md`, Gear). Battle Trance as an anoint costs about 60 Chaos (2026-12-30).
- Weigh Battle Trance (+14 maximum Rage for 7 points, or +8 as an amulet anoint for none) against M3 and M4 points, now that Rage stays full, and worth more again with Berserk on (`build.md`, Passive rules and Spirit).
- Find Intelligence on gear, or drop a blue support: the plan still needs 30, and RF doesn't want passives on it.
- Find an answer to Bloodied Blade's mana cost with its level 90 supports (about 154 of 500). First candidates: Efficiency II (40% less, one socket), and mana on the belt and gloves. No weapon runes (RF). `build.md`, Mana.
- Re-run with better weapons at each milestone.

## Fixes the app needs
- `sequence.lua` may give Engage 1 Frenzy Charge where the data says 2 at gem levels 11 and 12 (from the Frenzy research, not checked).
- `sequence.lua` keeps Parried until a consuming skill lands. If test 2 says any hit removes it, fix that.
- The app never sets "enemy is Bleeding", so passives against bleeding enemies score 0.
- Intimidate's shockwaves, War Banner, Mortar Cannon and Spirit of Daresso aren't scored.
