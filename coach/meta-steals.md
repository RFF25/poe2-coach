# What to borrow from 1.0 builds (researched 2026-12-21)

This isn't a push toward the meta. RF plays dual wield by choice (`goals.md`), and only takes a two-hander as a niche tool for one specific skill. Below are the pieces of current Master at Arms and Duelist builds that fit Mithrilborne's own core (dual swords; set I Parry → Bloodied Blade → Sword Slash with Blood Stance bleed; set II Charged Slash, Blade Conduit and lightning). Checked against the level 34 save (`.advisor/planner/Builds/Live/Mithrilborne.xml`) and PoB-PoE2 v0.26.0 data. Read with `goals.md` and `weapon-sets.md`.

Labels: **verified** = exact text from PoB data or a quoted item; **unverified** = sources disagree or it needs an in-game or Combat lab check; **patch** = likely to move with balance patches.

## Where the pieces come from
League launched around 11 Dec 2026 (patch 1.0.0). Master at Arms is the most played ascendancy: about 22 to 24% of the softcore trade ladder (poe.ninja readings via kami-labs and mgn.gg). Its builds are Eviscerate with Engage on Greentusk, Charged Slash, Cyclone, and Perforate bleed. Most of them use two-handers. Only the pieces that transfer to two one-handed swords are listed.

## Ranked list

### 1. Fix the opener: a hit removes Parried (free, **unverified, high confidence**)
- **What:** in 1.0, Parried is "50% more Attack damage taken, cannot Evade, 2 seconds" (poe2db). ConquestCapped's parry guide says "your next Hit against the target removes it". Greentusk's mod "Hits do not remove the Parried Debuff" only makes sense if hits normally do.
- **Why it matters:** the current opener is Parry → **Blade Conduit** → Bloodied Blade. If Blade Conduit's nova hits first, it removes Parried. Bloodied Blade then gets no +50% and no gore explosion. Its text says holding it gives "Blood Stance if it Consumed Parried or expended a Frenzy Charge", so the Blood Stance blood wave that carries your bleed damage never happens (PoB `act_str.lua`, **verified**). The fight sim keeps Parried until a consuming skill lands (`sequence.lua`, lines 110 and 157), so it credits +50% to both hits. It overrates this opener.
- **Do:** Parry → **Bloodied Blade** → **Sword Slash**. Cast Blade Conduit before the parry, while you wait for the boss's swing, or after Sword Slash. Don't put it between Bloodied Blade and Sword Slash: it ends Blood Stance before Sword Slash can use it. A scratch sim scored that +2% against +20% for the direct order.
- **Test in game:** parry a boss, hit once with Sword Slash, and watch whether the Parried icon on its life bar disappears.
- **Knock-on:** without Greentusk, Parried duration (Determination's +1s, Full Counter's +30%) only widens the window to land Bloodied Blade. That's one more reason to keep Conviction on set I.
- **Follow-up:** fix the sim so the first hit ends Parried, unless Greentusk is in the main hand.

