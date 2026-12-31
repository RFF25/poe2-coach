"""The next point must always be the plan's own next step."""
import collections
from datetime import datetime
import json
from pathlib import Path
import tempfile
import unittest
from xml.etree import ElementTree as ET
import build_file
import now
import passive

LIVE = passive.headless_sync.PLANNER / 'Builds/Live/Mithrilborne.xml'
SAVED = datetime(2026, 12, 21, 12)
PLAN = dict(milestones=[dict(id='M1', label='soon'), dict(id='M2', label='later', before='Run the test.')],
            passives=[dict(node=1, set=0, milestone=None)] + [dict(node=n, set=s, milestone=m) for n, s, m in
                      ((2, 0, 'M1'), (3, 0, 'M1'), (4, 2, 'M1'), (5, 1, 'M1'), (6, 0, 'M2'))])
NEAR = collections.defaultdict(set)
for a, b in ((passive.graph.START, 1), (1, 2), (2, 3), (1, 4), (3, 5), (3, 6)):
    NEAR[a].add(b)
    NEAR[b].add(a)
INFO = {n: dict(name=f'Node {n}', kind='N' if n == 3 else 's', stats=[]) for n in range(1, 7)}

def event(hour, kind, detail=''):
    return datetime(2026, 12, 21, hour), kind, detail, 48

