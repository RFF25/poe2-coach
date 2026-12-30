import base64
import contextlib
import gzip
import io
import json
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest import mock
from urllib.parse import unquote
import now
import trade
import whatif

ROW = {'slot': 'Boots', 'worn': 'Old Boots', 'category': 'armour.boots', 'level': 47, 'wear': {'str': 68, 'dex': 64, 'int': 27},
       'blank': {'score': -4}, 'fair': {'score': 28, 'damage': 0, 'safe': 19, 'sum': 30, 'lines': ['+90 to maximum Life']},
       'mods': [{'id': f'explicit.stat_{n}', 'weight': 1 / 3} for n in range(40)],
       'must': [{'id': 'explicit.stat_2250533757', 'text': '#% increased movement speed', 'min': 20}]}
LIVE = whatif.ROOT / '.advisor/planner/Builds/Live/Mithrilborne.xml'

class Links(unittest.TestCase):
    def test_slot_names(self):
        for said, slot in (('boots', 'Boots'), ('ring', 'Ring 1'), ('Ring 2', 'Ring 2'), ('body', 'Body Armour'), ('weapon2', 'Weapon 2')):
            self.assertEqual(trade.find(said), slot)
        self.assertIsNone(trade.find('hat'))
        self.assertIsNone(trade.find(''))

    def test_search_asks_for_a_real_upgrade_within_the_ceiling(self):
        search = trade.query(ROW, 5.0)
        weights, must = search['stats']
        self.assertEqual(weights['value'], {'min': 17})  # 4 for the worn pair, plus half of the other 26
        self.assertEqual(len(weights['filters']), trade.MOST)
        self.assertEqual(must['filters'], [{'id': 'explicit.stat_2250533757', 'value': {'min': 20}}])
        filters = search['filters']
        self.assertEqual(filters['trade_filters']['filters']['price'], {'max': 5})
        self.assertEqual(filters['req_filters']['filters']['lvl'], {'max': 47})
        self.assertEqual(filters['req_filters']['filters']['int'], {'max': 27})
        self.assertEqual(trade.query(ROW, 5, aim=1)['stats'][0]['value'], {'min': 30})
        self.assertNotIn('equipment_filters', filters)
        belt = trade.query(dict(ROW, category='accessory.belt'), 5)['filters']['req_filters']['filters']
        self.assertEqual(belt, {'lvl': {'max': 47}})  # belts have no attribute requirements to limit
        self.assertTrue(all(g['disabled'] is False for g in filters.values()))
        self.assertEqual(trade.query(ROW, 1, 'divine')['filters']['trade_filters']['filters']['price'], {'max': 1, 'option': 'divine'})
        sword = trade.query(dict(ROW, physical=61.6), 5)
        self.assertEqual(sword['filters']['equipment_filters'], {'filters': {'dps': {'min': 62}}, 'disabled': False})

    def test_good_items_are_not_hidden(self):
        filters = trade.query(ROW, 5)['filters']
        self.assertNotIn('min', filters['req_filters']['filters']['lvl'])
        self.assertNotIn('rarity', filters['type_filters']['filters'])
        row = dict(ROW, mods=[{'id': 'explicit.stat_1', 'weight': 2, 'also': ['fractured.stat_1']}, {'id': 'explicit.stat_2', 'weight': 1}],
                   must=[dict(ROW['must'][0], any=['fractured.stat_2250533757'])])
        weights, must = trade.query(row, 5)['stats']
        self.assertEqual([f['id'] for f in weights['filters']], ['explicit.stat_1', 'explicit.stat_2'])  # the site would count a second id again
        self.assertEqual((must['type'], must['value'], len(must['filters'])), ('count', {'min': 1}, 2))

    def test_mods_that_drain_mana_are_never_asked_for(self):
        mods = [dict(id='explicit.stat_1', weight=2, template='#% of damage is taken from mana before life', also=['crafted.stat_1']),
                dict(id='explicit.stat_2', weight=1, template='# to maximum life')]
        self.assertEqual(trade.weights(mods), [('explicit.stat_2', 1)])

    def test_simple_search_asks_for_two_mods_and_no_score(self):
        mods = [dict(id=f'explicit.stat_{n}', weight=1, amount=amount, gain=gain) for n, amount, gain in ((1, 110, 14), (2, 23, 11), (3, 23, 6))]
        stats = trade.query(dict(ROW, mods=mods, must=[]), 2, simple=True)['stats']
        self.assertEqual(stats, [{'type': 'and', 'filters': [{'id': 'explicit.stat_1', 'value': {'min': 82}}]},
                                 {'type': 'count', 'value': {'min': 1}, 'filters': [{'id': 'explicit.stat_2', 'value': {'min': 17}}]}])
        self.assertEqual(trade.plain(mods, .9)[0]['filters'][0]['value'], {'min': 104})

    def test_must_haves_replace_the_score(self):
        mods = [dict(id='explicit.stat_1', template='# to maximum life'), dict(id='explicit.stat_2', template='#% to fire resistance'),
                dict(id='explicit.stat_3', template='#% to cold resistance'), dict(id='implicit.stat_3', template='#% to cold resistance')]
        life, either = trade.query(dict(ROW, mods=mods, must=[]), 1, needs=['maximum life=80', 'resistance=15'])['stats']
        self.assertEqual(life['filters'], [{'id': 'explicit.stat_1', 'value': {'min': 80}}])
        self.assertEqual((either['value'], [f['id'] for f in either['filters']]), ({'min': 1}, ['explicit.stat_2', 'explicit.stat_3']))
        self.assertEqual(len(trade.insist(mods, ['maximum life|cold=15'])[0]['filters']), 2)
        with self.assertRaises(ValueError):
            trade.insist(mods, ['mana=10'])

    def test_boots_can_ask_for_more_speed_and_yellow_only(self):
        row = trade.faster(json.loads(json.dumps(ROW)), 25)
        self.assertEqual(row['must'][0]['min'], 25)
        self.assertEqual(trade.faster(row, 0)['must'][0]['min'], 25)
        self.assertEqual(trade.query(row, 1, rare=True)['filters']['type_filters']['filters']['rarity'], {'option': 'rare'})

    def test_a_worn_item_better_than_a_fair_buy_is_still_the_floor(self):
        self.assertEqual(trade.least(dict(ROW, blank={'score': -50})), 50)

    def test_link_holds_the_whole_search(self):
        search = trade.query(ROW, 5)
        url = trade.link('Conquerors of Wraeclast', search)
        league, packed = url.removeprefix('https://www.pathofexile.com/trade2/search/poe2/').split('/')
        self.assertEqual(unquote(league), 'Conquerors of Wraeclast')
        self.assertEqual(json.loads(gzip.decompress(base64.urlsafe_b64decode(packed))), search)

    def test_reason(self):
        text = trade.reason(ROW)
        self.assertIn('+19% survivability', text)
        self.assertIn('Must have 20% increased movement speed.', text)
        self.assertNotIn('Not worth', text)
        self.assertIn('Not worth a trip', trade.reason(dict(ROW, fair=dict(ROW['fair'], damage=-5, safe=14))))
        self.assertNotIn('Not worth', trade.reason(dict(ROW, fair=dict(ROW['fair'], damage=3, safe=7))))

    def test_weaker_slots_are_checked_sooner(self):
        self.assertEqual([trade.wait(g) for g in (35, 20, 19.9, 10, 9.9, -3)], [3, 3, 4, 4, 5, 5])

    def test_checks_are_saved_for_now_to_read(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'checks.json'
            trade.remember('Hero', [ROW, {'slot': 'Belt', 'error': 'x'}], {'Boots': 'Old Boots'}, '2026-12-21', path)
            trade.remember('Other', [ROW], {}, '2026-12-21', path)
            trade.remember('Hero', [dict(ROW, slot='Helmet')], {'Helmet': 'Hat'}, '2026-12-21', path)
            saved = now.checks('Hero', path)
        self.assertEqual(set(saved), {'Boots', 'Helmet'})
        self.assertEqual(saved['Boots'], dict(level=47, date='2026-12-21', gain=19, next=51, item='Old Boots'))

    def test_bad_price_is_refused(self):
        for bad in (['boots', '--max', '0'], ['hat', '--max', '5']):
            with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
                trade.main(bad)

    @unittest.skipUnless(LIVE.exists(), 'needs the local save')
    def test_shopping_ahead_uses_that_level_and_is_not_a_check(self):
        seen = []
        def score(raw, slot):
            seen.append(trade.ET.fromstring(raw).find('Build').get('level'))
            return {'slot': slot, 'error': 'x'}
        with mock.patch.object(trade, 'score', score), mock.patch.object(trade, 'remember') as saved, contextlib.redirect_stdout(io.TextIOWrapper(io.BytesIO())):
            trade.main(['boots', '--max', '1', '--level', '52'])
            saved.assert_not_called()
            trade.main(['boots', '--max', '1'])
            saved.assert_called_once()
        self.assertEqual(seen[0], '52')

@unittest.skipUnless(LIVE.exists() and (whatif.ROOT / '.advisor/pob').exists(), 'needs the local engine and save')
class Engine(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        def wearing(*amulet):
            root = trade.ET.fromstring(LIVE.read_bytes())
            item = trade.ET.Element('Item', id='999')
            item.text = '\n'.join(('Rarity: UNIQUE', 'Tester', 'Crimson Amulet', 'Implicits: 0', '10 Life Regeneration per second') + amulet)
            root.find('Items').insert(0, item)
            for slot in root.findall("Items/ItemSet/Slot[@name='Amulet']"):
                slot.set('itemId', '999')
            return whatif.configure(trade.ET.tostring(root), None, 'boss')
        raw = whatif.configure(LIVE.read_bytes(), None, 'boss')
        jobs = ((raw, 'Helmet'), (raw, 'Ring 1'), (raw, 'Weapon 1'), (raw, 'Belt'), (wearing(), 'Belt'), (wearing('Life Recovery from Regeneration is not applied'), 'Belt'))
        with ThreadPoolExecutor(6) as pool:
            cls.helmet, cls.ring, cls.sword, cls.belt, cls.plain, cls.igniferis = pool.map(lambda job: trade.score(*job), jobs)

    def test_weights_are_usable(self):
        for row in (self.sword, self.belt):
            self.assertNotIn('error', row)
            self.assertTrue(row['mods'])
            self.assertTrue(all(m['weight'] > 0 and '.stat_' in m['id'] for m in row['mods']))
        self.assertGreater(self.sword['physical'], 0)
        self.assertGreater(max(m['damage'] for m in self.sword['mods']), 2)

    def test_life_and_resistances_count_as_survivability(self):
        found = {m['template']: m for m in self.belt['mods'] if m['id'].startswith('explicit')}
        self.assertGreater(found['# to maximum life']['safe'], 0)
        self.assertEqual(found['# to maximum life']['damage'], 0)

    def test_strength_and_dexterity_are_one_pool(self):
        found = {m['template']: m for m in self.ring['mods'] if m['id'].startswith('explicit')}
        self.assertAlmostEqual(found['# to dexterity']['weight'], found['# to strength']['weight'], delta=.01)
        self.assertFalse([m for m in self.helmet['must'] if m['text'] in ('# to strength', '# to dexterity')])

    def test_igniferis_doubles_regeneration(self):
        once, twice = ({m['template']: m for m in row['mods']}['# life regeneration per second'] for row in (self.plain, self.igniferis))
        self.assertAlmostEqual(twice['weight'] / once['weight'], 2, delta=.1)

if __name__ == '__main__':
    unittest.main()
