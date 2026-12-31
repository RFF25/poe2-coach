"""Write RF's in-game build file (.build) and a PoB plan from a plan JSON.

Usage:
  python build_file.py coach/endgame-plan.json OUT.build [--pob SAVE.xml OUT.xml] [--tree tree.lua]

The plan JSON (see coach/endgame-plan.json) holds:
  name, author, ascendancy (e.g. "Duelist1")
  milestones: [{id, label, points}]           in order
  passives:   [{node, set, milestone, note, until?}]  set 0 = global, 1/2/3 = weapon sets
              until: a milestone. The passive is on loan and is refunded when that one starts; it may be listed again after that.
  ascendancy_nodes: [{node, note, set?, milestone?}]
  skills:     [{id, supports: [gem ids], note}]   gem ids are the game's metadata paths
  atlas:      [{id, name, note}]          in order. id is the game's own passive id, as Client.txt logs it.
              They go in the same passives list. GGG's format doesn't mention the atlas, so this is a test (open-tests.md, 33).

In the .build file every passive note starts with GLOBAL or SET 1/2/3, then the milestone.
The game's weapon_set index is 0 for set III, 1 for set I and 2 for set II (RF's test, 2026-12-21).
The PoB plan gets one tree per milestone (cumulative) after the save's own tree.
"""
import json, re, sys, copy, argparse
import xml.etree.ElementTree as ET

GAME_SET = {1: 1, 2: 2, 3: 0}
LABEL = {0: 'GLOBAL', 1: 'SET 1', 2: 'SET 2', 3: 'SET 3'}
DEFAULT_TREE = '.advisor/pob/src/TreeData/1_0/tree.lua'


def read_tree(path):
    """node id -> (stringId, name) from PoB's tree.lua. Switchable nodes keep their base stringId."""
    text = open(path, encoding='utf-8').read().replace('\r\n', '\n')
    out = {}
    for m in re.finditer(r'\n\t\t\[\d+\]=\{\n((?:(?!\n\t\t\},).)*?\n\t\t\tskill=(\d+),(?:(?!\n\t\t\},).)*)', text, re.S):
        block, nid = m.group(1), int(m.group(2))
        head = block.split('options=')[0]
        sid = re.search(r'\bstringId="([^"]*)"', block)
        name = re.search(r'\bname="([^"]*)"', head) or re.search(r'\bname="([^"]*)"', block)
        out[nid] = (sid.group(1) if sid else None, name.group(1) if name else '?')
    return out


def note_text(label, milestone, note, ms_label):
    parts = [label + '.']
    if milestone:
        parts.append(f'{milestone} ({ms_label[milestone]}).')
    if note:
        parts.append(note)
    return ' '.join(parts)


def write_build(plan, tree, out):
    ms_label = {m['id']: m['label'] for m in plan['milestones']}
    passives = []
    for a in plan.get('ascendancy_nodes', []):
        entry = {'id': tree[a['node']][0]}
        s = a.get('set', 0)
        if s:
            entry['weapon_set'] = GAME_SET[s]
        entry['additional_text'] = note_text(LABEL[s] if s else 'ASCENDANCY', a.get('milestone'), a.get('note', ''), ms_label)
        passives.append(entry)
    listed = set()
    for p in plan['passives']:
        if p['node'] in listed:
            continue  # the game gets one entry per passive: the loan, whose note says what comes after
        listed.add(p['node'])
        sid = tree[p['node']][0]
        if not sid:
            raise SystemExit(f"node {p['node']} has no stringId")
        entry = {'id': sid}
        if p['set']:
            entry['weapon_set'] = GAME_SET[p['set']]
        entry['additional_text'] = note_text(LABEL[p['set']], p.get('milestone'), p.get('note', ''), ms_label)
        passives.append(entry)
    for i, p in enumerate(plan.get('atlas', []), 1):
        passives.append({'id': p['id'], 'additional_text': f"ATLAS {i}. {p['name']}. {p['note']}"})
    skills = []
    for s in plan['skills']:
        e = {'id': s['id']}
        if s.get('note'):
            e['additional_text'] = s['note']
        if s.get('supports'):
            e['support_skills'] = [{'id': x} for x in s['supports']]
        skills.append(e)
    doc = {'name': plan['name'], 'author': plan.get('author', ''), 'ascendancy': plan['ascendancy'],
           'passives': passives, 'skills': skills}
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(doc, f, indent=2, ensure_ascii=False)
    return doc


