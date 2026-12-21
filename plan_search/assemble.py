"""Order one found tree into milestones, best value first, with every node connected at every milestone.

  python plan_search/assemble.py FOUND.json OUT.json [--first M1:35743,62237 ...]

Value is measured on the character as it is about now (the "now" profile), because that is who takes the first points.
--first takes the listed passives, and the way to them, at the start of that milestone. Best value first puts nearly all
the toughness last, because damage pays more per point on a weak character.
Global points come from levels and set points from quests, so each milestone has room for so many of each.
"""
import json
import sys
from multiprocessing import Pool
from pathlib import Path

import engine
import graph
import profiles
import search

# id, label, total points spent from here, how many of those are global by then
STAGES = [('M1', 'next 13 points, about level 55', 9), ('M2', 'about level 65', 18), ('M3', 'about level 75', 28), ('M4', 'about level 90', 99)]
SET_ROOM = (4, 11, 11, 99)

def order(tree, taken, worth, near, weights, first=None):
    """[(milestone, node, set)] for sets 0, 1 and 2."""
    boss, clear, tough = weights
    def value(n, s):
        b, c, t1, t2 = worth[n]
        return ((boss * b + clear * c + tough * (t1 + t2) / 2), boss * b + tough * t1 / 2, clear * c + tough * t2 / 2)[s]
    have = {n: m for n, m in taken.items()} | {graph.START: 0}
    left = {n: m for n, m in tree.items() if n not in have}
    count, out = {0: 0, 1: 0, 2: 0}, []
    for (name, _, wide), narrow in zip(STAGES, SET_ROOM):
        room = {0: wide, 1: narrow, 2: narrow}
        wanted = list((first or {}).get(name, ()))
        while True:
            wanted = [n for n in wanted if n in left]
            best = None
            for s in (0, 1, 2):
                spare = room[s] - count[s]
                # Paths inside the target tree, from what is allocated to every node still missing in this set.
                back, queue = {}, [n for n in have if have[n] in (0, s) and n in near]
                depth = dict.fromkeys(queue, 0)
                while queue:
                    u = queue.pop(0)
                    for v in near[u]:
                        if v in left and left[v] == s and v not in depth:
                            depth[v], back[v] = depth[u] + 1, u
                            queue.append(v)
                for v in depth:
                    if 0 < depth[v] <= spare:
                        path, n = [], v
                        while n in left:
                            path.append(n)
                            n = back[n]
                        rate = sum(value(n, s) for n in path) / len(path)
                        if wanted:
                            if path[0] != wanted[0]:
                                continue
                            rate -= 1e3 * len(path)  # the shortest way
                        if best is None or rate > best[0]:
                            best = (rate, s, path[::-1])
            if best is None:
                if wanted:
                    raise SystemExit(f'{wanted[0]} does not fit in {name}')
                break
            _, s, path = best
            for n in path:
                have[n] = s
                del left[n]
                out.append((name, n, s))
            count[s] += len(path)
    if left:
        raise SystemExit(f'Never connected: {left}')
    return out

def main():
    found = json.loads(Path(sys.argv[1]).read_text())
    out = Path(sys.argv[2]).resolve()
    first = {m: [int(n) for n in nodes.split(',')] for m, nodes in (a.split(':') for a in sys.argv[4:])}
    near, info = graph.load()
    taken = profiles.build('now')[1]
    tree = {int(n): m for n, m in found['tree'].items()}
    fresh = [n for n in tree if n not in taken]
    tries = [fresh[i::search.WORKERS] for i in range(search.WORKERS)]
    with Pool(search.WORKERS, engine.polite) as pool:
        import math
        got = pool.map(search._values, [('now', taken, [[]] + [[n] for n in part], {}) for part in tries])
    worth = {n: [math.log(r[k] / rows[0][k]) for k in search.KEYS] for part, rows in zip(tries, got) for n, r in zip(part, rows[1:])}
    steps = order({n: m for n, m in tree.items() if m != 3}, taken, worth, near, found['weights'], first)
    out.write_text(json.dumps(dict(steps=steps, taken=taken, weights=found['weights'])))
    for name, *_ in STAGES:
        print(name, *(f"\n  SET {s}: " + ', '.join(f"{info[n]['name']} {n}" for m, n, x in steps if m == name and x == s) for s in (0, 1, 2)))

if __name__ == '__main__':
    main()
