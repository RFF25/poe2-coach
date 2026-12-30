"""The Duelist passive tree as a graph, read from PoB's tree.lua."""
import collections
import re

import engine

START = 50986  # the Duelist start

def load():
    """(neighbours, info). info: node -> name, stats, kind ('N' notable, 'K' keystone, 'J' jewel, 'A' attribute, 's' small)."""
    text = (engine.POB / 'src/TreeData/1_0/tree.lua').read_text(encoding='utf-8').replace('\r\n', '\n')
    info, links = {}, {}
    for nid, body in re.findall(r'\n\t\t\[(\d+)\]=\{\n(.*?)\n\t\t\}', text, re.S):
        body = '\n' + body
        own = lambda key: re.search(r'\n\t\t\t' + key, body)
        if own('ascendancyName') or own('isOnlyImage'):
            continue
        # A switchable node carries another name and text for each class. Prefer the Duelist's.
        source, depth = body, r'\n\t\t\t'
        mine = re.search(r'\n\t\t\t\t(?:\[")?Duelist(?:"\])?=\{(.*?)\n\t\t\t\t\}', body, re.S)
        if mine:
            source, depth = '\n' + mine[1], r'\n\t\t\t\t\t'
        name = re.search(depth + r'name="([^"]*)"', source) or re.search(r'\bname="([^"]*)"', body)
        stats = re.search(depth + r'stats=\{(.*?)\n\t+\}', source, re.S)
        kind = ('J' if own('isJewelSocket=true') else 'K' if own('isKeystone=true') else 'N' if own('isNotable=true')
                else 'A' if own('isAttribute=true') else 's')
        joined = re.search(r'\n\t\t\tconnections=\{(.*?)\n\t\t\t\}', body, re.S)
        info[int(nid)] = dict(name=name[1] if name else '?', kind=kind, start=bool(own('classesStart')),
                              stats=re.findall(r'"((?:[^"\\]|\\.)*)"', stats[1]) if stats else [])
        links[int(nid)] = [int(x) for x in re.findall(r'\bid=(\d+)', joined[1])] if joined else []
    near = collections.defaultdict(set)
    for a, others in links.items():
        for b in others:
            if b in info:
                near[a].add(b)
                near[b].add(a)
    return near, info

def locks():
    """node -> the passives the game wants first, wherever they sit. Master of the Arena needs both Champions, and stays hidden until then."""
    text = (engine.POB / 'src/TreeData/1_0/tree.lua').read_text(encoding='utf-8').replace('\r\n', '\n')
    out = {}
    for nid, body in re.findall(r'\n\t\t\[(\d+)\]=\{\n(.*?)\n\t\t\}', text, re.S):
        lock = re.search(r'unlockConstraint=\{.*?nodes=\{(.*?)\}', body, re.S)
        if lock:
            out[int(nid)] = set(map(int, re.findall(r'\]=(\d+)', lock[1])))
    return out

def loose(tree, near):
    """Nodes that don't connect to the start: a set's node may lean on global nodes and its own set, never another set."""
    bad = []
    for mode in (0, 1, 2, 3):
        usable = {n for n, m in tree.items() if m in (0, mode)} | {START}
        seen, queue = {START}, [START]
        while queue:
            for v in near[queue.pop()]:
                if v in usable and v not in seen:
                    seen.add(v)
                    queue.append(v)
        bad += [n for n, m in tree.items() if m == mode and n in near and n not in seen]
    return bad

def distance(tree, near, info, limit):
    dist = {n: 0 for n in tree if n in near} | {START: 0}
    queue = collections.deque(dist)
    while queue:
        u = queue.popleft()
        if dist[u] < limit:
            for v in near[u]:
                if v not in dist and not info[v]['start']:
                    dist[v] = dist[u] + 1
                    queue.append(v)
    return dist
