"""Put trees side by side: today, the plan in coach/endgame-plan.json, and any found or assembled trees.

  python plan_search/compare.py [NAME=FOUND.json ...] [--stages ASSEMBLED.json]

Gains are against the character with today's passives and the same level 90 gear, so they show what the tree does.
"""
import json
import math
import sys
from multiprocessing import Pool
from pathlib import Path

import engine
import graph
import profiles
import search

def main():
    near, info = graph.load()
    taken = profiles.build('short')[1]
    plan = json.loads((engine.REPO / 'coach/endgame-plan.json').read_text(encoding='utf-8'))
    rows = {'today': taken, 'plan file': taken | {p['node']: p['set'] for p in plan['passives'] if not p.get('until')}}
    args = sys.argv[1:]
    if '--stages' in args:
        i = args.index('--stages')
        cur = dict(taken)
        for name in ('M1', 'M2', 'M3', 'M4'):
            cur = cur | {n: s for m, n, s in json.loads(Path(args[i + 1]).read_text())['steps'] if m == name}
            rows[name] = cur
        args = args[:i]
    for a in args:
        name, _, file = a.partition('=')
        found = json.loads(Path(file).read_text())
        rows[name] = taken | {int(n): m for n, m in found['tree'].items()}
    rows = {k: {n: m for n, m in t.items()} | {graph.START: 0} for k, t in rows.items()}
    kinds = ('short', 'capped', 'now')
    with Pool(search.WORKERS, engine.polite) as pool:
        got = pool.starmap(_all, [(t, k) for k in kinds for t in rows.values()], 3)
    table = {k: dict(zip(rows, got[i * len(rows):])) for i, k in enumerate(kinds)}
    for name, tree in rows.items():
        s, c, n = (table[k][name] for k in kinds)
        s0, c0, n0 = (table[k]['today'] for k in kinds)
        up = lambda a, b, key: f'{100 * (a[key] / b[key] - 1):+.0f}%'
        t = lambda a, b: f"{100 * (math.sqrt(a['tough1'] * a['tough2'] / b['tough1'] / b['tough2']) - 1):+.0f}%"
        print(f"{name:10} boss {up(s, s0, 'boss')} burst {up(s, s0, 'burst')} clear {up(s, s0, 'clear')} tough {t(s, s0)} short {t(c, c0)} capped"
              f" | on today's gear: boss {up(n, n0, 'boss')} clear {up(n, n0, 'clear')} tough {t(n, n0)}")
        for part in ('set1', 'set2'):
            x = s[part]
            print(f"{'':10} {part}: life {x['Life']:.0f} armour {x['Armour']:.0f} evasion {x['Evasion']:.0f} hit pool {x['TotalEHP']:.0f}",
                  ' '.join(f"{k} {x[k + 'MaximumHitTaken']:.0f}" for k in ('Physical', 'Fire', 'Lightning')), ' '.join(f"{a.lower()} {x[a]:.0f} of {x['Req' + a]:.0f} needed" for a in ('Str', 'Dex', 'Int')))
        loose = graph.loose(tree, near)
        print(f"{'':10} points {[sum(m == i for n, m in tree.items() if n in near and n != graph.START) for i in range(4)]}", f'NOT CONNECTED {loose}' if loose else 'all connected',
              f"bloodied blade costs {s['manaCost']:.0f} mana of {s['set1']['ManaUnreserved']:.0f}")

def _all(tree, kind):
    return search._engine(kind).score(tree)

if __name__ == '__main__':
    main()
