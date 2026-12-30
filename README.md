# Path of Exile 2 coach

A coach that knows the live character. Open a Claude Code session in this folder and talk while you play. `CLAUDE.md` tells the session what to read and do, and `coach/` holds the goals, the build, the plan to level 90 and every decision.

1. Before playing, double-click **Start Headless Sync.cmd**. It refreshes the character every 15 minutes while the game runs.
2. `python now.py` prints the character right now: stats, gems, gear, passives by weapon set, and what is missing from the plan. `--fresh` downloads the character first, `--gear` adds item mods.

Everything below is reference for the older dashboard and the engine setup. From the dashboard, RF uses the **Next passive point** and **Next unlock** cards on the Build tab, which is where it opens. The **What sells** tab lists which spare yellows are worth listing, and what runes, alloys, essences, uncut gems and orbs sell for.

# Exile’s Advisor (the dashboard)

Double-click **Start Advisor.cmd** on Windows. It starts a loopback server and opens a dedicated Chrome or Edge window on the first secondary screen. Use the full-screen button to fill the monitor. Close the window to stop watching. The server winds down after five minutes without dashboard requests. Reopening the launcher picks up missed log lines.

## Play mode

The default view needs no setup. It reads Client.txt every two seconds while open. It backfills missed entries on restart and tracks area visits, session time including idle time, level changes, deaths, and passive allocations and refunds. Levels and deaths use the pinned character. Passive changes and areas are client-wide. The app filters consecutive repeated allocations. It compares session counts with up to five previous sessions with named events and flags repeated deaths within ten minutes. Advice is a suggestion to test, not a diagnosis.

**Survival check** reads the newest PoB save named after the pinned character. It shows the biggest single hit of each damage type that character survives at full health, names the weakest (chaos is listed but never leads the advice) and picks the first worn piece to replace: empty slots, then pieces with no life or resistance, then the lowest item level. Uniques are never called outdated. It warns when the save is from an earlier level. Flasks, dodging and boss mechanics are not modelled.

No automatic screen, keyboard, recording or clipboard monitoring occurs. Skill casts and damage are unavailable from this log. Use Combat Lab for optional measurements.

## Build

**Next passive point** sits on top. It repeats the next step in `coach/endgame-plan.json` and nothing else, including what a weapon set point would buy in each set. The save says what is taken and the game log adds points spent since, so it moves on within seconds. It doesn't ask for passives RF has refunded.

**Next unlock** follows: first any picks made by hand, because the engine can't score them, then the best support for the next third slot, for a swap today, and for the next fourth slot, with the gain on bosses, on packs or in life a second. `unlock.py` works it out about 30 seconds after each new save, keeps the answer in `.advisor/next-unlock.json`, and prints the same thing in a terminal. It leaves out anything RF lacks the attributes or Spirit for, and names the best of those separately.

The rest of this tab opens with the **Older analysis** button, because it keeps one processor core busy for a minute or two after every area change.

The Build tab judges rotation, supports, passives and new skills by one number: damage to a single boss at your level over a 20 second fight that opens with a parry. It reads the newest PoB save named after the pinned character, takes about a minute after each new save or enemy change, and runs below normal priority. Results stay in memory until the save, enemy, tier or guide changes.

Path of Building measures every part of every skill: strike, shockwave, explosion, blood wave. `sequence.lua` then plays those numbers out with rules for Ready and Blood Stance, Parried, Frenzy Charges, cooldowns, mana, Rage, Shock and the strongest single Bleed. `plan.lua` connects the two and runs four searches:

- **Rotation**: every loop of up to four steps (the basic attack may repeat up to four times per step), compared with holding the basic attack at three hand speeds. Loops the mana pool cannot sustain are rejected. Openers after a parry are judged on their first six seconds.
- **Supports** (used inside the rotation and new skill scores; the page shows Next unlock instead): the best pair per skill in that rotation, sharing the attribute budget. It also tries a rotation built around ideal supports and shows it when it wins by 2%.
- **Passives**: every target within six points, its gain per point, and the next five points spent together. Toughness averages the biggest survivable hit and PoB's effective hit pool. Passives in the chosen guide are marked.
- **New skills**: modelled skills you do not own but could use at this level, with their own best supports.

