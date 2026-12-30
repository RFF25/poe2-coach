# Decisions log

Newest first. Each line says what was decided and why. Older detail, with the full sim tables, is in git: `git show 86cff2a:coach/weapon-sets.md` and `git show 86cff2a:coach/gems.md`.

"RF" means RF decided or confirmed it. The rest is coaching advice RF has seen but may not have confirmed.

## 2026-12-30
- **Basic Forgemarks: use or sell now, don't save them** (coach's advice, from guides, unchecked in game). One [guide](https://gamerblurb.com/articles/poe-2-forgemark-guide-how-to-use-forgemarks-10) says they stop at item level 64 and Upgrading ones at 35, so most new gear from level 71 on can't take them. The tooltip settles it. Best uses today: Raw Bloodstone on the Ruby's stun buildup, Crimson Iron on Empyrean Fang's 10% critical damage bonus (never its Strength, which Fate Veil needs). Fate Veil is item level 69: leave it alone. Greater and Perfect still wait for a keeper, or sell.
- **RF: be greedy on the second jewel.** RF would rather pay 2 to 3 exalted for a great one than 1 for an average one. It needs three of the top bonuses. Buying one brings the near socket forward. `endgame-plan.md`, M3.
- **The sim's boss bleed was 2.75 times too strong; fixed.** PoB rates a bleed as the strongest of about 22 hits, nearly always a critical one. RF's big bleed comes from one Sword Slash after a parry. Every boss number before this counted it that way, so bleed gains there are too high. Hits, packs and toughness weren't affected. `tools.md`.
- **The near jewel socket is out of the plan again,** a few hours after it went in, because of that fix. The Champion of Theopolis route comes first and the three Attack Speed passives are back. A full search found nothing more than about 2% better. `endgame-plan.md`, M3.
- **Don't chase bleeding duration** (RF's point, and the sim agrees). `endgame-plan.md`, M3.
- **Jewel bonuses ranked** (RF asked): swords, attack, critical damage bonus, melee. `endgame-plan.md`, Jewels.
- **Battle Dance stays out** (RF asked). RF moves during Bloodied Blade and Charged Slash, which the planner now counts. It comes back if Sword Slash turns out to count as moving. `endgame-plan.md`, M4.
- **Champion of Sarn moved ahead of Master of the Arena,** which stays locked without it. RF asked why it was on the path; the plan's order was wrong. The Next passive card now checks locks. The branch stays for its jewel socket. `endgame-plan.md`, M3.
- **What a two-hander would give, for information only** (RF asked; the core stays dual wield). Same skills, equally good weapons, and the one-hand and dual wield passives swapped for equal two-hand ones: about -18% boss and -40% clear at level 71, -24% and -43% at 90 (sim). Each hit is about 27% bigger and the bleed about 13%, but it swings a third slower and loses the second sword's hits and +skill levels. Without the respec: -37% and -56%. Not measured: a real two-hander build with its own skills and tree, which is what the meta runs.
- **RF: Spirit on the body armour is a must.** The coach suggested armour without it, giving up Herald of Blood as "about 1% of a pack". RF doubted that number and was right: the sim skips the herald's 20% Bleeding magnitude (about +4% boss) and its Blood Loss explosions. Details in `build.md`, Spirit.
- **Gear searches were too strict; fixed.** RF's body armour search came back empty. It made a new item beat the worn one's runes as well as its mods. Body Armour is still first (+33% toughness for a fair rare, level 71 save, sim). Ring 1 and boots follow, but Venopuncture stays. One attribute passive from Strength to Dexterity (105 and 71) lets RF wear every level 65 to 70 Strength and Dexterity body, which need 67 of each.

