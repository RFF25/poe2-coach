# What to borrow from 1.0 builds (researched 2026-12-21)

> **Read as research, not as the plan.** Written on the level 34 save. What changed since (see `decisions.md`):
> - **Set 3 is the crossbow.** Every two-hander concept here ("Headsman", "Stormbreaker", "Executioner", Perforate in set 3) was judged and turned down.
> - **Done:** Pit Fighter, Herald of Blood, a rune in Blood Beak.
> - **Changed:** the opener. Use the one in `weapon-sets.md`.
> - **Worth less than it says:** bleed is about 10% of boss damage in the later sim, not most of it, so bleed-first ideas such as Haemorrhage and Slicing Stance drop down the list.
> - **Still live:** Greentusk (item 6), Gladiator's Prowess (item 8, about a tie in a later sim), the support upgrades (item 5), and Tempered Defences (item 10).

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

### 3. Frenzy Charges for extra Blood Stances: from a Rending Dash kill, not Blood Rage (**sim-checked in the gems thread**)
- **The mechanic** (PoB `act_str.lua`, verified): Bloodied Blade enters Blood Stance only after consuming Parried **or expending a Frenzy Charge**. A Frenzy Charge also makes its gore explosion fire "from every target Hit". So any Frenzy Charge is a Blood Stance that doesn't need a boss swing.
- **Blood Rage loses.** It turns all your Rage into Frenzy Charges (tier 7, 9.9s cooldown). The gems thread's fight sim scored it **about 14% worse over 10 seconds**, because the Rage it eats is worth more as damage through Rage I on Bloodied Blade. Don't cut it.
- **What wins: bring a Frenzy Charge into the fight.** Get one from a Rending Dash kill on the way in. Then open with Bloodied Blade, which spends it and enters Blood Stance, then Sword Slash. Save the parry for when that bleed ends.
  - The gems thread's sim puts this at **+19% over the first 10 seconds**. The parry is no longer spent on the opener, and it renews the bleed at the 8-second mark.
- **How it fits Concept A (below):** the charge opener runs in set I. Parry → Bloodied Blade → Sword Slash in set III then becomes the refresh that sets the big two-handed bleed once the first one runs out.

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
- **Cost:** 30 Spirit, and you have 61. Bind it to **sets I and III**, in place of Arcane Parry. This is now the gems thread's level 10 Spirit pick. Attrition was dropped: it gives 1% more hit damage per 2 seconds, which is only about +5% over a 20-second fight, and you kill bosses fast.
- **Pairs with item 2:** Pit Fighter turns 20% of physical hit damage into Blood Loss, and Herald of Blood's explosions scale with that Blood Loss. Taking both makes each one stronger.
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

## Using all three sets: set III as a two-handed "snapshot" set (RF's ask, 2026-12-21)
The idea: set III holds a two-handed sword and runs **the same sword skills**, but its passive pool, mastery, weapon and default-attack supports specialise it for one job that sets I and II can't do as well. Sets I and II stay dual wield.

