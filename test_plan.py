"""Guide flags, and a full run of the build planner against the local engine when it is available."""
import copy
import unittest
import whatif
REAL = whatif.ROOT/'.advisor/planner/Builds/Mithrilborne.xml'

def node(uid, **more):
    return dict(id=uid, name=uid, stats=[], **more)

class GuideTests(unittest.TestCase):
    def test_marks_guide_nodes_without_touching_the_cached_report(self):
        side = dict(rows=[dict(target=node('a'), path=[node('p'), node('a')], cost=2, damage=.1, safe=0)],
                    next=dict(points=1, nodes=[node('p')], damage=.1, safe=0))
        report = dict(passives=dict(damage=side), weak=[node('w', damage=0, safe=0)],
                      reach=[node('a', cost=2, damage=.1, safe=0), node('b', cost=1, damage=.04, safe=.03),
                             node('c', cost=1, damage=.5, safe=0), node('d', cost=1, damage=0, safe=0)])
        before = copy.deepcopy(report)
        r = whatif.mark(report, {'a','b','d'})
        self.assertEqual(report, before)
        self.assertTrue(r['passives']['damage']['rows'][0]['target']['guide'])
        self.assertFalse(r['passives']['damage']['next']['nodes'][0]['guide'])
        self.assertEqual([n['id'] for n in r['guide']], ['b','a'])
        self.assertNotIn('reach', r)

    @unittest.skipUnless(REAL.exists() and (whatif.ROOT/'.advisor/pob').exists(), 'needs the local engine and save')
    def test_real_character(self):
        raw = whatif.configure(REAL.read_bytes(), dict(level=23, act=2), 'boss')
        r = whatif.calculate(raw, -3, 2)
        self.assertEqual(r['enemy'], dict(level=23, kind='Boss', penalty=-10))
        self.assertGreaterEqual(r['now']['dps'], r['now']['hold']*.999)
        self.assertGreaterEqual(r['now']['burst'], r['now']['burstHold']*.99)
        self.assertGreaterEqual(r['after']['fight'], r['now']['fight'])
        for side in r['passives'].values():
            self.assertLessEqual(side['next']['points'], 5)
            for row in side['rows']:
                self.assertEqual(len(row['path']), row['cost'])
                self.assertEqual(row['path'][-1]['id'], row['target']['id'])
        self.assertTrue(all(s['could'] <= 20 and s['level'] < s['could'] for s in r['behind']))
        # Melee passives must reach sword skills. The engine's own data leaves them out.
        melee = [t for t in r['reach'] if any(s.endswith('increased Melee Damage') for s in t['stats'])]
        self.assertTrue(melee and all(t['damage'] > .02 for t in melee))
        names = {s['name'] for s in r['skills']}
        self.assertTrue(names.isdisjoint(f['name'] for f in r['fresh']))

if __name__ == '__main__':
    unittest.main()
