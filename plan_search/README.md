# Endgame plan search (as run on 2026-12-21)

These are the scripts that produced `coach/endgame-plan.json`, copied as they ran in the cloud session. They use hard-coded paths (`/home/user/pob` for PoB-PoE2 v0.26.0, `/home/user/full` for working files, `/home/user/sim/shim.lua`), so adjust those before re-running. They need Python with `lupa` (LuaJIT).

1. `graph.py`: passive tree graph from PoB's `tree.lua`. `gems.py` writes `gems.json` from `Data/Gems.lua`.
2. `ev.py`: headless PoB. It loads a save once, then scores a tree (node → set) for Sword Slash and Bloodied Blade in set I and Charged Slash in set II, plus life and EHP.
3. `greedy.py SAVE_TREE.json TRACK BUDGET OUT.json [MAXCOST]`: greedy value-per-point search. Track 0 is global (45% boss, 30% clear, 25% EHP), 1 is set I (boss), 2 is set II (clear) and 10 is global defence (EHP).
4. `ggreedy.py GROUP SET METRIC N`: greedy support search for one skill group.
5. `assemble.py`, `writeplan.py`: merge the picks into milestones and write `coach/endgame-plan.json`. `mscmp.py` and `cmp.py` score each milestone against the save.

The base save was the level 47 live save with character level 90, a level 83 boss, −60% resistance penalty, enemy Bleeding on, resistances capped by a custom mod, and both swords copied into the set II slots.