Corrections made in memory, never in the engine's files. They were written for PoB 0.26.0, and every result names a different engine version so you can recheck the numbers in PoB: PoB 0.26.0 ships the new sword and dagger skills without a melee flag, so "Melee Damage" passives did nothing for them. This is filled in for every tab. It also misses the second weapon's hit on Cyclone and on Sword Slash's shockwave. This is corrected on the Build tab only.

Assumptions: one target, every hit lands, Parried lasts two seconds (community guides, not game data), entering a stance takes no extra time, Perforate's drill hits three times. Ruptured bleeding, Intimidate's shockwaves and bonuses against bleeding enemies are not counted. Skills without their own rules use a simple one-hit model and are listed. Clearing speed is not scored.

## What if?

### Optional 15-minute refresh

Open **Start Live Planner.cmd** once before playing. Keep the dedicated portable PoB window open behind the game. The timer depends on PoB rendering frames, so leave it unminimized. Use the regular planner separately for manual edits. The live launcher reserves AdvisorLive.xml as disposable working storage. It imports one character: the name in `ADVISOR_CHARACTER` or the first line of `.advisor/character.txt`, otherwise the newest save in `.advisor/planner/Builds`. It uses PoB's existing authorization and import controls. If prompted, authorize through PoB yourself.

The helper checks Windows process names every three seconds. Only a running PoE2 client enables scheduled imports. The first eligible refresh runs at startup, then at most once per 900 seconds. No input or focus changes are sent. The original manual save is preserved. The window only downloads: `live_planner.py` imports the character in the headless engine, so a planner update can't break it. Live/<character>.xml is updated only after that import and validation. The newest matching save wins. To pause, close the live planner or create .advisor/planner/pause-sync.txt. Status is in .advisor/planner/advisor-status.txt. Since 1.0 the game reports campaign quest rewards as hidden passives, which PoB 0.26 ignores and unticks on every import (PoB-PoE2 issue #2835). After each import the sync ticks every reward it can identify: all of them through Act 5 except Qimah's Seven Pillars. A choice reward takes the option the game names, or keeps the earlier pick. Other quest boxes keep whatever was ticked before the import, so tick later rewards once in the live planner and save. The extension lives in `pob-ext/AdvisorSync.lua`. Each launch copies it into the planner and adds three hooks to PoB's Modules/Main.lua, keeping the original as Main.lua.original, so a PoB update no longer removes the sync. If an update changes Main.lua so the hooks no longer fit, the launcher says so and does not start.

### Refresh without the planner window
**Refresh Character.cmd** refreshes the same character once, with no PoB window. It reuses the GGG login the live planner's PoB saved in `.advisor/planner/Settings.xml`, downloads the character from GGG's API, imports it with the headless engine (`sync.lua`, the same import and quest-reward fix as the live planner) and updates Live/<character>.xml. It refuses to run while the live planner or any PoB from the planner folder is open: GGG issues a new refresh token on every refresh, and PoB rewrites Settings.xml when it exits, so only one of them may hold the login. A refreshed token is saved back to Settings.xml straight away, so the planner keeps working afterwards. If GGG refuses the login (unused for about a week, or revoked), log in again once in the live planner. The script uses PoB's own OAuth client, so to GGG it is Path of Building reading your character.

**Start Headless Sync.cmd** keeps it running in the background instead of the live planner. While PoE2 runs, it refreshes once at the start and then every 15 minutes: one character download each time, plus a token refresh roughly every ten hours, which is light on GGG's rate limits. Each refresh also renews the login, so regular use keeps the login alive. It holds the live planner's lock, so the two never run together. If you open Path of Building from the planner folder, it skips refreshes until PoB is closed again. `pause-sync.txt` pauses it the same way it pauses the live planner. Status is in `.advisor/planner/advisor-status.txt`. `now.py --fresh` asks it for an early refresh, at most once a minute. To stop it, end the pythonw process.

All skills runs automatically for matching saves. The active tab checks every five seconds. Other tabs check the pinned character every 30 seconds. Refresh Items and Skills and, when needed, Passive Tree and Jewels in the same PoB build and press Ctrl+S. Saving alone does not fetch current gear. The Advisor never reuses PoB credentials.

