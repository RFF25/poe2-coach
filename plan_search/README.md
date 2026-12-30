# Endgame plan search

Chooses, orders and writes the passives in `coach/endgame-plan.json`. It uses the PoB-PoE2 v0.26.0 engine in `.advisor/pob`; in a git worktree it finds the main checkout's copy. Needs `numpy`, nothing else.

**Copy the live save first and point `ADVISOR_SAVE` at the copy.** The live save changes while RF plays, and one search must see one character.

1. `search.py OUT_FOLDER --tough 0.4,0.75,1.0`: one tree per balance of damage and toughness. Three rounds take about 5 minutes. `--respec` also allows refunds.
2. `compare.py NAME=FOUND.json ...`: today, the current plan and the found trees side by side.
3. `assemble.py FOUND.json OUT.json --first M1:35743,62237`: orders a tree into milestones. Best value first leaves toughness and long chains until last, so pin what should come sooner. Score the result with `compare.py --stages OUT.json`.
4. `writeplan.py ORDERED.json`: checks every connection and the point budget, then replaces the passives in the plan. Update `coach/endgame-plan.md` to match.

`engine.lua` and `engine.py` keep one engine session open and score trees. `profiles.py` turns the save into the characters a plan is judged on. `graph.py` is the passive tree.

`balanced-order.json` is the order behind the current plan: `search.py --tough 0.4,1.0,1.5` and `--tough 0.6,0.75` on the 12:46 save of 2026-12-21, tree 0.75, then `assemble.py --first M1:35743,62237 M2:49618,23227,33216,56978 M3:4661` and `writeplan.py`. Set 3 was chosen by hand and by a separate healing search, and `writeplan.py` leaves it alone.

What it assumes: every empty jewel socket holds a middling Ruby, RF moves during Bloodied Blade and Charged Slash but not Sword Slash, and Herald of Blood adds its 20% bleeding magnitude. The search never takes a locked passive (Master of the Arena), so compare its trees with the plan before trusting them.

What it can't see: Rage (score that by hand, `build.md`), mana, Intimidate's shockwaves, Spirit of Daresso, and the grenade totem. It counts Blood Stance as Ready Stance, which the game's keyword text confirms.