### What a two-hander actually changes (from PoB data)
- **Bigger hits, same sustained damage.** Bases at your level (`Data/Bases/sword.lua`):

  | Hand | Base | Physical damage | Average | Attacks per second |
  |---|---|---|---|---|
  | One-handed | Slaughter Blade (Blood Beak's base) | 29–43 | 36 | 1.35 |
  | Two-handed | Flourished Longsword | 45–60 | 52.5 | 1.2 |

  - Dual-wield Sword Slash "alternat[es] between" the swords and has +30% attack speed. The two-handed version strikes with the one sword and has no bonus.
  - Sustained damage comes out about equal: 36 × 1.35 × 1.3 ≈ 63 against 52.5 × 1.2 = 63. **Each two-hander hit is about 46% bigger.**
- **Flourished Longsword grants Parry**, so a two-hander set can parry. ConquestCapped's parry table puts the longsword riposte at 50–145%, against 40–116% for a one-handed sword.
- **Every weapon brings its own default attack with its own supports.** Your save already has a separate default attack for set III (Crossbow Shot in "Weapon 1 Set 3"). A two-handed sword there gets its own Sword Slash, which can carry different supports from set I's.
- **Two-hander-only tree lines** that sets I and II can't use: Two Handed Damage ×5 (10% each) → **Overwhelm** (+25% two-handed damage), 7 points for +75% damage with two-handed weapons. Later, **Singular Purpose** (+40%, 13 points).
- **Things that reward hit size over hit count:**
  - Bleed. In 1.0 it's 30% of the hit's physical damage and lasts 8 seconds on monsters. Only your strongest bleed counts (the fight sim models it this way).
  - Parried's +50%, which goes to one hit.
  - Shock chance.
  - The single blood wave you get from each Blood Stance.

### Concept A: "Headsman", the bleed snapshot set (recommended)
- **Job:** set the biggest bleed of the fight from set III, then fight on in set I while it ticks.
  - A bleed is sized when it's applied. **Unverified, but that's how ailments work:** it keeps its size after you swap back.
  - Set I's own smaller bleeds won't replace it, because only the strongest counts.
- **Weapon:** a rare Flourished Longsword (level 33, grants Parry). Until then, a Rippled Longsword (level 16: "Hits have (10–15)% chance to refresh Bleeding Duration").
- **Skills:**
  - Bind the two-hander's **Parry** to set III.
  - **Bloodied Blade** stays unbound, so it fires from whichever set you're in.
  - Set III's own **Sword Slash** gets **Heavy Swing** (35% more melee physical damage, 10% less attack speed) + **Brutality II**. Set I's Sword Slash keeps its loop supports. Heavy Swing's speed cost barely matters on one payoff swing per parry.
- **Rotation:**
  1. Charged Slash for Shock, then Intimidate, while waiting for the swing.
  2. **[set III]** Parry → Bloodied Blade, which consumes Parried and enters Blood Stance → Sword Slash. Its blood wave sets the big bleed.
  3. **[set I]** Blade Conduit, then the Bloodied Blade / Sword Slash loop.
  4. Back to set III for the next boss swing.
  - Everything that depends on Blood Stance happens inside set III, so the open question of whether stances survive a swap doesn't matter here.
- **Set III passive pool, in order.** Point costs are from your global tree, not counting set I and II nodes:
  1. A copy of the **Giantslayer branch**: 6 points, +30% damage with hits against rares and uniques, and +30% ailment chance against them. The bleed is sized in set III, so set III needs it too.
  2. **Full Counter**: 2 points, because Parry moves to set III.
  3. **Staggering Wounds**: 6 points, +15% bleed magnitude, with a "+12% attack damage against bleeding enemies" node on the way.
  4. **Overwhelm**: 7 points, +75% two-handed damage in total.
  5. Later: **Slicing Stance** (5 points, "Skills used while Readied have 40% increased Bleeding Magnitude". **Unverified** whether Blood Stance counts as Readied), and Reverberating Parry (8 points). Parried magnitude is worth more here, because the hit that consumes it is bigger.
- **Mastery:** Determination (Parried lasts +1s, so the consumer lands in time), or Conviction if two sets may share a mastery (**unverified**).
- **Size of the gain** (hand estimate): set III's blood wave is about 1.46 (base) × 1.35 (Heavy Swing) × about 1.3 (two-handed nodes beyond set I's pool) ≈ **2.5× set I's**. Bleed is most of your boss damage, so this is the biggest lever on the page.
- **Cost in set points:** set III's nodes are free while it's no bigger than set I or II. Each set has about 9 paid nodes today, so set III gets about 9 free now. Steps 1 and 2 (8 nodes) are free today. Steps 3 and 4 (13 more) stay free as sets I and II grow along their existing plans. The real costs are a two-handed sword and set III's current crossbow.
- **Risks:**
  - The swap time into and out of set III per parry cycle.
  - Set I's bleed nodes lose value, so move set I toward hit damage (Initiative, Spirit of Daresso).
  - Combat lab can model it once a two-hander save exists. Its sim already has one active bleed and per-skill supports.

### Perforate in set III: a second job, not a replacement (RF's question, 2026-12-21)
**What changes with a two-hander** (PoB `act_str.lua`, **verified**):
- Every part of Perforate has "20% less damage while dual wielding", and a two-hander removes that.
- With a two-handed weapon, the drill's area is doubled.
- The drill hits every 0.15s for 29% (gem level 9), with a 100% chance to Bleed and **400% more Bleeding magnitude**. So each drill hit bleeds like a 145% hit.
- Used from Ready Stance, it skips straight to the drill.
- In Blood Stance, the drill's first hit also releases a Blood Nova: 155% per wave, which inflicts Bleeding.

**Bleed size**, as % of a one-hander's hit. Only the strongest bleed counts. Set III multipliers are about 1.46 (two-handed base) × 1.35 (Heavy Swing) × about 1.3 (two-handed nodes), roughly 2.56 in total:

| Bleed source | Needs | Bleed size |
|---|---|---|
| Set III Sword Slash blood wave | A Blood Stance, from a parry or a Frenzy Charge | 237% × 2.56 ≈ **607%** |
| Set III Perforate drill | Nothing: any time, any phase | 145% × 2.56 ≈ **371%** |
| Set I Sword Slash blood wave (today's main bleed) | A Blood Stance | 237% |
| Set I Perforate drill (dual wield) | Nothing | 145% × 0.8 ≈ 116% |

**Verdict:**
- **It doesn't beat Sword Slash for the snapshot.** The blood wave from a parry still sets a bleed about 1.6× bigger, so keep Sword Slash as Concept A's payoff.
- **It does earn a distinct job: the no-parry bleed.** When a boss isn't swinging in melee (ranged phases, bosses you can't parry, or the gap after an 8-second bleed runs out), set III Perforate sets a bleed about 1.6× bigger than today's main one, with no parry and no Blood Stance.
- That's the job it never had in the dual-wield sim. There it was a filler competing with Sword Slash, and it carried the 20% penalty.

**Setup:**
- Bind Perforate to set III only. It's one gem, so its supports apply in whichever set it fires from.
- Supports: Heavy Swing and Brutality II. **Ancestral Crescendo** (tier 5, blue) boosts the drill, which is its Final Strike. Meta Perforate builds run it, but it costs 5 Int you'd have to find.
- **Retaliate I** isn't the stun angle you'd want. It gives more damage while *you* have Heavy Stun buildup, so it only pays off when you're taking hits. Drop it.
- The Heavy Stun angle is weak: stun builds from total damage, and the drill's many small hits don't beat Sword Slash's. Overwhelm's +15% stun buildup is a side bonus.

**Cost:** it's a gem you own (level 6, cap 9 now). It competes with nothing in set III's passive pool, because it uses the same bleed and two-handed nodes as Concept A.

**Tests:**
1. Swing-free bleed: put Perforate on a boss from set III, then check that the bleed number beats set I's blood wave.
2. Does a bleed from a set III drill survive the swap to set I? This is the same snapshot check as Concept A.

### Concept B: "Stormbreaker", the Shock snapshot set
- **Job:** apply the strongest Shock before the parry.
  - Shock raises all damage taken, bleed included.
  - A bigger hit gives a better Shock chance, and Shock magnitude is also sized when it's applied (**unverified**).
- **Setup:**
  - Charged Slash (unbound) fired from set III with a two-hander.
  - A Soul Core of Xopec in the two-hander ("25% increased Magnitude of Shock").
  - Set III pool: the lightning line → **Flash Storm** (6 points: +30% Shock chance, 15% lightning penetration).
- **Swap timing:** you start the boss in set III anyway, so it merges into Concept A's opener: shock, parry, bleed, all in set III.
- **Cost:** the shock nodes compete with A's bleed nodes for set III's free slots. A needs about 21 nodes, and A plus B about 30, so B pushes set III past the other sets and starts costing real points.
- **Weak spot:** Charged Slash may hit with both swords when dual wielding (PoB marks it to show hits with both weapons). If so, a two-hander doesn't raise its Shock chance much. Compare the tooltip hit in set I and set III before buying anything.

### Concept C: "Executioner", a big-hit set for free damage windows
- **Job:** dump damage while a boss is stunned, mid-phase, or otherwise standing still.
- **Now:** **Agnar** with Fangs of Agnar, a cold burst (details below).
- **At level 41:** **Worldcutter** (tier 11). You channel it, then one 2.67-second cleave lands. From Blood Stance it leaves Blood Ground.
  - Set III pool: Overwhelm, Colossal Weapon (6 points), Crushing Fear (8 points, "Empowered Attacks deal 35% increased Damage"). Intimidate under Ruin empowers an extra attack.
- **Weak spot:** it doesn't touch the parry/bleed window (see the Agnar pressure test below). It's the most fun burst of the three and the least multiplicative.

### Recommendation
**Concept A.** It's the only one that turns a two-hander's real advantage, bigger hits, into the thing your boss damage is built on: one strong bleed. It also gives each set a clean job:
- Set III sets up and snapshots.
- Set I sustains.
- Set II clears.

Its first 8 nodes are free today.

**Tests in order:**
1. **Snapshot check.** In game, does a bleed set in set III keep its damage after you swap to set I? Watch the boss's bleed number, or the damage log.
2. **Strongest-only check.** Does set I's smaller bleed replace it? It shouldn't.
3. **Swap cost.** Time from Parry in set III to the first set I hit.
4. **Combat lab.** A save with a two-hander in set III, scored with Concept A's opener against today's.

Fold Concept B in later if the Charged Slash tooltip shows a real gain in set III.

## Concept C detail: Agnar and other two-hander ideas
Earlier pass (a niche skill on a two-hander). The structural concepts above supersede it. Two-hand-sword-only skills in PoB's data: Fangs of Agnar, Worldcutter and Blade Plunge. Maces add Supercharged Slam and the armour-break slams.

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