**Score against** picks the enemy. PoB assumes a level 82 pinnacle boss and the endgame -60% resistance penalty when a save does not say otherwise, and its importer always selects that penalty. The Advisor therefore sets three values on an in-memory copy of the save: enemy type, enemy level and campaign penalty. The level is the last area where the log shows this character levelling up or dying. The penalty follows the highest such area. Without log evidence, both come from the saved character level. Town and hideout levels are ignored. Choose **Enemy set in Path of Building** to use the save unchanged. The line under the selectors repeats what the engine actually used. The example build keeps PoB's defaults.

The batch ranks eligible singles, then tests pairs from the top four per color plus eligible existing supports. The tier cap defaults to 2 and can be changed to match your available uncut gems. Zero-tier entries and lineage supports are omitted. Two sockets per skill and sufficient gem copies are assumed. The planner maximizes the sum of log damage ratios across skills with 5 attribute points per support of its color. It preserves unscored groups and does not price lost utility. These are per-skill estimates, not total rotation damage.

Run **Open Path of Building.cmd**. Use the portable planner's own account authorization in Import/Export Build. Import your character's passive tree and items/skills, set the desired combat configuration and save under the exact pinned character name. Reimport and save when gear changes. The What if? tab watches for saved XML files every five seconds in the portable planner's Builds directory, this project's Builds directory and Documents/Path of Building (PoE2)/Builds. Only use trusted PoB 2 files. A matching filename selects a save automatically but cannot verify its contents or freshness.

Pick an enabled skill and support slot. Click two candidate names to pin them. The engine uses the chosen enemy, PoB's other saved assumptions and standard non-lineage supports at zero quality. Verify conditions, resource costs, available sockets, skill variants and gear requirements before buying. The table models a single skill. Examples are isolated from your journal.

The local engine uses the upstream Windows Lua runtime and HeadlessWrapper from PathOfBuildingCommunity/PathOfBuilding-PoE2 v0.26.0 (3d6df1a6600976d50131baa5698e606f31e51db5). For a new machine, clone that tag into .advisor/pob with src and runtime, and unzip the matching official portable release into .advisor/planner. The calculator runs in a separate process and does not read planner credentials. Keep the planner profile private.


## Combat lab

The lab opens with an illustrative A/B comparison. Choose **Use my skills** for a blank setup. No imported guide supplies combat stats. Compare burst and sustained damage by changing the time window. Select **Edit** to change the order, timing, hit damage, mana cost or number of uses. Use zero damage for delays, or set a sequence to play once and let a lingering effect run.

The model expects effective non-critical damage per connected hit after defenses. It multiplies by hits, hit probability, expected critical multiplier and the strongest active hit boost. Each step spends mana at the start and delivers hits on completion. The strongest ongoing effect deals damage for its own duration. Boosts and ongoing effects apply with certainty. It does not infer cooldowns, gear, charges, mana availability, attack animations or specific PoE2 ailments. Use a configured Path of Building result or measured damage per use to estimate inputs.

### Field testing

1. Choose **Test A** or **Test B**. Label a solo boss and phase consistently. Enter start and end readings plus elapsed time manually or choose **Arm F8**. Windows reserves F8 until the trial finishes, expires or is canceled.
2. With the game in front, press F8 just before the first action and again at the end of the opening. The optional checkbox requests one top-center HUD crop per keypress. The timer expires after two minutes waiting or two minutes of measurement. Read both counters yourself. Blank images can occur with some graphics modes. Never combine counters across a reset.
3. For one isolated skill, expand **Measure this skill for future combos** and count completed uses. The editor can reuse the effective damage and timing at the same level. The estimate includes misses and criticals. It is specific to that setup and target. Test a new combo on separate attempts.
4. The field panel shows median DPS for the same character, level, target label and sequence within 5% of the selected duration. Prediction gaps use each trial's actual elapsed time. Change the setup name when gear or passives change. History lets you exclude interrupted trials, restore a snapshot or export JSON.

## Personal insights

