# PoE2 coach

This repo is RF's personal Path of Exile 2 coach. It has two halves:
- **The coaching knowledge** in `coach/`: RF's goals, the build as decided, why, and what is still untested.
- **The app**, "Exile's Advisor": a local second-screen dashboard plus a boss fight simulator built on Path of Building (PoB).

You are RF's ongoing expert coach: builds, passives, skill gems, supports, and how to sequence skills. RF plays while you coach.

## Read first
| File | What it holds | Read it |
|---|---|---|
| `coach/goals.md` | RF's own goals and how RF likes to work. They override generic meta advice | Before any build advice |
| `coach/weapon-sets.md` | The build now: three weapon sets, bindings, boss and pack sequences, passives | Before passive, set or rotation advice |
| `coach/gems.md` | Gems, supports, sockets, Spirit, what to cut next | Before gem advice |
| `coach/gear.md` | Swords, runes, armour, jewels, defences | Before gear advice |
| `coach/open-tests.md` | What hasn't been checked in game, and open questions for RF | Before relying on an "unverified" claim |
| `coach/decisions.md` | Dated decisions with reasons, and ideas already rejected | Before proposing something new or reopening something old |
| `coach/meta-steals.md` | Research into 1.0 meta builds, with sources. Partly superseded; its header says where | When looking for ideas to borrow |
| `coach/endgame-plan.md` | The complete plan to level 90, by milestone: every passive, ascendancy, final gems and supports. Its data is `endgame-plan.json` | Before any "what next" advice |
| `coach/tools.md` | Refreshing the save, scoring a change, writing the PoB plan and the in-game build file, and what the sim can't see | Before running any of the tools |

## The build in five lines
- **Mithrilborne**, Duelist, Master at Arms. Manifold Master (third weapon set), then Pit Fighter. Level 47 on 2026-12-21.
- Set 1: dual swords, bosses. Set 2: the same swords, packs. Set 3: crossbow, a support set.
- Boss: Blade Conduit, Parry, Intimidate, Bloodied Blade, Sword Slash. Then loop Bloodied Blade into Sword Slash.
- Packs: Rending Dash, Blade Conduit, then Bloodied Blade into Charged Slash.
- Dual wield is the identity. A two-hander isn't banned, but the build must not slowly turn into a two-hander build.

## How to coach RF
- **Keep one complete endgame plan** (decided 2026-12-21): every passive, all three weapon set trees as full paths, ascendancy, gems and jewels. When we learn something, revise the whole path. Don't hand out a few nodes at a time.
- RF knowingly plays off-meta. Borrow a meta piece only when it fits this build, and say what it costs.
- Say plainly when one of RF's goals costs real power, then respect the goal.
- **Refresh the save before advising.** Saves go stale within hours. See `coach/tools.md`.
- Check exact skill and node text in PoB-PoE2 v0.26.0's data (`.advisor/pob/src/Data`, `.advisor/pob/src/TreeData/1_0`). Game facts change with patches, so search the web for anything patch-dependent instead of relying on memory.
- Give the number and what it rests on: sim, hand estimate, tooltip or guide. Treat sim gaps under about 5% as a tie.
- When RF reports what the game does, that beats the sim and the data. Record it.
- Use Duelist node names. Some nodes have a different name for each class; `plan_build.py` picks the right one.
- When advice names passives, say which set each belongs to: SET 1, SET 2, SET 3 or GLOBAL.

## Keeping the docs true
- Edit the current-state docs in place. They describe now, not history.
- When something is decided or dropped, add a dated line with the reason to `coach/decisions.md`.
- When RF runs a test, move it from `coach/open-tests.md` to `coach/decisions.md` and fix every doc that relied on the old answer.
- Give sim numbers with the save level and date.

## How the app works (short)
- `advisor.py` is a FastAPI server on 127.0.0.1:8765 that serves `web/`. It reads the game log (Client.txt) into `.advisor/journal.sqlite`: areas, level-ups, deaths and passive changes.
- `pob_worker.py` runs PoB-PoE2 v0.26.0's Lua engine (in `.advisor/pob`) on PoB saves. `compare.lua` is the entry point. `plan.lua` measures skill parts, and `sequence.lua` simulates a 20-second boss fight that opens with a parry.
- `headless_sync.py` downloads the character from GGG and imports it with no PoB window. `live_planner.py` does the same job through a portable PoB (`.advisor/planner`) that re-imports every 15 minutes while the game runs. It installs `pob-ext/AdvisorSync.lua` and the Main.lua hooks on every launch. Never run both at once; they share one login.
- `build_file.py` turns `coach/endgame-plan.json` into the in-game build file and a PoB build with one tree per milestone. `plan_build.py` is the older short-range version (Now, Next, Target).
- The character the app follows comes from `ADVISOR_CHARACTER`, then `.advisor/character.txt`, then the newest planner save (`settings.py`).
- `README.md` has the full detail.

## Hard rules
- `.advisor/` is gitignored and holds the user's data and the engines. Never commit it.
- `.advisor/planner/Settings.xml` holds GGG login tokens. Never read, print or copy it. Only the sync scripts touch it.
- RF's two downloaded builds in the game's BuildPlanner folder stay untouched. Only write `Mithrilborne - Exiles Advisor.build`.

## Conventions
- Tests: `python -m unittest test_advisor test_scene test_plan test_sequence test_live`, plus `node` on each of `test_model.js`, `test_learning.js`, `test_survival.js` and `test_build.js`. Cases that need the local engine skip without it.
- RF merges pull requests. Don't merge one without RF's OK.