class PassiveTests(unittest.TestCase):
    def ask(self, taken, spare=0):
        return passive.answer(PLAN, taken, NEAR, INFO, spare)

    def test_follows_the_plan_and_names_the_destination(self):
        a = self.ask({1: 0}, 2)
        self.assertEqual((a['next']['node'], a['next']['set'], a['next']['toward'], a['spare']), (2, 'GLOBAL', 'Node 3', 2))
        self.assertEqual([p['node'] for p in a['then']], [3, 4, 5, 6])
        # Node 5 is planned for set 1 but doesn't connect until node 3 is taken.
        self.assertEqual([p['node'] for p in a['sets']], [4])

    def test_warns_when_a_milestone_starts(self):
        self.assertEqual(self.ask({1: 0, 2: 0, 3: 0})['before'], '')
        self.assertEqual(self.ask({1: 0, 2: 0, 3: 0, 4: 2, 5: 1})['before'], 'Run the test.')

    def test_a_loan_ends_when_its_stage_begins(self):
        plan = dict(PLAN, passives=[dict(node=1, set=0, milestone=None), dict(node=4, set=2, milestone='M1', until='M2'),
                                    dict(node=2, set=0, milestone='M1'), dict(node=3, set=0, milestone='M2'), dict(node=4, set=0, milestone='M2')])
        nodes = lambda taken: [p['node'] for p in passive.open_now(plan, taken)]
        self.assertEqual(nodes({1: 0}), [4, 2, 3, 4])
        self.assertEqual(nodes({1: 0, 4: 2, 2: 0}), [3])
        self.assertEqual(nodes({1: 0, 2: 0, 3: 0}), [4])  # refunded from set 2: only the final place is left
        self.assertEqual(passive.answer(plan, {1: 0, 2: 0, 3: 0}, NEAR, INFO)['next']['set'], 'GLOBAL')

    def test_says_when_finished_or_cut_off(self):
        done = self.ask({n: 0 for n in range(1, 7)})
        self.assertEqual((done['next'], done['left']), (None, 0))
        self.assertIn('complete', passive.lines(done)[1])
        cut = self.ask({})  # node 1 was refunded, and everything else leans on it
        self.assertEqual((cut['next'], cut['left']), (None, 5))
        self.assertIn('refunded', passive.lines(cut)[1])

    @unittest.skipUnless(now.TREE.exists(), 'needs the passive tree data')
    def test_a_locked_passive_waits_for_its_keys(self):
        near = {55483: {40318}}
        master = dict(node=55483, set=0)
        self.assertFalse(passive.reachable(master, {40318: 0, 23537: 0}, near))
        self.assertTrue(passive.reachable(master, {40318: 0, 23537: 0, 43370: 0}, near))

    def test_set_3_catches_up_for_free(self):
        plan = dict(PLAN, passives=PLAN['passives'] + [dict(node=7, set=3, milestone='M1'), dict(node=8, set=3, milestone='M1')])
        near = collections.defaultdict(set, {n: set(v) for n, v in NEAR.items()})
        for a, b in ((1, 7), (7, 8), (1, 9)):
            near[a].add(b)
            near[b].add(a)
        info = INFO | {n: dict(name=f'Node {n}', kind='s', stats=[]) for n in (7, 8, 9)}
        a = passive.answer(plan, {1: 0, 4: 2}, near, info)
        self.assertEqual(([p['node'] for p in a['free']], a['old'], a['next']['node']), ([7], [], 2))
        # Node 9 is an old set 3 passive the plan has dropped. It fills the room until RF refunds it.
        a = passive.answer(plan, {1: 0, 4: 2, 9: 3}, near, info)
        self.assertEqual((a['free'], a['old'], [p['node'] for p in a['sets']]), ([], ['Node 9'], [7]))
        self.assertIn('refund the 1 old', '\n'.join(passive.lines(a)))

    def test_a_free_set_3_passive_does_not_use_up_a_level(self):
        self.assertEqual(passive.waiting([event(9, 'level'), event(10, 'passive', 'third|Free')], {'third'}), 1)

    def test_the_log_moves_it_on_before_the_next_save(self):
        known = {'a': 2, 'b': 1, 'c': 4}
        log = [event(8, 'passive', 'c|Old'), event(13, 'passive', 'a|New'), event(13, 'passive', 'zz|Unknown'), event(14, 'refund', 'b|Gone')]
        self.assertEqual(passive.caught_up({1: 0}, log, SAVED, {2: 0, 4: 2}, known), {2: 0})

    def test_the_log_beats_a_save_that_was_already_old_when_downloaded(self):
        self.assertEqual(passive.caught_up({1: 0}, [event(11, 'passive', 'a|New')], SAVED, {2: 0}, {'a': 2}), {1: 0, 2: 0})

    def test_counts_levels_since_the_last_point(self):
        self.assertEqual(passive.waiting([event(9, 'level'), event(10, 'passive'), event(11, 'level'), event(12, 'death'), event(13, 'level')]), 2)

    @unittest.skipUnless(LIVE.exists() and now.TREE.exists(), 'needs the local tree and save')
    def test_walking_the_real_plan_never_leaves_it(self):
        plan = json.loads(now.PLAN.read_text(encoding='utf-8'))
        near, info, _ = passive.tree()
        taken = now.passives(ET.parse(LIVE).getroot())
        wanted = [p for p in plan['passives'] if p['node'] not in taken]
        for p in wanted:
            for q in plan['passives']:  # refund what was only on loan until this stage
                if q.get('until') == p['milestone'] and taken.get(q['node']) == q['set']:
                    del taken[q['node']]
            a = passive.answer(plan, taken, near, info)
            self.assertEqual((a['next']['node'], a['next']['set']), (p['node'], now.SETS[p['set']]))
            taken[p['node']] = p['set']
        self.assertIsNone(passive.answer(plan, taken, near, info)['next'])

    def test_the_build_file_carries_the_atlas_order_after_the_passives(self):
        plan = dict(PLAN, name='n', ascendancy='Duelist1', skills=[],
                    atlas=[dict(id='WhiteShrinesSmall', name='Scattered Relics', note='More Shrines.')])
        with tempfile.TemporaryDirectory() as tmp:
            doc = build_file.write_build(plan, {n: (f's{n}', f'Node {n}') for n in range(1, 7)}, Path(tmp)/'x.build')
        self.assertEqual(len(doc['passives']), len(PLAN['passives']) + 1)
        self.assertEqual(doc['passives'][-1], dict(id='WhiteShrinesSmall', additional_text='ATLAS 1. Scattered Relics. More Shrines.'))

if __name__ == '__main__':
    unittest.main()