- Use **Scenario & cost** in your own lab to save a question and the difference from A to B. Keep A as the baseline. For example, use “Add a setup attack” as the change label on both 3s and 10s tests. The labels autocomplete. Field trials automatically preserve the current setup pair.
- Keep the target, phase and shared gear label consistent. Change the label when gear, passives or patch conditions change. Character, level, window and exact setup must match. An attempt outside ±5% of its intended window stays in history. Excluded trials never count. Use **Evidence** to inspect a comparison.
- The first decision requires three included runs on each side. Overlapping ranges, zero baseline damage or differences below your character’s minimum gain (5% initially) block an upgrade recommendation. These are conservative rules of thumb. A bigger sample can reveal more variation.
- Enter B's extra cost, currency and optional budget. The advisor uses measured median DPS to show value per unit and cost per 1% improvement. It does not read prices or buy items.
- The lab adjusts estimates using the median ratio of actual to predicted damage after three matching runs. Insights checks later positive-damage trials against earlier observations and reports median absolute percentage error. Reusing a change label reveals patterns in relative gains from separate comparisons without pooling raw damage across levels.
- Record what interrupted a trial to get a targeted follow-up. Sessions with character level-ups, deaths, linked trials or notes appear under **Session review**. Trials opened with an active log are linked to that client session. A takeaway follows you into the next experiment. Area counts are client-wide. The log cannot identify the cause of death.

To open the Insights view directly use `pythonw launch.py --insights`.

## Journal and references

- **Watching log** means the dashboard can read Client.txt. **Game closed** means the last client session ended gracefully. **Log quiet** means the file hasn't changed in three minutes. An active log alone cannot confirm that a character is in combat or even signed in.
- **Settings** pins the name used for deaths and level-ups and selects a local reference guide. If you switch characters, change the pin. Party events share the log. Areas and session boundaries describe the client and cannot be assigned reliably to one player.
- **Guide reference** shows ideas by level. Click any roadmap row to preview it or undo a review. **View build** includes unscheduled targets. These are independent of your experiments.
- **Activity** defaults to the latest calendar day in the log. Use the dropdown for individual game sessions, including ones without a level-up. **Highlights** filters to the pinned player's deaths and level-ups. Areas count distinct identifiers. Repeated visits appear individually in the feed. Unknown area IDs remain visible.

## Local files

The dashboard checks the English Steam client log and Build Planner folder every two seconds. The SQLite journal at `.advisor/journal.sqlite` stores a separate profile for each pinned character, including experiments, scenario settings and takeaways. Preserve this file when moving the project. **Export memory** downloads the character profile as JSON. Chat and HUD images are excluded. No external service is used.

Browser settings and guide review marks remain local to each browser. On first use, a character without a database profile imports the old experiments from the browser opening that character. The old browser copy stays intact. Once the database profile exists, other windows use it. A stale window cannot overwrite a newer save. Export pending edits if a conflict appears, then reload. Older trials lack intended windows and session links and are omitted from retrospective forecast checks.

To override defaults, set `POE2_LOG` to the full Client.txt path, `POE2_BUILDS` to a BuildPlanner folder, `ADVISOR_DATA` to a local data folder or `ADVISOR_PORT` to change the loopback port. The default URL is http://127.0.0.1:8765/. The launcher records startup diagnostics under `.advisor`.

## Development

Python 3.12 with FastAPI, Uvicorn and Pillow. Run `python -m pip install -r requirements.txt` on a fresh machine. `python advisor.py` serves the dashboard. Run `python -m unittest -v test_advisor test_scene test_plan test_sequence test_live test_now`, `node test_model.js`, `node test_learning.js` and `node test_survival.js` for synthetic tests. Cases that need the local engine, the planner or a real save are skipped without them. `test_sequence` and `test_live` need `lupa` (kept in `.advisor/python`). `python check_ui.py` additionally needs Playwright, Edge and this installation's two build files and the original character's log history. It uses an isolated journal, a simulated timer and headless browsers.

[GGG third-party guidelines](https://www.pathofexile.com/developer/docs) · [Act 2 area reference](https://poe2db.tw/us/Act_2)

This product isn't affiliated with or endorsed by Grinding Gear Games in any way.

## Your own build file
`python plan_build.py .advisor/planner/Builds/Live/Mithrilborne.xml Mithrilborne-plan.xml` writes a Path of Building build from the live save. It has three tree sets (Now, Next, Target) with weapon set I, II and III nodes, a note on each planned node, the boss config the coach sims with, and a Notes tab with the rotation and open tests. The planned nodes are the `NEXT` and `TARGET` lists in the script; they predate `coach/endgame-plan.json`, which `build_file.py` uses instead. Import it in Path of Building with Import/Export Build, or put it in the Builds folder (not Builds/Live, which the planner overwrites).