### 2. Next ascendancy pair: Pit Fighter (Blood of the Arena), not Lessons in War (2 points, **verified text**)
- **What it is** (PoB `Skills/other.lua`): "Your Physical Hits cause Blood Loss, and Leech Life based on the target's Blood Loss." 20% of physical hit damage becomes extra Blood Loss. You leech 15% of the Blood Loss consumed (gem level 9 to 10), and 29 to 30% of a target's Blood Loss when you kill it. PoB lists no Spirit cost.
- **Why the meta takes it:** 81 to 91% of Masters at Arms do, in every archetype (ConquestCapped's ascendancy and Eviscerate pages). Your save leeches about 4 life per second, so sustain is the gap.
- **How it fits:**
  - Set I is mostly physical (Blood Beak, Brutality II), so it leeches most in boss fights.
  - It stacks with Conviction, which you already have ("20% of Blood Loss on enemies Leeched as Life on Killing Blow").
  - It feeds Herald of Blood (item 9).
  - Set II's Charged Slash is 75% lightning, so it leeches less there.
- **Cost:** it delays the Conduit of the Stormy Seas route in `weapon-sets.md`.
- **Evidence against Conduit now:** only about 4% of Masters at Arms take Lessons in War. Imortilize's lightning Charged Slash guide (mobalytics, 20 Dec) specced out of Conduit of the Stormy Seas in early endgame because it "feels clunky with low Attack Speed".
- **Layout:** the tree has 8 points (from `tree.lua`): Manifold Master 2, Formative Years 2, then Defensive Styles 2 and Traditions of Combat 2 (both hang off Formative Years), or Lessons in War 2 plus 1 per warband.
  - **Meta finish:** Pit Fighter → **Abundance** ("Life Leech can Overflow maximum Life", "80% less amount of Life Leeched while on Full Life") → **Vaal Artefacts** or **Karui Artefacts**.
- **Vaal Artefacts** ("10% chance to Aggravate Bleeding on targets you Hit with Attacks", "Martial Weapons have 30% reduced Attribute Requirements") suits a build whose boss damage leans on Blood Stance bleed. With about 2.5 hits a second, a boss's bleed is aggravated within a few hits.
  - **Unverified for 1.0:** that Aggravated Bleeding still deals its moving bonus on a standing target.
  - 1.0 doubled bleed's base, to 30% of the hit, lasting 8s on monsters (poe-vault). **Patch.**
- **Karui Artefacts** is the safe pick: +200 maximum life.

### 3. Blood Rage: more Blood Stances per fight (**verified text, test the gain**)
- **What:** tier 7. It "consume[s] all your current Rage to gain Frenzy Charges", with a 5% surpassing chance per Rage consumed. That's 1 charge at 20 Rage and up to 2 at 30. It has a 9.9s cooldown and costs 5 life (PoB `act_str.lua`).
- **Why:** Bloodied Blade enters Blood Stance only after consuming Parried **or expending a Frenzy Charge**. A Frenzy Charge also makes its gore explosion fire "from every target Hit". Today you get one Blood Stance per parry. Blood Rage adds one or two more every 10 seconds without a boss swing.
- **How it fits:** Rage I on Bloodied Blade already builds Rage. Bind it to set I only. P4wnyhof's Perforate build runs it with Charge Profusion I and Cooldown Recovery II.
- **Cost:** one gem slot and one uncut skill gem of level 7 or higher. The fight sim already models Frenzy and Rage, so Combat lab can score it.

### 4. Fill Blood Beak's empty rune socket (cheap, **verified that the socket is empty in the save**)
The save shows "Rune: None" on Blood Beak. Weapon options (PoB `ModRunes.lua`):
- Greater Iron Rune: 18% increased physical damage (level 30).
- Soul Core of Opiloti: 40% increased magnitude of Bleeding.
- Greater Storm Rune: adds 1 to 30 lightning (level 30). This is the elemental option, but Charged Slash converts most of its damage anyway.

Blood Beak is locked to sets I and II, so the rune works in both. Take Greater Iron now. Swap to Opiloti if Combat lab shows bleed is the larger share of set I's damage.

### 5. Match the meta's support links as uncut supports come in (**verified tiers**)
| Skill | Meta links (share of top players) | You have | Next |
|---|---|---|---|
| Charged Slash | Elemental Armament II (~90%), Ancestral Call II (~75 to 88%), Lightning Attunement (66%), then Rapid Attacks II or Close Combat II | EA II, LA | Ancestral Call II (tier 5) as soon as a level 5 uncut support drops |
| Bloodied Blade | Rapid Attacks II (>80%), Rage III, then Defensive Stance (46%) or Overchannel | RA I, Rage I, Brutality II | Rapid Attacks II (tier 4), Rage III (tier 5) |
| Intimidate | Tireless | Raging Cry, Tireless | Keep |

Sources: ConquestCapped's Charged Slash page (16 Dec) and Metaroad's Charged Slash endgame page (14 to 15 Dec). Percentages are their poe.ninja readings. **Patch.**

### 6. Greentusk in set I's main hand: the biggest core-preserving idea (**unverified, needs Combat lab**)
- **What** (Sanctuary Sword, level 10, 11 Str and 15 Dex):
  - Implicit: "Parried lasts for an additional +2 seconds". The poe2db/ConquestCapped sources say +1s, so the value is unverified.
  - Adds 8–12 to 14–20 physical and 10–15% increased attack speed.
  - "Engage applies Parried on Hit while in Off-hand".
  - "Hits do not remove the Parried Debuff while in your Main Hand".
  - "All Hits count as Consuming the Parried Debuff while in your Main Hand".
- **Why:** in the main hand, every hit while Parried is up takes 50% more damage for the whole duration, not just the first hit. Every hit also counts as consuming it, so effects that fire on a consume fire on every hit. About half of top Charged Slash players own one. It's the meta's single most-used unique on Duelists.
- **How it fits:**
  - Set I main hand: Greentusk. Set II main hand: Blood Beak. Off hand in both sets: Miracle Fang, which is already a Sanctuary Sword.
  - Parry stays the opener. Bloodied Blade and Sword Slash then hit a boss that stays Parried for about (2 + 1 to 2s) × 1.3 (Full Counter) ≈ 4 to 5 seconds, or longer with Determination's +1s.
  - Rough ceiling: parrying every 6 to 8 seconds gives about 60% uptime × 50% ≈ **+30% boss damage**, before what Greentusk loses against Blood Beak in the main hand: 40% physical, added physical and fire, and **+1 to melee skills**.
  - The net is unknown. It needs the sim fix from item 1 and a Greentusk save.
- **Cost:** listings rose from about 22 to 113 Exalted Orbs between 12 and 14 Dec, as the meta found it (poe2note). Set I loses Blood Beak's +1 to melee skills, so sets I and II no longer share both swords. **Patch:** a unique this central is a nerf candidate.
- **Not the meta version:** a pair of Greentusks plus Engage applies Parried with no parry at all. That's the Eviscerate engine, and it replaces your Parry identity, so it's listed under "Skipped".

### 7. Haemorrhage as the Ready Stance payoff in set I (**test**)
Tier 3, sword. "Bleeding targets Hit have their Bleeding Ruptured, causing the Bleeding damage to be dealt more quickly." Its Final Strike "is performed immediately if you use this Skill from Ready Stance", and hitting a bleeding target makes a gore explosion. Your boss damage leans on Blood Stance bleed, and Haemorrhage cashes that bleed in faster. P4wnyhof's Perforate bleed build ran it to T15 and Kulemak before moving to Haemocrystals. Test it in Combat lab against Sword Slash in the "Bloodied Blade → Ready Stance → payoff" slot. The sim may not model Rupture.

### 8. Gladiator's Prowess as a second Parried spender (**test, later**)
Tier 9, dual swords only: "Whirl around you, Striking with both of your Swords. Hitting a Parried target Consumes the Debuff to cause an explosion of gore that inflicts Bleeding." It places you in Ready Stance and can grant Blood or Sand Stance. It's the Perforate and Cyclone builds' set I skill, and Imortilize's optional dual-sword set. It's a sibling of Bloodied Blade, so test it as a swap, not an addition.

### 9. Herald of Blood (Spirit, **verified text**)
Tier 4: "Bleeding deals increased damage and killing an enemy with Blood Loss will cause a bloody explosion". The explosion damage is based on the enemy's accumulated Blood Loss. With Pit Fighter, every physical hit adds Blood Loss, so set I packs chain-explode. Meta links: Magnified Area II and Life Leech III.
- **Cost:** 30 Spirit, and you have 61. Bind it to set I only, in place of Arcane Parry. Attrition is the other candidate for that slot, per `gems.md`.
- **Spirit per set is unverified.** Herald of Ash is the meta's alternative (about half of top players).

### 10. Cheap passives the meta takes that fit your sets (**verified text and costs from your save**)
| Node | Points from your tree | Text | Where |
|---|---|---|---|
| Bloodletting | 6 | 20% increased attack damage against bleeding enemies; your bleeds deal damage 10% faster | Set I. The boss is bleeding most of the fight. |
| Slicing Stance | 5 | Skills used while Readied have 40% increased Bleeding Magnitude | Set I. **Unverified:** whether skills used from Blood Stance count as Readied. Test before buying. |
| Crushing Fear | 7 | 10% increased effect of Intimidate; Empowered Attacks deal 35% increased damage | Set II with Ruin (warcries empower an extra attack), or global |
| Tempered Defences | 10 | 25% increased armour; +15% of armour applies to elemental damage | Global. 85% of top Charged Slash characters take it. |
| Iron Reflexes (keystone) | 1 | Converts all evasion to armour | Global, once your gear's evasion is worth converting. It pairs with Tempered Defences and Rakiata's Lesson (Act 4 quest: 15% of armour applies to elemental damage). |
| Battle Trance | 9 | +8 maximum Rage | Later. Rage I/III on Bloodied Blade feeds it. |

Already in your plan and confirmed by the meta: Spirit of Daresso, Ripping Blade, Heavy Blade and Initiative (all on top Charged Slash trees). Reverberating Parry, Reprisal and Knight of Chitus (Parried magnitude) only pay off with Greentusk (item 6).

## Set III: one two-hander that earns its place
RF is open to a two-hander in set III if it brings one specific skill that complements the parry and bleed window. Two-hand-sword-only skills in PoB's data: Fangs of Agnar, Worldcutter and Blade Plunge. Maces add Supercharged Slam and the armour-break slams.

### Best found: Agnar, for Fangs of Agnar (**downgraded: it can't take Parried's +50% on the slam**)
- **The item** (poe2way): Vampiric Longsword, level 9, 14 Str and 11 Dex.
  - "Grants Skill: Level (1–20) Fangs of Agnar". **The roll matters, so buy a high one.**
  - "Hits with this Weapon have (2–4) to (5–7) Added Cold Damage per Player Level". At level 34 that's about 68–136 to 170–238 cold, and it keeps growing with you.
  - "Leeches (8–12)% of Physical Damage as Life" and "Life Leech recovers based on your Cold damage as well as Physical damage".
  - +(5–8)% critical hit chance, "Penetrate 50% Cold Resistance against Frozen Enemies", (50–100)% increased Immobilisation Buildup.
- **The skill** (PoB `act_str.lua` and poe2db): two side swings leave walls of ice crystals, then a slam destroys them.
  - Slam: 290% attack damage at skill level 9 and 612% at level 20, converting 70% of physical to cold.
  - Each crystal explodes for 25–102% as cold. Each swing deals 75–234%.
  - It costs no mana and has no cooldown in the data.
- **Pressure test: the slam can't take Parried's +50%.** Fangs of Agnar is one skill with three parts in a fixed order: Swing, Swing, then Slam.
  - PoB's data gives each swing its own damage (75–234% attack damage, 50% converted to cold) in a 2.5 m area around you.
  - There's no slam-only or Ready Stance version, and nothing triggers the slam on its own.
  - After a parry you're in melee range, so **the first swing is the first hit**. It takes the +50% (on a small hit) and removes Parried before the slam lands.
  - Standing 2.5 to 5 m away might let the swings miss while the 5 m slam connects. That's **unverified**, and it fights the parry, which needs you close.
  - So "Parry → Fangs of Agnar" does **not** combine the burst with the bleed. Keep Parry → Bloodied Blade → Sword Slash.
- **What's left of the case:**
  1. **A big cold burst outside the parry window.** Two swings, a slam worth about 500 to 1,050 at level 34, and crystal explosions (25–102% each). Rough math: Agnar's added cold averages about 150 at level 34, plus about 20 base physical, × the slam's 290–612%.
     - It would replace Charged Slash or Intimidate in the gap while you wait for the boss to swing. It brings no Shock, so test it against Charged Slash, not on top of it.
  2. **It's elemental and a different weapon.** Cold on top of set II's lightning serves goal 3. The added cold scales with your level, not your gear.
  3. **It's cheap.** The item is level 9, and Manifold Master cuts its attribute requirements. While set III is the smallest set, its passives are free: Two Handed Damage → **Overwhelm** (7 points, +25% two-handed damage) or **Colossal Weapon** (6 points).
- **Honest verdict:** it's a decent pre-parry burst and a fun elemental piece, not a multiplier on the parry window. None of the two-hand-only skills can put the +50% on a big hit:
  - Fangs of Agnar swings first.
  - Worldcutter's 2.67s attack time is longer than the 2.6s window.
  - Blade Plunge's first hit is the plunge.
  - Only Greentusk (item 6) keeps Parried up for a later big hit, and it has to be in your main hand when you hit.
- **Costs and risks:**
  - It's three parts at 1.25 attacks per second, so it's slow. It has to beat Charged Slash's Shock in the same pre-parry gap.
  - Whether Blood Stance or Ready Stance survives a swap is still untested (`weapon-sets.md`).
  - PoB 0.26 has no 1.0 sword uniques, so the app can't import Agnar yet. A crafted rare stand-in with the same added cold would let Combat lab score it.
  - Freezing a boss is hard, so treat the 50% cold penetration as a bonus.

### Runners-up
| Option | What it does | For | Against |
|---|---|---|---|
| **Worldcutter** on a rare two-hander | Tier 11. You channel, and it fires one huge cleave with its own 2.67s attack time. From Blood Stance it leaves Blood Ground. | The biggest hit available, and it matches the bleed theme | Needs an uncut level 11 gem (character level 41). Its 2.67s attack time is longer than the 2.6s Parried window, so it can't take the +50%. |
| **Hiltless** (bleed two-hander, level 27) | Always Blood-Soaked. Attacks pay 8% life, which becomes Blood Loss that adds physical damage. | Feeds Pit Fighter and bleed | A weapon property, not a skill, so it needs a skill to carry it |
| Two-handed mace, armour break | Breaks boss armour for the swords | Grows with monster armour later | Measured earlier at only 5 to 10% at level 35 |
| **Spear + Blackguard Training** (Imortilize) | Thunderous Leap triggers Blades of the Blackguard, which feeds Blade Capacitor (+35% lightning) | Lightning | Takes Formative Years instead of Pit Fighter. You find spear animations slow. |
| **Greentusk set** | A set that applies and keeps Parried | Proven | Dual wield again, and it overlaps with your Parry |

## Skipped (would replace the core)
- **Giant's Blood with two two-handers.** It isn't the dual wield you enjoy, and it triples attribute requirements and halves life from Strength.
- **Engage + Eviscerate on double Greentusk:** replaces Parry → Bloodied Blade.
- **Cyclone, or Worldcutter as a main skill:** replaces Charged Slash and Sword Slash. Worldcutter as a set III niche skill is listed above.
- **Blood Price (Blood Magic):** a mana fix that the meta builds need more than you do.

## Sources (read 2026-12-20 to 21)
- ConquestCapped: [ascendancy](https://conquestcapped.com/guides/path-of-exile-2/master-at-arms-ascendancy/), [Charged Slash](https://conquestcapped.com/guides/path-of-exile-2/charged-slash-master-at-arms-build/), [Perforate](https://conquestcapped.com/guides/path-of-exile-2/perforate-bleed-master-at-arms-build/), [Eviscerate](https://conquestcapped.com/guides/path-of-exile-2/eviscerate-master-at-arms-build/), [Parry](https://conquestcapped.com/guides/path-of-exile-2/parry/)
- [Metaroad Charged Slash endgame](https://metaroad.gg/poe2/build-guides/charged-slash-master-at-arms-endgame-guide-poe2-10), [mobalytics P4wnyhof Explosive Bleed](https://mobalytics.gg/poe-2/builds/p4wnyhofs-explosive-bleed-master-at-arms-duelist), [mobalytics Imortilize Storm Lord](https://mobalytics.gg/poe-2/builds/imortilize-storm-lord-duelist-endgame)
- [kami-labs tier list vs play rates](https://kami-labs.fr/en/path-of-exile-2/tier-list-de-poe2-1-0-croisee/), [mgn.gg Duelist builds](https://mgn.gg/poe2/duelist-builds-for-1-0), [ninthskygames Charged Slash](https://ninthskygames.com/en/poe2/guides/charged-slash-cyclone-master-at-arms), [poebuilds.cc Charged Slash](https://www.poebuilds.cc/poe2?skill=Charged+Slash)
- Items: [Agnar](https://www.poe2way.com/db/unique/agnar/en), [Fangs of Agnar](https://poe2db.tw/us/Fangs_of_Agnar), [1.0 sword uniques](https://conquestcapped.com/guides/path-of-exile-2/new-uniques-1-0/), [Greentusk](https://gamingwithdaopa.ellatha.com/poe2/uniques/greentusk/), [Greentusk price](https://note.com/poe2note/n/n810674899974?hl=en), [Parried](https://poe2db.tw/us/Parried), [Defensive Styles](https://exiledb.com/passives/defensive-styles), [ascendancy options](https://poecaddy.com/classes/duelist/master-at-arms)
- poe.ninja's build pages load by script and couldn't be read directly. Every share above is a guide's own poe.ninja reading.
