# Using the tools

`README.md` has the full detail. This is what a coaching session needs. Run everything from the repo folder.

## Refresh the character
- **One refresh:** `Refresh Character.cmd`, or `python headless_sync.py`. It downloads Mithrilborne from GGG and updates `.advisor/planner/Builds/Live/Mithrilborne.xml`.
- **Every 15 minutes while the game runs:** `Start Headless Sync.cmd`. It has to be started again after a reboot.
- The last result is in `.advisor/planner/advisor-status.txt`. Check its time before trusting the save.
- It won't run while Path of Building from the planner folder is open, because both would use the same login.
- If GGG refuses the login, RF signs in again once in the live planner.
- The import doesn't show which set each skill is bound to. Ask RF.

## Score a gem, gear or passive change
1. Copy the live save into memory and edit the copy. Never edit the live save.
2. Run it through the app: `whatif.calculate(whatif.configure(raw, None, 'boss'), -3, tier)`.
   - `raw` is the save's contents. `tier` is the highest support tier to search.
   - Compare `now.fight` between versions. Each run takes about 50 seconds.
3. Use `'normal'` instead of `'boss'` for Heralds and clear skills.
4. Set `tier` high enough. Searches capped at tier 2 missed Heavy Swing and Heft, the biggest gem upgrade so far.
5. For passives against bleeding enemies, add the PoB setting `conditionEnemyBleeding` to the copy. The app doesn't set it.

## What the sim can and can't tell you
Trust the order of options and large gaps. Treat gaps under about 5% as a tie. Ignore the absolute numbers.

It plays a 20-second fight against one boss that opens with a parry. It doesn't cover:
- Clear speed, or anything about packs.
- Misses. Every hit lands, so accuracy looks worthless.
- Intimidate's shockwaves and empowered hits, War Banner, Shocked Ground, Mortar Cannon's damage.
- Spirit of Daresso. PoB doesn't read "Echoed", so it scores 0.
- Area damage on the new sword skills. PoB leaves their area flag blank. RF's tooltip check showed area damage does reach Charged Slash.
- Parried ending on the first hit. The sim keeps it until a consuming skill lands, so it overrates anything else used after a parry.

## Write the Path of Building plan
```
python plan_build.py .advisor/planner/Builds/Live/Mithrilborne.xml .advisor/planner/Builds/Mithrilborne-plan.xml
```
It makes a build with three trees (Now, Next, Target), a note on each planned node, and a Notes tab. The planned nodes are the `NEXT` and `TARGET` lists inside the script, so change those when the plan changes. Keep the output out of `Builds/Live`, which the sync overwrites.

That plan only looks a few points ahead. For the whole path to level 90, use the endgame plan below.

## The endgame plan
`coach/endgame-plan.json` holds every planned node, its set and its milestone. To change the plan, edit that file, update `coach/endgame-plan.md` to match, then write both outputs:
```
python build_file.py coach/endgame-plan.json "<BuildPlanner folder>/Mithrilborne - Exiles Advisor.build" --pob .advisor/planner/Builds/Live/Mithrilborne.xml .advisor/planner/Builds/Mithrilborne-endgame.xml
```
- The first output is the in-game file. The second is a Path of Building build with one tree per milestone.
- Check that every node still connects at each milestone, not just at the end.
- `plan_search/` has the search scripts that chose the nodes. They have paths from another machine in them, so they need adjusting before a re-run. Switch on the two Ready Stance settings next time.

## The in-game build file
The game reads `Documents\My Games\Path of Exile 2\BuildPlanner\Mithrilborne - Exiles Advisor.build` when it starts, so RF has to restart the game to see a change. On this PC, Documents is inside OneDrive.
- It's JSON in GGG's experimental "Build" format, with `passives` and `skills` lists.
- **`weapon_set` numbering, from RF's in-game test:** 0 is set 3 (blue), 1 is set 1 (red), 2 is set 2 (green). Leave it out for a global node.
- Start every passive note with SET 1, SET 2, SET 3 or GLOBAL. RF wants the set named, without colour words.
- Write supports as `{"id": "..."}` objects.
- Leave out Sword Slash (a weapon attack) and Mortar Cannon (a meta gem). The grenade carries a note instead.
- Don't add a `description` field.
- The other two `.build` files there are RF's downloads. Don't touch them.
