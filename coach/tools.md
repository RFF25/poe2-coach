# Using the tools

`README.md` has the full detail. This is what a coaching session needs. Run everything from the repo folder.

## See the character now
```
python now.py          the character as last refreshed, plus everything the game log saw since
python now.py --fresh  download the character from GGG first
python now.py --gear   add every mod on the worn gear
```
It prints level, stats, attribute shortfalls, skills and supports, gear, passives by set, and what is missing from the plan's next milestone.
- **Passives, level-ups, deaths and areas** come from the game log and are live to the second.
- **Gear and gems** come from the save, so use `--fresh` when RF has just changed some. If a change is missing, it may need an area change in game first (unverified).
- **Skill bindings** are in neither. PoB's save has set flags on each skill, but they are PoB's own defaults, not the game's. Ask RF.

## Keep it refreshed
- `Start Headless Sync.cmd` runs in the background and refreshes every 15 minutes while the game runs. `--fresh` asks it for an early refresh, at most once a minute. Start it again after a reboot.
- With nothing in the background, `--fresh` does the refresh itself.
- It won't run while Path of Building from the planner folder is open, because both would use the same login.
- If GGG refuses the login, RF signs in again once in the live planner.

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
