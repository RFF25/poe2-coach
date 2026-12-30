"""Find the best connected level 90 tree for each balance of damage and toughness.

  python plan_search/search.py OUT_FOLDER [--tough 0.4,0.8,1.5] [--rounds 3] [--respec]

Each round measures what every passive in reach is worth on top of the current tree, then looks for the best connected
tree inside the point budget. Worth is not additive, so the next round measures
again from the tree just found. Every tree is then scored whole, and the best whole score wins.
"""
import argparse
import collections
import heapq
import json
import math
import os
import random
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

import engine
import graph
import profiles

GLOBAL, SET = 84, 30
WORKERS = int(os.environ.get("SEARCH_WORKERS", 4))  # about 1.3 GB each. The game needs the rest
# Keystones that change how the build plays, and Careful Consideration (17955), which only helps until something hits you.
NEVER = {17955, 25100, 28492, 32349, 9085, 33255, 56605, 14540, 19288, 33369}
NEVER |= set(graph.locks())  # the solver can't promise a locked passive its keys
KEYS = ('boss', 'clear', 'tough1', 'tough2')

_engines = {}

def _engine(profile):
    if profile not in _engines:
        _engines[profile] = engine.Engine(profiles.build(profile)[0])
    return _engines[profile]

def _values(job):
    profile, tree, tries, attrs = job
    # Damage doesn't depend on resistances, so the capped character only needs its toughness measured.
    rows = _engine(profile).values(tree, tries, attrs, tough_only=profile == 'capped')
    return [{k: r.get(k, 1) for k in KEYS} for r in rows]

def _score(job):
    profile, tree, attrs = job
    return _engine(profile).score(tree, attrs)

