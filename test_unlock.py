"""How next supports are ranked, and one full run against the local engine when it is available."""
import unittest
import unittest.mock
import unlock
LIVE = unlock.engine.LIVE

def option(name, tier=1, boss=0, pack=0, regen=0, need=(0, 0, 0), spirit=0, **more):
    return dict(name=name, tier=tier, boss=boss, pack=pack, regen=regen, need=list(need), spirit=spirit, text='', mana=0, manaWas=0, **more)

def report(*rows):
    return dict(level=50, life=1000, spirit=30, have=[50, 50, 50], unscored=['Parry'],
                rows=[dict(name=n, supports=['x'] * held, add=add, swap=swap) for n, held, add, swap in rows])

class RankTests(unittest.TestCase):
    def test_groups_by_the_slot_that_opens(self):
        a = unlock.shape(report(('Dash', 2, [option('Heft', boss=.04)], []), ('Slash', 3, [option('Heft', boss=.2)], [])))
        self.assertEqual([v['skill'] for v in a['third']['picks']], ['Dash'])
        self.assertEqual([v['skill'] for v in a['fourth']['picks']], ['Slash'])
        self.assertEqual(a['fourth']['picks'][0]['slot'], 4)

    def test_the_slot_that_needs_the_orb_comes_first(self):
        r = report(('Slash', 3, [option('Heft', boss=.2)], []), ('Spin', 3, [option('Focus', pack=.1)], []))
        r['rows'][0]['weapon'] = True
        self.assertEqual([v['skill'] for v in unlock.shape(r)['fourth']['picks']], ['Spin', 'Slash'])

    def test_one_pick_per_skill_and_one_healing_aura(self):
        add = [option('Vitality', regen=9), option('Deadly', pack=.04)]
        a = unlock.shape(report(('Blood', 2, add, []), ('Thunder', 2, add, [])))['third']['picks']
        self.assertEqual([(v['skill'], v['name']) for v in a], [('Blood', 'Vitality'), ('Thunder', 'Deadly')])
        self.assertIsNone(a[1]['cheaper'])

    def test_healing_that_fits_an_old_socket_never_takes_the_new_one(self):
        add = [option('Vitality', regen=9, spirit=10), option('Deadly', pack=.04, spirit=10), option('Swing', pack=.05, spirit=30)]
        swap = [option('Vitality', regen=9, pack=-.005, spirit=10, out='Attunement')]
        a = unlock.shape(report(('Blood', 2, add, swap)))
        self.assertEqual([v['name'] for v in a['swap']['picks']], ['Vitality'])
        # Deadly needs 20 Spirit and Vitality leaves 10.
        self.assertEqual([v['name'] for v in a['third']['picks']], ['Swing'])

    def test_out_of_reach_supports_are_named_but_not_picked(self):
        add = [option('Big', pack=.3, need=(50, 50, 55)), option('Aura', regen=40, spirit=-1), option('Small', pack=.04)]
        a = unlock.shape(report(('Dash', 2, add, [])))['third']
        self.assertEqual([v['name'] for v in a['picks']], ['Small'])
        self.assertEqual((a['blocked']['name'], a['blocked']['lacks']), ('Big', '5 more Intelligence'))

    def test_ties_keep_reach_and_offer_the_lower_gem(self):
        swap = [option('Concentrated Area', boss=.20, out='Rapid'), option('Heavy Swing', tier=4, boss=.18, out='Rapid')]
        pick = unlock.shape(report(('Slash', 3, [], swap)))['swap']['picks'][0]
        self.assertEqual((pick['name'], pick['cheaper']['name'], pick['cheaper']['shorter']), ('Heavy Swing', 'Concentrated Area', True))

    def test_swaps_inside_the_margin_of_error_are_left_out(self):
        a = unlock.shape(report(('Slash', 3, [], [option('Heft', boss=.04, out='Rapid')])))
        self.assertEqual(a['swap']['picks'], [])
        self.assertIn('  nothing big enough to be worth it', list(unlock.lines(dict(a, saved=''))))

    def test_a_tiny_gain_is_not_worth_an_orb(self):
        # RF turned down Close Combat II on Herald of Thunder for +1%, and was right.
        a = unlock.shape(report(('Thunder', 2, [option('Close Combat II', tier=5, pack=.01)], [])))
        self.assertEqual(a['third']['picks'], [])

    def test_higher_versions_show_on_every_skill(self):
        gems = lambda *names: '<Skill>' + ''.join(f'<Gem nameSpec="{n}"/>' for n in names) + '</Skill>'
        raw = ('<PathOfBuilding2><Build level="66"/><Skills>' + gems('Intimidate', 'Tireless', 'Cooldown Recovery I') + gems('Blood', 'Clarity I')
               + gems('Blade', 'Open Wound', 'Rage III') + '</Skills></PathOfBuilding2>').encode()
        data = {'Cooldown Recovery II': 4, 'Clarity II': 4, 'Open Wound II': 5}, {'Clarity I': 10, 'Clarity II': 20}
        with unittest.mock.patch.object(unlock.whatif, 'checked', unlock.whatif.ET.fromstring):
            self.assertEqual([(u['skill'], u['name'], u['tier']) for u in unlock.upgrades(raw, 2, data)], [('Intimidate', 'Cooldown Recovery II', 4)])
            self.assertEqual(len(unlock.upgrades(raw, 10, data)), 2)

    def test_hand_picks_show_until_they_are_done(self):
        def names(*supports, skill='Bloodied Blade'):
            return [h['name'] for h in unlock.by_hand([dict(name=skill, supports=list(supports))])]
        self.assertEqual(names('Rage I', 'Efficiency II'), ['Rage II'])
        self.assertEqual(names('Rage II', 'Efficiency II'), [])
        self.assertEqual(names('Close Combat I', skill='Blade Conduit'), ['Innervate'])
        self.assertEqual(names('Innervate', skill='Blade Conduit'), [])
        # An open socket: shown until it's filled, with this support or any other.
        self.assertEqual(names('Magnified Area II', 'Lightning Attunement', skill='Herald of Blood'), ['Bounty'])
        self.assertEqual(names('Magnified Area II', 'Bounty', skill='Herald of Blood'), [])
        self.assertEqual(names('Magnified Area II', 'Lightning Attunement', 'Heft', skill='Herald of Blood'), [])
        self.assertEqual(names('Steadfast II', 'Brutality I', 'Retaliate II', skill='Parry'), ['Shattering Parry', 'Prolonged Duration II'])

    def test_a_granted_skill_keeps_its_supports(self):
        raw = b'<P><Skill><Gem nameSpec="Parry"/><Gem nameSpec="Steadfast II"/></Skill><Skill><Gem nameSpec="Parry"/></Skill></P>'
        with unittest.mock.patch.object(unlock.whatif, 'checked', unlock.whatif.ET.fromstring):
            self.assertEqual(unlock.socketed(raw), [dict(name='Parry', supports=['Steadfast II'])])

    def test_strength_and_dexterity_cover_each_other(self):
        had = dict(have=[60, 48, 25])
        short = dict(need=[50, 50, 25], spirit=0)
        self.assertEqual(unlock.lacks(short, had), '')
        self.assertEqual(unlock.switch(short, had)[1], 'switch 1 attribute passive from Strength to Dexterity')
        self.assertEqual(unlock.lacks(dict(need=[58, 50, 30], spirit=0), had), '2 more Dexterity and 5 more Intelligence')

    @unittest.skipUnless(LIVE.exists() and (unlock.engine.POB / 'src').is_dir(), 'needs the local engine and save')
    def test_live_character(self):
        a = unlock.measure(LIVE.read_bytes())
        for group in (a['third'], a['fourth'], a['swap']):
            for v in group['picks']:
                self.assertFalse(v['lacks'])
                self.assertGreater(v['worth'], 0)
                self.assertGreaterEqual(v['tier'], 1)
        self.assertTrue(any(a[k] and (k == 'hand' or a[k]['picks']) for k in ('hand', 'third', 'fourth', 'swap')))

if __name__ == '__main__':
    unittest.main()
