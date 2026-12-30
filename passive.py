"""The next passive point, read straight from coach/endgame-plan.json. Never a suggestion of its own.

The save says what is taken. The game log adds what was taken or refunded since, so the answer moves on as soon as RF
spends a point. now.py prints it and the app's Build tab shows it.
"""
from datetime import datetime, timedelta
from functools import lru_cache
import json
from pathlib import Path
import re
import sys
from xml.etree import ElementTree as ET
import headless_sync
import now
import settings

sys.path.append(str(Path(__file__).resolve().parent / 'plan_search'))
import graph

THEN = 4  # points to show after the next one
LAG = timedelta(hours=3)  # GGG's copy can be older than the moment it was downloaded (seen 2026-12-21), so replay the log from before it

@lru_cache(maxsize=1)
def tree():
    """(neighbours, info, log id -> node). The log uses ids such as armour_and_evasion30_."""
    near, info = graph.load()
    text = now.TREE.read_text(encoding='utf-8').replace('\r\n', '\n')
    known = {}
    for nid, body in re.findall(r'\n\t\t\[(\d+)\]=\{\n(.*?)\n\t\t\}', text, re.S):
        own = re.search(r'(?:^|\n)\t\t\tstringId="([^"]+)"', body)
        if own:
            known[own[1]] = int(nid)
    return near, info, known

def caught_up(taken, log, saved, planned, known):
    """The save's passives plus the log's recent changes, where the log wins. The log doesn't name the weapon set, so assume the planned one."""
    taken = dict(taken)
    for when, kind, detail, _ in log:
        node = known.get(detail.partition('|')[0]) if when > saved - LAG and kind in ('passive', 'refund') else None
        if node and kind == 'passive':
            taken.setdefault(node, planned.get(node, 0))
        elif node:
            taken.pop(node, None)
    return taken

def waiting(log, extra=()):
    """Levels gained since the last point was spent. Log ids in extra are set 3 passives, which don't use up a level."""
    count = 0
    for _, kind, detail, _ in log:
        if kind == 'passive' and detail.partition('|')[0] in extra:
            continue
        count = 0 if kind == 'passive' else count + (kind == 'level')
    return count

@lru_cache(maxsize=1)
def locks():
    """node -> the passives the game wants first, wherever they sit. Master of the Arena needs both Champions."""
    text = now.TREE.read_text(encoding='utf-8').replace('\r\n', '\n')
    out = {}
    for nid, body in re.findall(r'\n\t\t\[(\d+)\]=\{\n(.*?)\n\t\t\}', text, re.S):
        lock = re.search(r'unlockConstraint=\{.*?nodes=\{(.*?)\}', body, re.S)
        if lock:
            out[int(nid)] = set(map(int, re.findall(r'\]=(\d+)', lock[1])))
    return out

def reachable(p, taken, near):
    """A set's passive may lean on global ones and its own set, never on another set. A locked one also waits for its keys."""
    return locks().get(p['node'], set()) <= set(taken) and bool(near[p['node']] & ({n for n, s in taken.items() if s in (0, p['set'])} | {graph.START}))

def open_now(plan, taken):
    """The planned passives still to take. One marked "until" a stage is only on loan, so it drops out when that stage begins."""
    stages = [m['id'] for m in plan['milestones']]
    # Without a milestone it was already taken when the plan was written. Refunding one was RF's choice, so don't ask for it back.
    left = [p for p in plan['passives'] if p['milestone'] and p['node'] not in taken]
    begun = min((stages.index(p['milestone']) for p in left if not p.get('until')), default=len(stages))
    return [p for p in left if not p.get('until') or begun < stages.index(p['until'])]

def goal(p, info, left, near):
    """The next notable, keystone or jewel socket this passive leads to, following only planned nodes in the same set and milestone."""
    path = [q['node'] for q in left[left.index(p):] if (q['set'], q['milestone']) == (p['set'], p['milestone'])]
    reached = {path[0]}
    for n in path[1:]:
        if near[n] & reached:
            reached.add(n)
            if info[n]['kind'] in 'NKJ':
                return info[n]['name']
    return ''

