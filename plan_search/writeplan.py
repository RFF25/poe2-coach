"""Put an ordered tree into coach/endgame-plan.json. Ascendancy, skills and the Path of Building notes stay as they are there.

  python plan_search/writeplan.py ORDERED.json [--third M2:354,21077]

ORDERED.json comes from assemble.py. --third adds set 3 passives, which the search doesn't choose: they only help the totem.
Every passive gets its game text as its note, plus the reason for the ones in WHY. Stops if anything doesn't connect.
"""
import json
import sys
from pathlib import Path

import assemble
import engine
import graph
import profiles

PLAN = engine.REPO / 'coach/endgame-plan.json'
POINTS = {'M1': 13, 'M2': 29, 'M3': 39, 'M4': 55}
BUDGET = {0: 84, 1: 30, 2: 30, 3: 30}
TEST = 'On bosses this needs Blood Stance to count as Ready Stance, which nobody has checked in game (test 13). Check before taking it.'
BEFORE = {'M2': "Check in game whether Blood Stance counts as Ready Stance (test 13). About half this plan's boss gain rests on it, so ask the coach before spending here."}  # shown when a milestone's first point comes up
WHY = {
    35743: 'Taken early because defence is the weak side.',
    62237: 'Taken early because defence is the weak side.',
    49618: 'Boss and pack damage. ' + TEST,
    23227: 'Boss and pack damage, and a wider Charged Slash. ' + TEST,
    33216: 'The bleed Sword Slash leaves on bosses. ' + TEST,
    4661: 'Works while War Banner stands. The biggest toughness gain in the plan until gear caps your resistances.',
    55483: 'Only the way to the jewel socket. It does nothing without Sand Stance, which this build never enters.',
    43370: 'Only a way through. It does nothing without Sand Stance.',
    20785: 'Ruby: critical damage, bleeding magnitude, sword or attack damage.',
    56978: 'Set 2 connects through this one. Pick the attribute your gems are short of.',
    54148: 'The longer bleed is what counts here.',
    17026: 'Totem only. Stop here: Utility Ordnance (17303) next to it takes 80% off grenade damage.',
}

def main():
    near, info = graph.load()
    taken = profiles.build('now')[1]
    ordered = json.loads(Path(sys.argv[1]).read_text())
    steps = [(m, n, s) for m, n, s in ordered['steps']]
    for a in sys.argv[3:]:
        m, _, nodes = a.partition(':')
        steps += [(m, int(n), 3) for n in nodes.split(',')]
    names = [s[0] for s in assemble.STAGES]
    steps.sort(key=lambda s: names.index(s[0]))
    again = [n for _, n, _ in steps if n in taken]
    if again or len({n for _, n, _ in steps}) != len(steps):
        raise SystemExit(f'Planned twice, or already taken: {again}')

    cur = {n: s for n, s in taken.items() if n in near and n != graph.START}
    for name in names:
        # One at a time, so the order in the file is an order RF can click.
        for m, n, s in steps:
            if m == name:
                cur[n] = s
                if graph.loose(cur | {graph.START: 0}, near):
                    raise SystemExit(f'{name}: {n} does not connect when its turn comes')
        used = {s: sum(v == s for v in cur.values()) for s in BUDGET}
        spent = used[0] + max(used[1], used[2]) - len([1 for n, s in taken.items() if n in near and n != graph.START and s in (0, 1)])
        if any(used[s] > BUDGET[s] for s in BUDGET) or used[3] > max(used[1], used[2]) or spent != POINTS[name]:
            raise SystemExit(f'{name}: over budget {used}, {spent} points')
        print(name, 'connected.', 'GLOBAL {0}, SET 1 {1}, SET 2 {2}, SET 3 {3}.'.format(*used.values()), f'{spent} points from now')

    def note(n):
        text = '; '.join(x.replace('\\n', ' ') for x in info[n]['stats'])
        if info[n]['kind'] == 'A' and n not in WHY:
            text += '. Pick what your gems are short of'
        return f"{info[n]['name']}{': ' + text if text else ''}{'. ' + WHY[n] if n in WHY else '.'}"
    plan = json.loads(PLAN.read_text(encoding='utf-8'))
    plan['milestones'] = [dict(id=m, points=POINTS[m], label=label, **({'before': BEFORE[m]} if m in BEFORE else {})) for m, label, _ in assemble.STAGES]
    plan['passives'] = ([dict(node=n, set=s, milestone=None, note='Taken.') for n, s in sorted(taken.items()) if n in near]
                        + [dict(node=n, set=s, milestone=m, note=note(n)) for m, n, s in steps])
    PLAN.write_text(json.dumps(plan, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')

if __name__ == '__main__':
    main()