## 2026-12-29
- **Atlas: boss Waystones first, extra rares last** (coach's advice, from guide sites, unchecked in game). The guides open with 75% more rares; with defence the weak side, that waits for clean maps. Order in `atlas.md`.
- **Next gear to buy: Body Armour, not Ring 2** (coach's advice, level 68 save, sim, maps resistance penalty). The worn body is a level 37 piece. With 42 Spirit, 80 life, 25% cold and 25% lightning on the same base: +21% toughness and nothing lost. Ring 2 ranks higher in `trade.py`, but that doesn't count leech: without Wrath Eye it falls from 333 to 181 life a second, with -3% boss, for +16 to 23% toughness from a ring with three resistances. Levinstone there is now -9% toughness.
- **Critical Damage while Readied 38663 is the next GLOBAL point,** moved up from the end of the plan after RF asked whether 8% physical beats 20% crit damage. It doesn't: +1.2% boss against +3.1% (level 68 save, sim). `endgame-plan.md`, M2.
- **RF asked for a cheat sheet tab, so the app has What sells.** RF doesn't want to learn what every item and class needs. It replaces the table in `selling.md`, with numbers raised for map drops. Filler yellows go to a vendor when gold is short, because ten disenchanted ones only make a Regal, about 1 exalted.
- **RF: Smoke Inhalation is out of SET 1.** Two points for one effect, with a dead passive on the way. Attack Speed 63445 and physical damage 43843 replace it: the same boss damage in a long fight, about 4% more in the opening (sim). `endgame-plan.md`, M2.
- **The last three weapon set points are for now, not level 90.** RF had points to spend and saw no SET 1 path. The plan held them under M4, and the readout only shows the current stage. They moved to M2, unchanged. All three sets were checked to connect through the end of the plan. `endgame-plan.md`, M2.
- **Set 2's mastery is Determination, not Ruin** (RF took it on 2026-12-21 or 22 and asked for it in the plan now; coach agrees). A kill makes the pack around RF take 10% more damage from everything, Charged Slash's bolts included, and a Strike every 6 seconds hits 30% harder and leeches 30%, which heals in packs. Ruin's splash is the only real loss: enemies within 1.5 metres of one that was hit, so mostly spread-out packs, and the bolts already reach those. Judged from the game data, not simulated or timed. Tests 16 and 17 are closed: 16 relied on Ruin. **Reopen if** enemies just outside the spin keep surviving. The full comparison is under 2026-12-20.
- **Open Wound goes into Bloodied Blade now, for Brutality II** (coach's advice): +12% boss. It had been undervalued at +5%. Next unlock now names it and Deliberation by hand. `build.md`, Gems.
- **Uniques checked and turned down** (sim, level 62 save; the level 90 plan gives nearly the same). **Ming's Heart** (40% extra chaos): in Wrath Eye's slot +11% boss, +17% clear, -34% toughness; in Venopuncture's +4%, +14%, -21%. Too much toughness while defence is the weak side; look again if survival is ever to spare. **Innsmouth** (helmet): -34% toughness, -3% boss. **Hysseg's Claw**: a talisman, so it can't join the swords.
- **Forgemarks: spend basic and Upgrading ones while leveling, save or sell Greater and Perfect** (coach's advice, from guides, not tested by RF). A Forgemark swaps one marked modifier for a random one that is then locked (Fractured); an Upgrading one raises the marked modifier a tier. One reforge per item, at Varric's Reforging Bench. Use basic ones on a dead modifier of a piece staying 5+ levels, Upgrading ones on its best modifier. Never on the only good line. [Guide](https://rankedboost.com/path-of-exile-2/crafting/forgemark-crafting/).
- **RF wants bounces on Charged Slash above all.** Order: quality, Levinstone in Wrath Eye's place, then Chain III only when damage is spare (coach's advice). `build.md`, More bounces.
- **RF bought Vengeance Touch for the gloves slot** and put Innervate on Blade Conduit (test 25 can run). `build.md`, Gear.
- **Act 5's 40 Spirit goes to Vitality II, and Berserk replaces Herald of Thunder** (RF socketed both; Vitality II went into Berserk, which works the same). Berserk is about +11% on every attack at full Rage, against about 2% of a pack for the herald. Vitality II's healing more than covers Berserk's drain. Time of Need, the earlier pick, heals less for its Spirit. `build.md`, Spirit; test 28.
- **Elemental Focus stays on Charged Slash, and the build doesn't lean into Herald of Thunder** (RF asked). `build.md`, Spirit.
- **The refresh now reads every campaign reward RF has.** It had missed Act 5's 40 Spirit, 5% life and 5% mana, 30% armour and evasion, 30% flask healing and the 5% resistances, which `now.py` had been adding by hand. Older sims lack them, so their life and armour are a little low.

## 2026-12-23
- **RF has a Merchant's Tab** (converted from an old Premium tab, free; two of three were eligible). The selling routine in `selling.md` can start. Leveling yellows list at 1 exalted, not 5: RF saw the market is lower.
- **Blade Conduit is an occasional opener, so its level 90 supports changed** (RF asked for a bigger hit with a longer cooldown). No support makes that trade on it. Innervate and Deliberation replace Cooldown Recovery II and Close Combat II. `endgame-plan.md`, Gems.
- **Blood Stance counts as Ready Stance** (test 13, RF asked). Settled from the game's own keyword text, which says Blood and Sand Stance count as it, not from play. The warning is off the Next passive card, and the Deadly Flourish group stays GLOBAL. If RF ever sees Charged Slash fail to spin from Blood Stance, reopen this. `endgame-plan.md`.
- **RF bought both big pieces: the helmet Hypnotic Star and a Falchion for the off-hand.** Together about +34% boss, +40% clear and +28% toughness (sim, level 59, before Rage). `build.md`, Gear.
- **RF spends real exalteds on two slots now: the off-hand sword and the helmet.** The slot ranking agrees: the sword is the biggest damage gain, the helmet the biggest defence gain left. `build.md`, Gear.
- **Judge choices by the finished build, never by today's gear** (RF). `goals.md`.
- **Rage II goes in Bloodied Blade for good, and Wings of Caelyn can go.** The level 90 gem list had no Rage at all. No passives go on Rage: the coach's two-point idea was a patch for one helmet. `endgame-plan.md`, `build.md`, Gear.
- **Strength and Dexterity count as one pool, and Intelligence passives are unwelcome** (RF). The gear search and Next unlock follow it. `goals.md`.
- **Efficiency II is in Bloodied Blade** (RF), and flask mana no longer decides anything. Mana Leech only if packs still run RF dry. `build.md`, Mana.
- **Damnation Shackle replaces Invasion Snare** (RF bought it for 3 Orbs of Transmutation): +28% toughness today, +24% at endgame, on RF's own sheet numbers (29% cold, 17% lightning), and its flask charges may fix mana on their own. So Mana Leech is off the Next unlock card and Efficiency II is only for if RF still runs dry. `build.md`, Gear and Mana.
- **Mana never leads a gear choice** (RF, every slot). The mana belt search is dropped for one ranked on survivability, and `trade.py` no longer asks for "damage taken from mana before life". `goals.md`, trading.
- **Close Combat II on Herald of Thunder: no** (RF, and a review agreed). Next unlock now drops third and fourth slot supports that add under 3%, measures the herald and Charged Slash's bolts at 3.5 metres, counts Bloodied Blade in packs, shows mana saved, and lists what the engine can't score first, picked by hand (`HAND` in `unlock.py`). Order: Efficiency II, then Mana Leech, on Bloodied Blade; Innervate on Blade Conduit as a test.
- **RF sells Regals by default and crafts one thing to sell:** a Ruby with +2 to Maximum Rage, if the price check holds up. `goals.md`, Currency; `tools.md`, Craft to sell.
- **The planner no longer imports, it only signs in and downloads.** It updated itself to PoB 0.27.0, which dropped the quest table our import reads, so the refresh stopped with "Import incomplete". `live_planner.py` now imports the download in our own engine (0.26.0). The download of 12:16 loaded that way. The new route has not yet run with a real planner window. `tools.md`.
- **The three uniques were rechecked on RF's real gear:** Igniferis and Venopuncture stay on, The Three Dragons stays in the stash. `build.md`, Gear.
- **RF rejected weapon runes and weapon stats for mana** (firm). Mana ran short in packs after the amulet and ring swap; RF keeps both, and Momentum. Coach's advice instead, not yet confirmed: Efficiency II in Bloodied Blade until level 64. `build.md`, Mana.
- **Momentum stays on Rending Dash:** RF says most white enemies without energy shield now die in one dash.
- **RF stays on NeverSink's Strict, trimmed by slot**, instead of moving to Very Strict. White and blue gear only shows for swords. All yellow gear shows, because RF disenchants it; the coach had first hidden the types RF can't wear. White and blue belts are hidden too: RF doubted they could beat the worn one, and only about 1 in 80 could. `tools.md`, The loot filter.
- **Rending Dash is judged on culling, Frenzy Charges and moving, not damage** (RF). Coach's pick for its open socket: Momentum, not Magnified Area II, which is blue and only adds reach. `build.md`, Gems.
- **Level 4 uncut supports go to Retaliate II first, then Vitality II in Warmth** when Act 5's Spirit arrives (coach's advice). RF confirmed Retaliate II's 40% is all or nothing. The coach's first figures (+16% as a swap, +43% at level 64) assumed the buildup never drained; timed against the parry they are +3 to 6% and +26 to 29%.
- **RF put Retaliate II in the long-term build**, on Sword Slash. Its fourth socket opens by itself at level 64 (RF), not when another skill reaches four as the coach had assumed. Rescoring the slot also brought Heavy Swing back for good and dropped Culling Strike II and Chaos Attunement: `endgame-plan.md`, Gems.
- **RF made Igniferis a core piece for the long term**, until a truly build-altering item comes along. Its regeneration counts double and its recoup grows with the damage taken. Cost: the amulet slot's Spirit, Strength and skill levels. What it changes: `build.md`, Gear.
- **Regeneration now counts double in the gear search and Next unlock** while Igniferis is worn. Path of Building reports it as zero with that amulet on, so both would have rated Vitality and regeneration gear worthless.
- **Advice on three uniques: wear Igniferis, then Venopuncture, and stash The Three Dragons.** The coach first undersold Igniferis by missing its Warmth aura. Reasons and numbers: `build.md`, Gear.
- **Buy swords instead of crafting them, unless a drop already has high physical and + melee levels.** RF's view, and the numbers back it: Dusk Gutter needs three lucky Exalted Orbs to match what up to 3 exalted should buy. `build.md` has them.

## 2026-12-22
- **Empyrean Fang is finished:** the Exalted Orbs added 4 to 11 physical, +10% crit damage and +13 Strength. Spend nothing more on it except a cheap Greater Tempered Rune.
- **RF made the blue Kopis rare with an Essence of Electricity: Empyrean Fang.** Abrasion was far too expensive, and RF didn't want to hold a blue for 15 levels. RF then put Oblivion Thirst in the off-hand.
- **The blue Kopis with 111% physical and +2 melee levels is the main craft**, ahead of whetstones on Oblivion Thirst and Exalted Orbs on Maelström Sever. Essence of Abrasion makes it rare. Order and numbers: `build.md`.
- **RF: set 2 is for packs, so its passives go to area, attack and lightning damage.** RF called the Inspiring Leader branch underwhelming: War Banner isn't up much while clearing, isn't always on set 2, and the branch waits on a GLOBAL attribute. The loan made earlier the same day is dropped, and the pack line also replaces set 2's old defence line. Numbers, the cost and when to go back: `endgame-plan.md`, M1.
- **The Kopis pairs with Blood Beak, not Viper Needle.** The coach first said to drop Blood Beak because it's corrupted and can't take quality. RF pointed out its better in-game tooltip and its 4 life per hit. The two tie on damage, and the quality argument needed about 20 whetstones that belong on the Kopis first. Numbers are in `build.md`. Lesson: when two items tie, decide on what they do today, healing included, not on later investment.

## 2026-12-21
- **RF asked for one glanceable card in the app: which support to add next.** It is the Next unlock card on the Build tab, and `unlock.py`. RF turned down an always-on-top window and a text file. The app now opens on that tab, and its older support list is gone because it ranked by a different fight and contradicted the card.
- **RF: the app should always show the next passive point, matching the plan exactly.** `passive.py` reads it from `endgame-plan.json` and never ranks anything itself. Before M2 it shows the warning to run test 13 first.
- **RF: the shield is the current set 3 in the plan, still open to other ideas.** It passed RF's test as an emergency button: the flask works behind it. It replaces the crossbow totem (1 to 4% boss damage) and its 12 passives, which are parked in `endgame-plan.json`. Consideration replaces Pinpoint as set 3's mastery.
- **Vitality was refused because RF was picking Vitality II:** 40 Spirit, with 39 free. The one-Spirit-support-per-skill idea was wrong and is out of `unlock.py`.
- **Healing shouldn't take a new slot when an old one will do.** Herald damage supports are worth about 0.5% of pack damage each, so `unlock.py` offers the swap first. RF had already spent the orb on Herald of Blood, so Vitality goes there and the next orb goes to Heavy Swing on Rending Dash (+3%).
- **Third sockets reordered.** Measured by each skill's real share of a pack, the heralds' damage supports add about 1%, so spare Spirit into healing comes first. Infernal Empowerment on Intimidate is dropped.
- **RF: the level 90 plan is Balanced**, over Damage first and Tougher. Simulated over the passives RF had at level 47, with fair level 90 gear: +142% boss damage, +88% clear, +40% toughness (current plan: +67%, +89%, +15%). The tree is in `endgame-plan.md`. No skills or planned supports change. It drops the planned lightning passives (Flash Storm, Lightning Rod) for Ready Stance, bleeding and defence; RF isn't tied to lightning and asked what it buys.
  - Lightning back in at about the same points (Flash Storm for the Initiative and Deadly Flourish group, and the old set 2 for its defence): boss +104%, clear +103%, toughness +27%. So the swap away from lightning buys about 19% more boss damage and 10% more toughness, for about 7% less clear.
  - If Blood Stance doesn't count as Ready Stance, Balanced's boss gain falls to +67%, the same as the current plan, and lightning costs nothing on bosses. Clear and toughness don't change. So Balanced is never behind the current plan by more than a tie.
- **Order of the Balanced plan.** Saqawal's Hide and Talon come in the next 13 points, as RF was told. The Initiative group comes at about level 65: that lifts boss damage there from +45% to +67% for the same clear and toughness.  Inspiring Leader comes at about level 75, or sooner if resistances fall behind.
- **Set 3 gets four more grenade passives and leaves 14 points open.** Volatile Grenades and Trained Turrets no longer connect, because 21274 moved to set 2. The rest would need refunding if RF changes set 3.
- **RF: set 3 is decided separately, after sets 1 and 2.** Keep the totem and the 12 grenade passives until then.
  - **RF: start set 3 from a blank page.** The grenade totem and the defensive parry set are two ideas, not the shortlist, and the parry set is not the default. RF wants creative options: any weapon, any job, within the goals (all three sets used, swords carry core damage). Judge every idea by the same measures. RF likes how the build plays while leveling and has no complaints (2026-12-21), so set 3 should add to it, not change how sets 1 and 2 feel.
- **RF: assume Sulphite Grenade is not available.** Whether the crossbow still earns set 3 is a separate, open question.
- **RF: gear check-ins every 3 to 5 levels, set by how weak each slot is**, replacing one trip every 5 to 10 levels. No background trade searches.
- **RF: spend little on gear while leveling.** The limits are in `goals.md`. Gear bought in the high 40s is soon replaced.
- **Trade links are made offline and RF opens them.** `trade.py` packs the search into the link the way Path of Building does. GGG's terms forbid bots and data gathering on its site, so the coach never contacts it. RF tested them: the price, requirement and weapon damage limits apply even though the site shows those groups unticked (39 sword results, about 5,700 with them off).
- **RF corrected the goals.** Elemental damage is the principle; lightning is only how Charged Slash meets it today. Set 3 can hold anything, as long as all three sets get used. The one firm rule: nothing that isn't a sword should be relied on for core DPS. RF doesn't want the plan drifting into the most popular meta build.
- **RF: the target is everything**: clear, bosses and survivability.
- **RF: open to trading if the coach does nearly all of it.** Self-found until then. How the work splits is in `goals.md`.
- **RF: the coach is the product, not the dashboard.** RF never uses the dashboard and gets the value from talking builds through with a coach who knows the current character.
- **The character's current state left the docs.** `now.py` reads it from the save and the game log. The tables here were out of date within an hour. Weapon sets, gems and gear merged into `build.md`, and the meta research went to `archive/`.
- **RF: Claude may open and merge pull requests in this repo** without asking each time.
- **RF: coaching moves to local Claude Code sessions in this repo.** The docs here replace the project's threads.
- **RF: keep one complete endgame plan** and adjust the whole path as we learn, instead of giving out steps.
- **First full endgame plan, to level 90** (replaced by Balanced the same day): 84 global points, 30 in each sword set, 18 free ones in set 3. The bleeding-enemy nodes moved from set 1 to global, so packs get them too.
- **Last four ascendancy points: Karui Artefacts** (+200 life) by way of Attack Damage and Traditions of Combat, plus Attack Speed. It replaces the earlier Abundance idea. Vaal Artefacts is the fallback if attributes run short.
- **Initiative should come before Prolonged Assault.** +10.1% for 7 points against +5.4% for 5 in the boss sim. The plan's search missed it because Ready Stance was off. Now in the tree; Prolonged Assault is out.
- **Set 3 has one job, the crossbow, in the current plan.** RF caught that the plan gave it two jobs. Parry needs dual swords, so a parry set can't also hold a crossbow. The "in the thick" parry and defence trial is dropped; it bought no damage.
- **RF: name the set in every note** (SET 1, SET 2, SET 3, GLOBAL), no colours.
- **In-game file numbering:** 0 is set 3, 1 is set 1, 2 is set 2 (RF tested).
- **Heavy Swing and Heft are the best upgrades for Sword Slash**, found by comparing with Diztualist's level 71 dual-sword bleed build. Copying that build's tree isn't worth it: +11 to 17% for 34 more points. RF hasn't answered on the supports.
- **RF: the opener is Blade Conduit → Parry → Intimidate → Bloodied Blade → Sword Slash.** RF no longer uses Charged Slash to Shock, and pointed out that uniques count as 20 power, so Intimidate empowers at least two attacks. This replaces "Charged Slash → Intimidate → Parry". The old sim argues against Intimidate after the parry but can't see its shockwaves.
- **Bleeding-enemy passives for set 1** (RF's catch). They had scored 0 only because the sim never marked the boss as bleeding. Really about +9.3% for 3 nodes.
- **Full Counter and Parry Debuff Duration refunded from set 1.** 0% in the sim: one hit uses Parried up, so extra duration does nothing.
- **War Banner stays in all three sets.** RF tested it in set 3 alone and it built no Glory. Its bonus does survive a swap.
- **Weapons can sit in any mix of sets; each mastery fits one set** (RF tested).
- **Mortar Cannon with Explosive Grenade, placed before the fight only.** About +7% then, break-even if recast.
- ~~Long-term set 3 goal: Sulphite Grenade in Mortar Cannon~~, about +25 to 30% by estimate. Dropped the same day, see above.
- **RF: keep Manifold Master.** Its 6 weapon set points serve sets 1 and 2 on their own.
- **Pit Fighter as the second ascendancy pair** (RF took it), over Lessons in War. Leech was the gap, and only about 4% of Masters at Arms take Lessons in War.
- **Attack Area Damage does reach Charged Slash.** RF's tooltip read 256 in set 1 and 290 in set 2.
- **All three Spirit skills in every set** (War Banner, Herald of Blood, Herald of Thunder), once RF reached 102 Spirit. Arcane Parry is out.
- **Lightning Attunement to Blade Conduit**, and Chain I to Charged Slash.
- **Storm Rune in Blood Beak, Iron in Viper Needle.**

## 2026-12-20
- **RF: set layout.** Set 1 bosses and parry, set 2 packs, the same swords in both, set 3 a niche support set. Parry fires from set 1 only.
- **RF: goals 1 to 4** in `goals.md`.
- **Hale Heart stays in set 3** (RF challenged it, 2026-12-21). The two 10% Life Regeneration passives before it are weak on their own, about +5 life a second. Hale Heart's 15% increased Life Recovery rate also speeds up the flask, worth about +60 a second near death. The three together add 65 of the 650 a second near death (hand formula on the level 50 save, toughness by sim). Every other use of those 3 points within reach scored lower: the best were a flask charges path (+40 a second) and Knight of Chitus (+6% toughness, 2 points). It rests on Life Recovery rate speeding up flasks, which guides say and PoB doesn't model: test 18.
- **Conviction on set 1.** Set 2 had Ruin until 2026-12-29, now Determination (see that date).
  - **Reviewed 2026-12-21 at RF's request.** Manifold Master offers all seven masteries, one per set.
  - **Set 1 keeps Conviction.** Without it the boss fight drops from 140,631 to 130,596 (level 50 save, sim): it's worth +7.7%. Its Final Strike line does nothing, because none of RF's skills has a Final Strike. The only challenger is Determination: Parried lasts 1 second longer, which makes Intimidate after the parry safe, and one Strike every 6 seconds is Vampirically Boosted (30% more physical damage, 30% of it leeched as life; PoB's Misc data). That's about +3% damage by hand, plus a heal.
  - **Set 2: why Determination beats Ruin.** Determination Intimidates every enemy in your Presence on a kill. Intimidated enemies take 10% increased damage (PoB's config text), so after the first kill the rest of the pack takes more from everything, bolts included, and the Vampiric Boost heals in packs, the weak side. Ruin's other two lines are weak for RF: most Glory comes from War Banner itself (RF's test), and RF rarely casts Intimidate in packs. **Splash is the hinge (RF).** The game's own definition: a Strike's hit causes an additional Hit to *other* enemies within 1.5 metres of the one it hit. So it doesn't hit an enemy twice. It reaches enemies just past the edge of Charged Slash's spin, which by the data is melee range plus 1 metre. The bolts aren't Strikes. It adds a lot to a spread-out pack and next to nothing to a tight clump. Bombardment's +50% chain chance helps only the bolts. Its other two lines need bows, spears or poison.
  - **Out:** Malice (Impale on empowered attacks, Darkness) and Pinpoint (Ignite, 20% cooldown recovery, less slow while moving).
- **RF: Spirit of Daresso as the global path.** About 3 to 3.5% per point by hand, in both sword sets.
- **Nothing between Parry and Bloodied Blade.** Greentusk's "Hits do not remove the Parried Debuff" only makes sense if hits normally do.
- **Sword Slash went physical** (Brutality II + Close Combat I) once Blood Beak arrived: about 9% better than the lightning pair. Blade Conduit, Charged Slash and Herald of Thunder carry the lightning theme.
- **Perforate and Engage dropped.** Sword Slash and Bloodied Blade do their jobs better.
- **Herald of Blood over Attrition**, because RF kills bosses fast.
- **RF: Charged Slash should clear the whole screen.** Volt and quality go there.
- **Rending Dash stays unbound**, so its cull uses set 1's Cull the Hordes.

## 2026-12-15 to 12-19
- **RF: focus the app on skills, passives and sequences**, not gear comparison.
- **RF: Master at Arms with Manifold Master first**, for the third weapon set.
- **RF isn't following a guide.**

## Rejected, and what would reopen it
| Idea | Why not | Reopen if |
|---|---|---|
| Two-hander bleed set in set 3 ("Headsman" in `archive/meta-steals.md`) | Bleed is about 10% of boss damage. Beating the swords takes heavy investment in a two-hander, which is the drift RF wants to avoid | A strong two-hander drops and does it without investment |
| Perforate from a two-hander | Same set, same problem | Same |
| Banner and warcry set in set 3 | War Banner builds no Glory there, and Grandstanding alone is about break-even | A bigger warcry turns up |
| Splitting set 1 into bleed, parry or other parts | Any skill moved out loses set 1's boss passives, and every loop needs swaps | Set 1 runs out of good nodes, around level 70 |
| Crossbow primer (Galvanic Rounds, Voltaic Grenade) | Bosses resist Electrocute too well, and Blade Conduit already Shocks | |
| Armour break, exposure or curses on bosses | Little boss armour at these levels; bosses halve exposure and curses | Boss armour gets large in endgame |
| Other totems (ballistas, Ancestral Warrior Totem) | Need passives the build doesn't have | |
| Spear sets | RF finds spears too slow | |
| Conduit of the Stormy Seas (Lessons in War) | It throws one of your swords until you recall it, which breaks dual wield mid-fight | A respec is wanted for more lightning |
| Sulphite Grenade in Mortar Cannon | No known way to get it in 1.0. [poe2k](https://poe2k.com/db/gems) lists it under "No known source", and PoB gives it no cut level and no item that grants it. The earlier "it has to be found" was a guess from that missing level | A patch or a player shows a real source |
| Greentusk in the main hand | Would keep Parried up for several hits, roughly +30% before losing Blood Beak's stats. Expensive and never simmed | One drops, or the price falls |
| Physical to fire, on any skill | No support converts it now (PoB data). Fire Attunement adds 25% as fire but halves lightning and cold: -2 to -17% boss in most sockets, about -40 to -50% pack in Charged Slash, a tie in Efficiency II's socket, +1% at best in an empty one. Bleeding uses physical only, Brutality halves fire on Sword Slash and Bloodied Blade, and nothing here ignites (level 59 save with the new Falchion, sim; Rending Dash not scored; RF asked, 2026-12-23) | The build moves to fire and ignite as a whole. Extra fire on a weapon or ring is a small free bonus and fine |
| Rage nodes before M2 | Rage already sits near full; +14 maximum is about 1.2% a point against M2's 2.6% (RF asked, 2026-12-23) | Rage II's socket is needed for something else, or test 27 shows Rage draining between packs |