def write_pob(plan, save, out):
    """Copy the save and add one cumulative tree per milestone. Notes go on the planned notables."""
    root = ET.parse(save).getroot()
    tree_el = root.find('Tree')
    base = tree_el.find('Spec')
    ids = lambda s: [int(x) for x in (s or '').split(',') if x]
    mode = {n: 0 for n in ids(base.get('nodes'))}
    for k in (1, 2, 3):
        e = base.find(f'WeaponSet{k}')
        if e is not None:
            for n in ids(e.get('nodes')):
                mode[n] = k
    for a in plan.get('ascendancy_nodes', []):
        pass  # ascendancy choices are listed in the Notes tab; PoB needs the variant picked by hand
    level = root.find('Build').get('level')
    specs = []
    planned = {p['node'] for p in plan['passives']}
    cur = {n: s for n, s in mode.items() if s != 3 or n in planned}  # set 3 passives the plan has dropped
    notes = {}
    for m in plan['milestones']:
        for p in plan['passives']:
            if p.get('until') == m['id']:
                cur.pop(p['node'], None)
        for p in plan['passives']:
            if p.get('milestone') == m['id']:
                cur[p['node']] = p['set']
                if p.get('note'):
                    notes[p['node']] = f"{LABEL[p['set']]}. {m['id']}. {p['note']}"
        specs.append((f"{m['id']}: {m['label']}", dict(cur)))
    for s in list(tree_el.findall('Spec'))[1:]:
        tree_el.remove(s)
    base.set('title', f'Now (level {level})')
    for title, m in specs:
        s = copy.deepcopy(base)
        s.set('title', title)
        for c in list(s):
            if c.tag.startswith('WeaponSet') or c.tag == 'Notes':
                s.remove(c)
        s.set('nodes', ','.join(str(n) for n in sorted(m)))
        for k in (1, 2, 3):
            e = ET.SubElement(s, f'WeaponSet{k}')
            e.set('nodes', ','.join(str(n) for n, v in sorted(m.items()) if v == k))
        ne = ET.SubElement(s, 'Notes')
        for n, t in sorted(notes.items()):
            if n in m:
                x = ET.SubElement(ne, 'Note')
                x.set('nodeId', str(n))
                x.text = t
        tree_el.append(s)
    tree_el.set('activeSpec', str(len(specs) + 1))
    nt = root.find('Notes')
    if nt is None:
        nt = ET.SubElement(root, 'Notes')
    nt.text = plan.get('pob_notes', '')
    ET.ElementTree(root).write(out, encoding='utf-8', xml_declaration=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('plan')
    ap.add_argument('out')
    ap.add_argument('--pob', nargs=2, metavar=('SAVE', 'OUT'))
    ap.add_argument('--tree', default=DEFAULT_TREE)
    a = ap.parse_args()
    plan = json.load(open(a.plan, encoding='utf-8'))
    tree = read_tree(a.tree)
    doc = write_build(plan, tree, a.out)
    counts = {}
    for p in doc['passives']:
        k = 'atlas' if p.get('additional_text', '').startswith('ATLAS ') else p.get('weapon_set', 'global')
        counts[k] = counts.get(k, 0) + 1
    print('passives by weapon_set:', counts, '| skills:', len(doc['skills']))
    if a.pob:
        write_pob(plan, a.pob[0], a.pob[1])
        print('PoB plan written:', a.pob[1])


if __name__ == '__main__':
    main()