def about(p, info, left, near):
    node = info[p['node']]
    note = p.get('note', '').removeprefix(node['name']).lstrip('.: ')
    return dict(node=p['node'], name=node['name'], set=now.SETS[p['set']], note=note,
                toward='' if node['kind'] in 'NKJ' else goal(p, info, left, near))

def answer(plan, taken, near, info, spare=0):
    left = open_now(plan, taken)
    ready = [p for p in left if reachable(p, taken, near)]
    # A weapon set point buys one passive in every set, so set 3 can catch up with the bigger sword set for free.
    used = {s: sum(v == s for n, v in taken.items() if n in near) for s in (1, 2, 3)}
    room = max(0, max(used[1], used[2]) - used[3])
    third = [p for p in left if p['set'] == 3]
    free, own = [], dict(taken)
    for p in third[:room]:
        if reachable(p, own, near):
            own[p['node']] = 3
            free.append(about(p, info, left, near))
    planned = {p['node'] for p in plan['passives']}
    old = [info[n]['name'] for n, s in sorted(taken.items()) if s == 3 and n in near and n not in planned] if third else []
    if not ready:
        return dict(next=None, then=[], sets=[], free=free, old=old, left=len(left), spare=spare, stage='', before='')
    first = ready[0]
    stage = next(m for m in plan['milestones'] if m['id'] == first['milestone'])
    after = [about(p, info, left, near) for p in left if p is not first][:THEN]  # writeplan.py checked that each connects in its turn
    here = [p for p in ready if p['milestone'] == stage['id'] and p['set']]
    sets = [about(next(p for p in here if p['set'] == s), info, left, near) for s in (1, 2, 3) if any(p['set'] == s for p in here) and not (s == 3 and room)]
    return dict(next=about(first, info, left, near), then=after, sets=sets, free=free, old=old, left=len(left), spare=spare,
                stage=f"{stage['id']}, {stage['label']}", before=stage.get('before', ''))

def current(name=None):
    """The answer for the live character, or None without a save."""
    name = name or settings.character() or headless_sync.live_planner.chosen()
    live = headless_sync.PLANNER / 'Builds/Live' / f'{name}.xml'
    if not live.exists():
        return None
    plan = json.loads(now.PLAN.read_text(encoding='utf-8'))
    near, info, known = tree()
    log, saved = now.events(name), datetime.fromtimestamp(live.stat().st_mtime)
    planned = {p['node']: p['set'] for p in reversed(plan['passives'])}  # one on loan is listed twice; its loan comes first
    taken = caught_up(now.passives(ET.parse(live).getroot()), log, saved, planned, known)
    return answer(plan, taken, near, info, waiting(log, {k for k, n in known.items() if planned.get(n) == 3}))

def lines(a):
    say = lambda p: f"{p['set']}: {p['name']} {p['node']}" + (f" (toward {p['toward']})" if p['toward'] else '')
    if not a['next']:
        return ['NEXT POINT', '  The plan is complete.' if not a['left'] else '  Nothing left in the plan connects. A planned passive was refunded.']
    out = ['NEXT POINT' + (f" ({a['spare']} levels gained since the last one was spent)" if a['spare'] else ''), '  ' + say(a['next'])]
    if a['before']:
        out.append('  First: ' + a['before'])
    if a['free']:
        out.append(f"  FREE NOW, {len(a['free'])} for SET 3: " + '; '.join(map(say, a['free'])))
    if a['old']:
        out.append(f"  To take more in SET 3, refund the {len(a['old'])} old passives there: " + ', '.join(sorted(set(a['old']))))
    if a['sets'] and a['next']['set'] == 'GLOBAL':
        out.append('  With a weapon set point: ' + '; '.join(map(say, a['sets'])))
    return out + ['  Then: ' + '; '.join(map(say, a['then']))]

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    found = current()
    print('\n'.join(lines(found)) if found else 'No save. Run: python now.py --fresh')