def measure(pool, tree, reach, attrs):
    """node -> log worth (boss, clear, toughness in set 1, toughness in set 2)."""
    tries = [[n] if n not in tree else [-n] for n in reach]
    worth = {n: np.zeros(4) for n in reach}
    for profile in ('short', 'capped'):
        size = max(20, len(tries) // (WORKERS * 2) + 1)
        parts = [tries[i:i + size] for i in range(0, len(tries), size)]
        rows = [r for part in pool.map(_values, [(profile, tree, [[]] + p, attrs) for p in parts])
                for r in [[math.log(x[k] / part[0][k]) for k in KEYS] for x in part[1:]]]
        for n, r in zip(reach, rows):
            r = np.array(r) * (-1 if n in tree else 1)
            # Toughness is the average of a capped and an uncapped character.
            worth[n] += r * (1, 1, .5, .5)
    return worth

def solve(worth, taken, near, info, weights, limit=60, seed=0, start=None, budget=(GLOBAL, SET, SET)):
    """Best connected tree found in the time allowed: tear out part of the tree, regrow it from the best paths, keep what
    improves. taken nodes are fixed. weights: (boss, clear, toughness). Returns (tree, worth).

    An exact integer program was tried first and still had a 13 to 21% gap after 30 seconds. This beats it in the same time.
    """
    boss, clear, tough = weights
    rng = random.Random(seed)
    base = {**taken, graph.START: 0}
    keep = set(worth) - set(base) - NEVER
    while True:  # a dead end worth nothing can never help
        dead = [n for n in keep if max(worth[n]) < 5e-4 and sum(m in keep or m in base for m in near[n]) < 2]
        if not dead:
            break
        keep.difference_update(dead)
    price = {}
    for n in keep:
        b, c, t1, t2 = worth[n]
        price[n] = (boss * b + clear * c + tough * (t1 + t2) / 2, boss * b + tough * t1 / 2, clear * c + tough * t2 / 2)
    beside = {n: [m for m in near[n] if m in keep] for n in list(keep) + list(base)}
    room = [budget[s] - sum(m == s for m in taken.values()) for s in range(3)]
    unit = [max(max(price[n][s] for n in keep), 1e-9) / 4 for s in range(3)]

    def paths(tree, layer, spare, rate):
        """Cheapest way to every free node, where a node worth `rate` a point or more is nearly free to pass through."""
        dist, back, heap = {}, {}, []
        for n in tree:
            if tree[n] in (0, layer):
                for v in beside.get(n, ()):
                    if v not in tree:
                        c = max(.05, 1 - price[v][layer] / rate)
                        if c < dist.get(v, 1e9):
                            dist[v], back[v] = c, None
                            heapq.heappush(heap, (c, v))
        done = set()
        while heap:
            d, u = heapq.heappop(heap)
            if u in done:
                continue
            done.add(u)
            for v in beside[u]:
                if v not in tree and v not in done:
                    c = d + max(.05, 1 - price[v][layer] / rate)
                    if c < dist.get(v, 1e9):
                        dist[v], back[v] = c, u
                        heapq.heappush(heap, (c, v))
        best = None
        gain, cost = {}, {}
        for v in sorted(done, key=dist.get):
            u = back[v]
            gain[v] = price[v][layer] + (gain[u] if u else 0)
            cost[v] = 1 + (cost[u] if u else 0)
            if cost[v] <= spare and gain[v] > 0:
                score = gain[v] / cost[v] * rng.uniform(.85, 1)
                if best is None or score > best[0]:
                    best = (score, v)
        if best is None:
            return []
        out, v = [], best[1]
        while v:
            out.append(v)
            v = back[v]
        return out

    def grow(tree):
        spare = [room[s] - sum(tree[n] == s for n in tree if n not in base) for s in range(3)]
        layers = [s for s in range(3) if spare[s]]
        while layers:
            # Mostly global first, because the sets can lean on it.
            s = layers[0] if rng.random() < .7 else rng.choice(layers)
            path = paths(tree, s, spare[s], unit[s] * rng.uniform(.3, 2))
            for n in path:
                tree[n] = s
            spare[s] -= len(path)
            if not path or not spare[s]:
                layers.remove(s)
        return tree

    def tear(tree):
        mine = [n for n in tree if n not in base]
        middle = rng.choice(mine)
        size = rng.choice((3, 6, 10, 16, 25))
        # Around one node, or scattered.
        seen, queue = {middle}, collections.deque([middle])
        while queue and len(seen) < size * 4:
            for v in near[queue.popleft()]:
                if v not in seen:
                    seen.add(v)
                    queue.append(v)
        near_by = [n for n in seen if n in tree and n not in base][:size]
        gone = set(near_by) if rng.random() < .6 else set(rng.sample(mine, min(size, len(mine))))
        tree = {n: m for n, m in tree.items() if n not in gone}
        for n in graph.loose(tree, near):
            tree.pop(n, None)
        # Something may have only looked useful as a path.
        while True:
            ends = [n for n in tree if n not in base and price[n][tree[n]] < 5e-4
                    and sum(m in tree and (tree[m] == tree[n] or 0 in (tree[m], tree[n])) for m in near[n]) < 2]
            if not ends:
                return tree
            for n in ends:
                del tree[n]

    value = lambda t: sum(price[n][m] for n, m in t.items() if n not in base)
    now_ = grow(dict(base) | {n: m for n, m in (start or {}).items() if n in keep})
    top, score, high = now_, value(now_), value(now_)
    begin = time.time()
    while time.time() - begin < limit:
        heat = .02 * high * (1 - (time.time() - begin) / limit)
        other = grow(tear(now_))
        v = value(other)
        if v > score or rng.random() < math.exp((v - score) / max(heat, 1e-9)):
            now_, score = other, v
            if v > high:
                top, high = other, v
    top = {n: m for n, m in top.items() if n != graph.START}
    return top, high

def total(scores, base, weights):
    """Whole-tree score against the character today, in the same log units the solver uses."""
    boss, clear, tough = weights
    s = scores['short'], base['short']
    lt = lambda p, key: math.log(scores[p][key] / base[p][key])
    t = sum(lt(p, key) for p in ('short', 'capped') for key in ('tough1', 'tough2')) / 4
    return boss * math.log(s[0]['boss'] / s[1]['boss']) + clear * math.log(s[0]['clear'] / s[1]['clear']) + tough * t, t

def _solve(job):
    return solve(*job)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('out', help='folder for one JSON per balance')
    ap.add_argument('--tough', default='0.4,0.8,1.5', help='what 1 percent of toughness is worth in percent of damage')
    ap.add_argument('--boss', type=float, default=.55)
    ap.add_argument('--clear', type=float, default=.45)
    ap.add_argument('--rounds', type=int, default=3)
    ap.add_argument('--reach', type=int, default=9)
    ap.add_argument('--limit', type=int, default=25, help='seconds for each solve')
    ap.add_argument('--respec', action='store_true', help='let the search refund what is taken, to see what that would buy')
    a = ap.parse_args()
    out = Path(a.out).resolve()
    out.mkdir(exist_ok=True)
    near, info = graph.load()
    taken = profiles.build('short')[1]
    asc = {n: m for n, m in taken.items() if n not in near}
    fixed = {n: m for n, m in taken.items() if n in near and m != 3 and n != graph.START}
    third = {n: m for n, m in taken.items() if m == 3}
    reach = [n for n in graph.distance(fixed, near, info, a.reach) if n != graph.START and n not in third]
    every = list(reach)
    plans = {w: dict(weights=(a.boss, a.clear, float(w)), tree=dict(fixed), best=None) for w in a.tough.split(',')}
    fixed_now = {} if a.respec else fixed
    full = lambda t: {**asc, graph.START: 0, **t, **third}
    with Pool(WORKERS, engine.polite) as pool:
        def whole(trees):
            got = pool.map(_score, [(p, full(t), {}) for t in trees for p in ('short', 'capped')])
            return [dict(short=got[i], capped=got[i + 1]) for i in range(0, len(got), 2)]
        base = whole([fixed])[0]
        for step in range(a.rounds):
            different = {}
            for w, plan in plans.items():
                different.setdefault(frozenset(plan['tree'].items()), []).append(w)
            for same in different.values():
                tree = plans[same[0]]['tree']
                worth = measure(pool, full(tree), reach, {})
                for w in same:
                    plans[w]['worth'] = {n: worth.get(n, np.zeros(4)) for n in every}
            if not step:  # what was worth nothing at first almost never changes, so later rounds skip it
                reach = [n for n in reach if max(abs(worth[n])) > 1e-5]
            # Two different random starts for each balance: if they disagree much, the search needs longer.
            jobs = [(p['worth'], fixed_now, near, info, p['weights'], a.limit, seed, p['tree']) for p in plans.values() for seed in (1, 2)]
            both = pool.map(_solve, jobs, 1)
            found = [max(both[i:i + 2], key=lambda f: f[1]) for i in range(0, len(both), 2)]
            for (w, plan), (pick, high), s, twin in zip(plans.items(), found, whole([f[0] for f in found]), range(0, len(both), 2)):
                gap = abs(both[twin][1] - both[twin + 1][1]) / high
                value, tough = total(s, base, plan['weights'])
                gains = {k: round(100 * (s['short'][k] / base['short'][k] - 1), 1) for k in ('boss', 'burst', 'clear')}
                gains['tough'] = round(100 * (math.exp(tough) - 1), 1)
                print(f'tough {w} round {step + 1}: value {value:.4f} runs differ {gap:.1%}', gains, [sum(m == i for m in pick.values()) for i in range(3)],
                      'LOOSE' if graph.loose(pick, near) else '', flush=True)
                print('  ', ', '.join(f"{info[n]['name']}[{pick[n]}]" for n in pick if n not in fixed and info[n]['kind'] in 'NKJ'), flush=True)
                if plan['best'] is None or value > plan['best']['value']:
                    plan['best'] = dict(value=value, gains=gains, tree=pick | third, weights=plan['weights'], worth={n: list(x) for n, x in plan['worth'].items()})
                    (out / f'tough-{w}.json').write_text(json.dumps(plan['best']))
                plan['tree'] = pick

if __name__ == '__main__':
    main()
