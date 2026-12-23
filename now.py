"""Print what is true right now: the character save plus everything the game log has seen since.

  python now.py            the character as last refreshed
  python now.py --fresh    ask GGG for the character first (at most once a minute)
  python now.py --gear     add every mod on the worn gear

The save knows gear, gems, stats and passives by weapon set. The log is live to the second but only knows
passives, level-ups, deaths and areas. Skill bindings are in neither, so ask RF.
"""
import json
import re
import sys
import time
from datetime import datetime
from pathlib import Path
from xml.etree import ElementTree as ET
import gamelog
import headless_sync
import settings

ROOT = Path(__file__).resolve().parent
PLAN = ROOT / 'coach/endgame-plan.json'
TREE = ROOT / '.advisor/pob/src/TreeData/1_0/tree.lua'
CHECKS = ROOT / '.advisor/gear-checks.json'  # written by trade.py
SLOTS = ('Weapon 1', 'Weapon 2', 'Helmet', 'Body Armour', 'Gloves', 'Boots', 'Amulet', 'Ring 1', 'Ring 2', 'Belt')  # as in trade.lua
SETS = {0: 'GLOBAL', 1: 'SET 1', 2: 'SET 2', 3: 'SET 3'}
TAIL = 4_000_000  # bytes of log to read: several play sessions
HEADER = re.compile(r'(Rarity|Unique ID|Item Level|LevelReq|Implicits|Quality|Armour|Evasion|Energy Shield|Ward|Sockets|Rune): ?')

def node_names(cls, path=TREE):
    """node id -> name. Some nodes are named differently for each class, so prefer this class's name."""
    try:
        text = path.read_text(encoding='utf-8')
    except OSError:
        return {}
    names = {}
    for nid, block in re.findall(r'\n\t\t\[(\d+)\]=\{\n(.*?)\n\t\t\}', text, re.S):
        name = re.search(r'\n\t\t\tname="([^"]*)"', '\n' + block)
        own = re.search(r'\n\t\t\t\t(?:\[")?' + re.escape(cls) + r'(?:"\])?=\{(.*?)\n\t\t\t\t\}', block, re.S)
        renamed = own and re.search(r'\bname="([^"]*)"', own[1])
        if renamed or name:
            names[int(nid)] = (renamed or name)[1]
    return names

def ids(text):
    return {int(n) for n in (text or '').split(',') if n}

def passives(root):
    """node id -> weapon set, 0 for global."""
    spec = root.find('Tree').findall('Spec')[int(root.find('Tree').get('activeSpec', '1')) - 1]
    taken = dict.fromkeys(ids(spec.get('nodes')), 0)
    for n in (1, 2, 3):
        part = spec.find(f'WeaponSet{n}')
        if part is not None:
            taken.update(dict.fromkeys(ids(part.get('nodes')), n))
    return taken

def skills(root):
    """(skill, level, quality, supports) for each socketed skill. PoB repeats granted skills, so names are unique."""
    seen = set()
    box = root.find('Skills')
    chosen = next((s for s in box.findall('SkillSet') if s.get('id') == box.get('activeSkillSet')), box)
    for group in chosen.findall('Skill'):
        gems = [g for g in group.findall('Gem') if g.get('nameSpec')]
        if group.get('enabled') == 'false' or not gems or gems[0].get('nameSpec') in seen:
            continue
        seen.add(gems[0].get('nameSpec'))
        yield (gems[0].get('nameSpec'), gems[0].get('level'), gems[0].get('quality'),
               [g.get('nameSpec') for g in gems[1:]])

def gear(root):
    """(slot, name, runes, mods) for each worn item."""
    box = root.find('Items')
    items = {i.get('id'): i for i in box.findall('Item')}
    worn = next(s for s in box.findall('ItemSet') if s.get('id') == box.get('activeItemSet'))
    for slot in worn.findall('Slot'):
        item = items.get(slot.get('itemId'))
        if item is None:
            continue
        lines = [line.strip() for line in (item.text or '').strip().splitlines() if line.strip()]
        first = next((i for i, line in enumerate(lines) if i and HEADER.match(line)), len(lines))
        yield (slot.get('name'), ', '.join(lines[1:first]), [l[6:] for l in lines if l.startswith('Rune: ')],
               [l for l in lines[first:] if not HEADER.match(l)])

def worn(root):
    """slot -> text that changes when the item does, for the slots trade.py ranks."""
    return {slot: ' | '.join([name, *mods]) for slot, name, _, mods in gear(root) if slot in SLOTS}

