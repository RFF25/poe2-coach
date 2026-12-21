# PoE2 coach

This repo is RF's personal Path of Exile 2 coach: a local second-screen dashboard ("Exile's Advisor") plus the build knowledge Claude coaches from. Read `coach/goals.md` before giving any build advice. It holds RF's own goals, and they override generic meta advice.

## The character
- **Mithrilborne**, a Duelist who ascended as a **Master at Arms**. Manifold Master (the third weapon set) is the first ascendancy node taken.
- Current weapon-set plan: `coach/weapon-sets.md`.
- What to borrow from the 1.0 meta, ranked: `coach/meta-steals.md`.

## How the app works (short)
- `advisor.py` is a FastAPI server on 127.0.0.1:8765 that serves `web/`. It reads the game log (Client.txt) into `.advisor/journal.sqlite`: areas, level-ups, deaths and passive changes.
- `pob_worker.py` runs PoB-PoE2 v0.26.0's Lua engine (in `.advisor/pob`) on PoB saves. `compare.lua` is the entry point. `plan.lua` measures skill parts, and `sequence.lua` simulates a 20-second boss fight that opens with a parry.
- `live_planner.py` drives a portable PoB (`.advisor/planner`) that re-imports the character every 15 minutes while the game runs. It installs `pob-ext/AdvisorSync.lua` and the Main.lua hooks on every launch.
- `.advisor/` is gitignored and holds the user's data and the engines. Never commit it.
- The character the app follows comes from `ADVISOR_CHARACTER`, then `.advisor/character.txt`, then the newest planner save (`settings.py`).

## Conventions
- Tests: `python -m unittest test_advisor test_scene test_plan test_sequence test_live`, plus `node test_model.js test_learning.js test_survival.js test_build.js`. Cases that need the local engine skip without it.
- Use PoB-PoE2 v0.26.0's data (`src/Data`, `src/TreeData/1_0`) for exact skill and node text. Game facts change with patches, so check them rather than relying on memory.
