"""The calculator must face enemies from the character's own progress, not PoB's endgame default."""
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET
from fastapi import HTTPException
import whatif
from advisor import Journal

SAVE = b'''<PathOfBuilding2><Build level="23"/><Config activeConfigSet="2">
<ConfigSet id="1"><Input name="enemyLevel" number="80"/></ConfigSet>
<ConfigSet id="2"><Input name="enemyIsBoss" string="Uber"/><Input name="enemyFireResist" number="75"/>
<Input name="conditionEnemyShocked" boolean="true"/></ConfigSet></Config></PathOfBuilding2>'''
REAL = whatif.ROOT/'.advisor/planner/Builds/Mithrilborne.xml'

def inputs(raw, which):
    found = ET.fromstring(raw).find(f"Config/ConfigSet[@id='{which}']")
    return {i.get('name'): i.get('string') or i.get('number') or i.get('boolean') for i in found}

class EnemyTests(unittest.TestCase):
    def test_scene_replaces_enemy_in_active_set_only(self):
        raw = whatif.configure(SAVE, dict(level=20, act=2), 'boss')
        self.assertEqual(inputs(raw, 2), dict(conditionEnemyShocked='true', enemyIsBoss='Boss',
                                              enemyLevel='20', resistancePenalty='-10'))
        self.assertEqual(inputs(raw, 1), dict(enemyLevel='80'))

    def test_fallback_pob_and_missing_config(self):
        self.assertEqual(whatif.configure(SAVE, None, 'pob'), SAVE)
        raw = whatif.configure(b'<PathOfBuilding2><Build level="40"/></PathOfBuilding2>', None, 'normal')
        self.assertEqual(inputs(raw, 1), dict(enemyIsBoss='None', enemyLevel='40', resistancePenalty='-20'))
        for bad in (b'<Other/>', b'nonsense', b'<!DOCTYPE x><PathOfBuilding2/>', b'<PathOfBuilding2/>'):
            with self.assertRaises(HTTPException):
                whatif.configure(bad, None, 'boss')

    def test_a_known_penalty_beats_the_act(self):
        self.assertEqual(inputs(whatif.configure(SAVE, dict(level=20, act=2), 'boss', -35), 2)['resistancePenalty'], '-35')

    def test_acts(self):
        self.assertEqual([whatif.act_for(n) for n in (1,15,16,32,33,45,46,53,54,58,62,80)],
                         [1,1,2,2,3,3,4,4,5,6,7,7])

    @unittest.skipUnless(REAL.exists() and (whatif.ROOT/'.advisor/pob').exists(), 'needs the local engine and save')
    def test_engine_uses_requested_enemy(self):
        scene = dict(area='Test', level=23, act=2)
        raw = REAL.read_bytes()
        report = whatif.calculate(whatif.configure(raw, scene, 'boss'), -2, 0)
        self.assertEqual(report['enemy'], dict(kind='Boss', level=23, penalty=-10))
        fire = {t['name']: t for t in report['types']}['Fire']
        endgame = {t['name']: t for t in whatif.calculate(whatif.configure(raw, scene, 'pob'), -2, 0)['types']}['Fire']
        self.assertEqual(fire['resist']-endgame['resist'], 50)
        self.assertGreater(fire['hit'], endgame['hit'])

class SceneTests(unittest.TestCase):
    def scene(self, *lines):
        with tempfile.TemporaryDirectory() as tmp:
            log = Path(tmp)/'Client.txt'
            log.write_text('2026/12/13 18:00:00 ***** LOG FILE OPENING *****\n'+''.join(
                f'2026/12/13 18:{i:02}:01 3243 2a45 [INFO Client 1254] {m}\n' for i, m in enumerate(lines, 1)), encoding='utf8')
            j = Journal(log, Path(tmp)/'j.sqlite')
            try:
                j.refresh()
                return j.snapshot('Hero')['scene']
            finally:
                j.db.close()

    def test_only_named_events_place_the_character(self):
        area = 'Generating level {} area "{}" with seed 7'.format
        level = ': Hero (Duelist) is now level {}'.format
        self.assertIsNone(self.scene(area(20,'G2_3')))
        got = self.scene(area(20,'G2_3'), level(22), area(32,'G2_town'), ': Hero has been slain.',
                         area(38,'G3_10_Airlock'), ': Other (Witch) is now level 40')
        self.assertEqual((got['level'], got['act']), (20, 2))
        # Going back to an easy zone lowers the enemy but keeps the act penalty.
        got = self.scene(area(20,'G2_3'), level(22), area(4,'G1_4'), ': Hero has been slain.')
        self.assertEqual((got['level'], got['act']), (4, 2))
        # A reused name starts over.
        got = self.scene(area(20,'G2_3'), level(22), area(2,'G1_2'), level(2))
        self.assertEqual((got['level'], got['act']), (2, 1))

if __name__ == '__main__':
    unittest.main()
