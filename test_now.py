import json
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from unittest.mock import patch
from xml.etree import ElementTree as ET
import headless_sync
import now

SAVE = '''<PathOfBuilding2>
<Build className="Duelist" ascendClassName="Master at Arms" level="47"><PlayerStat stat="Life" value="851"/>
<PlayerStat stat="Dex" value="64"/><PlayerStat stat="ReqDex" value="65"/></Build>
<Items activeItemSet="1"><Item id="4">
Rarity: RARE
Blood Beak
Slaughter Blade
Unique ID: abc
Sockets: S
Rune: Storm Rune
Implicits: 0
59% increased Physical Damage
</Item><ItemSet id="1"><Slot itemId="4" name="Weapon 1"/><Slot itemId="0" name="Ring 1"/></ItemSet></Items>
<Skills activeSkillSet="1"><SkillSet id="1"><Skill enabled="true" set1="false"><Gem nameSpec="Parry" level="12" quality="0"/>
<Gem nameSpec="Steadfast I" level="1"/></Skill></SkillSet></Skills>
<Tree activeSpec="1"><Spec nodes="1,2,3,9"><WeaponSet1 nodes="2"/><WeaponSet2 nodes="3"/></Spec></Tree></PathOfBuilding2>'''
PLAN = {'milestones': [{'id': 'M1', 'label': 'soon'}], 'ascendancy_nodes': [],
        'passives': [{'node': 1, 'set': 0, 'milestone': None}, {'node': 2, 'set': 2, 'milestone': None},
                     {'node': 3, 'set': 2, 'milestone': None}, {'node': 7, 'set': 3, 'milestone': 'M1'}]}
LOG = '''2026/12/21 11:00:00 1 2 [INFO Client 3] Successfully allocated passive skill id: old1, name: Before
2026/12/21 12:00:00 1 2 [INFO Client 3] Successfully allocated passive skill id: new1, name: After
2026/12/21 12:01:00 1 2 [INFO Client 3] : Mithrilborne (Duelist) is now level 48
2026/12/21 12:02:00 1 2 [INFO Client 3] : Friend (Witch) is now level 90
2026/12/21 12:03:00 1 2 [INFO Client 3] @From Someone: my secret chat
'''

class Now(unittest.TestCase):
    def report(self, full=False):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'Client.txt'
            path.write_text(LOG, encoding='utf-8')
            log = now.events('Mithrilborne', path)
        return now.report(ET.fromstring(SAVE), datetime(2026, 12, 21, 11, 30), log, PLAN,
                          {7: 'Grenadier', 9: 'Odd Node', 2: 'Two'}, full, datetime(2026, 12, 21, 12, 5))

    def test_log_fills_in_what_happened_since_the_save(self):
        text = self.report()
        self.assertIn('level 48', text)
        self.assertIn('took After', text)
        for hidden in ('Before', 'Friend', '90', 'secret'):
            self.assertNotIn(hidden, text)

    def test_state_and_plan(self):
        text = self.report()
        self.assertIn('Dex 64 (needs 65, SHORT)', text)
        self.assertIn('Parry 12: Steadfast I', text)
        self.assertIn('Weapon 1: Blood Beak, Slaughter Blade [Storm Rune]', text)
        self.assertNotIn('59% increased', text)
        self.assertIn('59% increased', self.report(full=True))
        self.assertIn('SET 3: Grenadier 7', text)
        self.assertIn('Taken but not in the plan: Odd Node 9', text)
        self.assertIn('In a different set than planned: Two 2', text)

class Penalty(unittest.TestCase):
    def test_the_furthest_act_sets_it(self):
        def area(*codes):
            older = [(datetime(2025, 1, 1), 'area', 'MapSeepage', 71)]  # another character's
            return older + [(datetime(2026, 1, 1), 'level', '', 2)] + [(datetime(2026, 1, 2), 'area', code, 1) for code in codes]
        self.assertEqual(now.penalty(area('G5_town', 'G2_1', 'HideoutFelled')), -40 + now.MISSED)
        self.assertEqual(now.penalty(area('G5_town', 'MapRiverbank')), -60 + now.MISSED)
        self.assertIsNone(now.penalty(area('HideoutFelled')))
        self.assertIsNone(now.penalty([(datetime(2026, 1, 1), 'area', 'G5_town', 60)]))

class GearCheck(unittest.TestCase):
    ITEMS = {'Boots': 'old', 'Belt': 'rope'}
    SAVED = {'Boots': {'next': 50, 'item': 'old'}, 'Belt': {'next': 52, 'item': 'rope'}}

    def test_due_and_not_due(self):
        line = lambda level, saved=self.SAVED, items=self.ITEMS: now.gear_check(items, saved, level)
        self.assertIn('due now, none recorded', line(47, {}))
        self.assertEqual(line(49), 'Gear check: next at level 50')
        self.assertIn('due now for Boots. Run', line(50))
        self.assertIn('due now for Boots, Belt. Run', line(52))
        self.assertIn('due now for Ring 1.', line(49, items=dict(self.ITEMS, **{'Ring 1': 'new'})))

    def test_a_changed_item_is_not_judged_by_its_old_check(self):
        text = now.gear_check({'Boots': 'new', 'Belt': 'rope'}, self.SAVED, 50)
        self.assertEqual(text, 'Gear check: next at level 52. Changed since the last check: Boots')
        self.assertIn('due now.', now.gear_check({'Boots': 'new'}, self.SAVED, 47))

    def test_missing_or_broken_file_means_due(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'checks.json'
            self.assertEqual(now.checks('Hero', path), {})
            path.write_text('{oops')
            self.assertEqual(now.checks('Hero', path), {})

class Ask(unittest.TestCase):
    def test_a_request_refreshes_early_but_not_within_a_minute(self):
        with tempfile.TemporaryDirectory() as folder:
            calls, ask = [], Path(folder) / 'refresh-request.txt'
            with patch.multiple(headless_sync, PLANNER=Path(folder), ASK=ask, planner_open=lambda: False,
                                status=lambda text: None, sync=lambda locked: calls.append(1)), \
                 patch.object(headless_sync.live_planner, 'playing', lambda: False):
                due = 1000 + headless_sync.INTERVAL
                ask.write_text('now')
                self.assertEqual(headless_sync.tick(due, 1030), due)
                self.assertTrue(ask.exists())
                self.assertEqual(headless_sync.tick(due, 1060), 1060 + headless_sync.INTERVAL)
                self.assertFalse(ask.exists())
                headless_sync.tick(due, 1200)
            self.assertEqual(calls, [1])

if __name__ == '__main__':
    unittest.main()