def checks(name, path=None):
    """slot -> what trade.py last saved for this character."""
    try:
        return json.loads((path or CHECKS).read_text(encoding='utf-8')).get(name, {})
    except (OSError, ValueError):
        return {}

def gear_check(items, saved, level):
    """One line: which slots are due for a trade.py ranking, or when the next one is."""
    if not saved:
        return 'Gear check: due now, none recorded. Run python trade.py'
    changed = [s for s in items if s in saved and saved[s]['item'] != items[s]]
    due = [s for s in items if s not in saved or s not in changed and saved[s]['next'] <= level]
    later = [saved[s]['next'] for s in items if s in saved and s not in changed]
    if due or not later:
        text = f"Gear check: due now{' for ' + ', '.join(due) if due else ''}. Run python trade.py"
    else:
        text = f'Gear check: next at level {min(later)}'
    return text + (f". Changed since the last check: {', '.join(changed)}" if changed else '')

def events(name, path=None, tail=TAIL):
    """(time, kind, detail, number) from the end of the log, keeping only this character's levels and deaths."""
    try:
        with open(path or gamelog.LOG, 'rb') as log:
            log.seek(0, 2)
            log.seek(max(0, log.tell() - tail))
            lines = log.read().splitlines()
    except OSError:
        return []
    found = []
    for line in lines:
        event = gamelog.parse(line)
        if event and (event[0] not in ('level', 'death') or event[1] == name):
            stamp = datetime.strptime(line[:19].decode(), '%Y/%m/%d %H:%M:%S')
            found.append((stamp, event[0], event[2], event[3]))
    return found

# RF's sheet on 2026-12-23 read 29% cold and 17% lightning in Act 5: a -40% penalty, plus 5% on each element that GGG's data
# doesn't list. Probably the three tests in Act 4's Halls of the Dead.
MISSED = 5

def penalty(log):
    """What RF's resistances lose right now, from the furthest act in the game's log. None if the log names no act.
    Areas don't say whose they are, so only those since this character's first level count: RF's older ones reached maps."""
    born = next((e[0] for e in log if e[1] == 'level'), None)
    areas = [gamelog.location(e[2]) for e in log if e[1] == 'area' and born and e[0] >= born]
    if any(a['code'].startswith('Map') for a in areas):
        return MISSED - 60
    acts = [a['act'] for a in areas if a['act']]
    return MISSED - 10 * (max(acts) - 1) if acts else None

def refresh(live, wait=45):
    """Get a new save. The 15-minute watcher holds the login while it runs, so ask it instead of competing."""
    before = live.stat().st_mtime if live.exists() else 0
    if time.time() - before < headless_sync.ASK_GAP:
        return ''
    try:
        headless_sync.sync()
        return ''
    except headless_sync.SyncError as err:
        if 'live planner is open' not in str(err):
            return f'Refresh failed: {err}'
    headless_sync.ASK.write_text('now', encoding='utf-8')
    end = time.time() + wait
    while time.time() < end:
        time.sleep(1)
        if live.exists() and live.stat().st_mtime > before:
            return ''
    headless_sync.ASK.unlink(missing_ok=True)
    return ('Refresh not answered: the background sync is older than this feature, paused, or blocked by an open '
            'Path of Building. Restart Start Headless Sync.cmd. Showing the last save.')

def report(root, saved, log, plan, names, full=False, now=None, checked=None):
    now = now or datetime.now()
    build = root.find('Build')
    stat = {s.get('stat'): float(s.get('value')) for s in build.findall('PlayerStat')
            if re.fullmatch(r'-?[\d.]+', s.get('value', ''))}
    get = lambda key: round(stat.get(key, 0))
    level = max([int(build.get('level'))] + [e[3] for e in log if e[1] == 'level'])
    out = [f"{build.get('className')} / {build.get('ascendClassName')}, level {level}",
           f"Save: {saved:%Y-%m-%d %H:%M} ({round((now - saved).total_seconds() / 60)} min old)"]
    areas = [e for e in log if e[1] == 'area']
    if areas:
        t, _, code, number = areas[-1]
        out.append(f"Last area: {gamelog.location(code)['name']} (level {number}) at {t:%m-%d %H:%M}")
    deaths = [e for e in log if e[1] == 'death']
    if deaths:
        today = [e for e in deaths if e[0].date() == now.date()]
        out.append(f"Deaths today: {len(today)}. Last death: {deaths[-1][0]:%m-%d %H:%M}")
    out.append(gear_check(worn(root), checked, level))
    changes = [e for e in log if e[0] > saved and e[1] in ('passive', 'refund', 'level')]
    out += ['', 'SINCE THE SAVE (from the log)'] if changes else []
    for t, kind, detail, number in changes:
        text = f'reached level {number}' if kind == 'level' else \
            ('took ' if kind == 'passive' else 'refunded ') + detail.partition('|')[2]
        out.append(f'  {t:%H:%M} {text}')

    # The save always carries the endgame -60%, so never quote its numbers as today's.
    elements = ('Fire', 'Cold', 'Lightning')
    at = lambda loss: '  '.join(f"{e.lower()} {min(75, get(e + 'Resist') + 60 + loss)}" for e in elements)
    today = penalty(log)
    out += ['', 'STATS (PoB)',
            f"  Life {get('Life')}  Mana {get('Mana')}  Armour {get('Armour')}  Evasion {get('Evasion')}  ES {get('EnergyShield')}",
            *([f"  Resistances today: {at(today)}  chaos {get('ChaosResist')}"] if today is not None else []),
            f"  Resistances at endgame: {at(MISSED - 60)}  chaos {get('ChaosResist')}",
            f"  Spirit {get('Spirit')}, {get('SpiritUnreserved')} free"]
    needs = [(a, get(a), get('Req' + a)) for a in ('Str', 'Dex', 'Int')]
    out.append('  ' + '  '.join(f"{a} {have} (needs {need}{', SHORT' if have < need else ''})" for a, have, need in needs))

    out += ['', 'SKILLS (bindings are not in the save)']
    for skill, gem, quality, supports in skills(root):
        out.append(f"  {skill} {gem}{f' q{quality}' if quality not in ('0', None) else ''}: {', '.join(supports) or 'no supports'}")

    out += ['', 'GEAR']
    for slot, name, runes, mods in gear(root):
        out.append(f"  {slot}: {name}{f' [{chr(44).join(runes)}]' if runes else ''}")
        out += [f'      {mod}' for mod in mods] if full else []

    taken = passives(root)
    named = lambda nodes: ', '.join(f"{names.get(n, '?')} {n}" for n in nodes) or 'none'
    count = lambda s: sum(v == s for v in taken.values())
    out += ['', 'PASSIVES (global count includes ascendancy nodes)',
            '  ' + '  '.join(f'{SETS[s]} {count(s)}' for s in SETS)]
    planned = {}  # a passive on loan to one set is listed again for its final place
    for p in plan['passives'] + plan.get('ascendancy_nodes', []):
        planned.setdefault(p['node'], set()).add(p.get('set', 0))
    for m in plan['milestones']:
        left = [p for p in plan['passives'] if p.get('milestone') == m['id'] and p['node'] not in taken]
        if left:
            out.append(f"  Next in the plan, {m['id']} ({m['label']}):")
            out += [f'    {SETS[s]}: {named([p["node"] for p in left if p["set"] == s])}'
                    for s in SETS if any(p['set'] == s for p in left)]
            trials = [a['node'] for a in plan.get('ascendancy_nodes', []) if a.get('milestone') and a['node'] not in taken]
            if trials:
                out.append(f'  Ascendancy still to take: {named(trials)}')
            break
    wrong = [n for n, s in taken.items() if n in planned and s not in planned[n]]
    extra = [n for n in taken if n not in planned]
    dropped = [p['node'] for p in plan['passives'] if not p.get('milestone') and p['node'] not in taken]
    for label, nodes in (('Taken but not in the plan', extra), ('In a different set than planned', wrong),
                         ('Marked taken in the plan but missing', dropped)):
        if nodes:
            out.append(f'  {label}: {named(sorted(nodes))}')
    return '\n'.join(out)

def main(args=sys.argv[1:]):
    sys.stdout.reconfigure(encoding='utf-8')
    name = settings.character() or headless_sync.live_planner.chosen()
    live = headless_sync.PLANNER / 'Builds/Live' / f'{name}.xml'
    problem = refresh(live) if '--fresh' in args else ''
    if not live.exists():
        print(problem or f'No save for {name}. Run: python now.py --fresh')
        return 1
    root = ET.parse(live).getroot()
    print(name + (f'\n{problem}' if problem else ''))
    import passive  # it needs this module first
    print('\n'.join(passive.lines(passive.current(name))) + '\n')
    print(report(root, datetime.fromtimestamp(live.stat().st_mtime), events(name),
                 json.loads(PLAN.read_text(encoding='utf-8')), node_names(root.find('Build').get('className')),
                 '--gear' in args, checked=checks(name)))
    return 0

if __name__ == '__main__':
    sys.exit(main())
