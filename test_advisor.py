import tempfile
import unittest
from pathlib import Path
from advisor import Journal, load_plans
from trials import Trial
from unittest.mock import patch

class TrialTests(unittest.TestCase):
    @patch('trials.crop',return_value='fake')
    def test_key_only_and_memory_release(self,crop):
        trial=Trial(True)
        t=trial.armed
        trial.press(None,t)
        self.assertEqual(crop.call_count,0)
        for delta in (0,.1,3.6,4):
            trial.press(123,t+delta)
        self.assertEqual(crop.call_count,2)
        self.assertEqual(trial.status()['seconds'],3.6)
        trial.cancel()
        self.assertEqual(trial.frames,[])

    @patch('trials.crop',side_effect=OSError)
    def test_optional_capture_and_fallback(self,crop):
        trial=Trial()
        trial.press(123,trial.armed)
        trial.press(123,trial.armed+121)
        self.assertEqual(trial.status()['count'],1)
        crop.assert_not_called()
        trial=Trial(True)
        trial.press(123,trial.armed)
        self.assertTrue(trial.status()['message'])
        self.assertEqual(trial.frames,[None])

class JournalTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.log = Path(temp.name)/'Client.txt'
        self.db = self.log.with_suffix('.sqlite')
        self.start()
    def start(self):
        self.j = Journal(self.log,self.db)
        self.addCleanup(self.j.db.close)
    def read(self):
        self.j.refresh()
        return self.j.snapshot('Mithrilborne')
    def line(self,msg,ts=1):
        return f'2026/12/13 18:01:{ts:02} 3243 2a45 [INFO Client 1254] {msg}\n'
    def test_party_filter_restart_and_rotation(self):
        self.assertFalse(self.read()['sessions'])
        self.assertTrue(self.j.error)
        sample = ('2026/12/13 18:00:00 ***** LOG FILE OPENING *****\n'+
            self.line('Generating level 32 area "G2_town" with seed 7')+
            self.line(': Mithrilborne (Duelist) is now level 22',2)+
            self.line(': PartyMember (Witch) is now level 44',3)+
            self.line(': PartyMember has been slain.',4)+
            self.line('@From someone: : Mithrilborne has been slain.',5)+
            self.line(': Mithrilborne has been slain.',6))
        self.log.write_text(sample,encoding='utf8')
        d=self.read()
        self.assertEqual(d['level'],22)
        self.assertEqual(d['area']['name'],'The Ardura Caravan')
        self.assertEqual([e['kind'] for e in d['sessions'][0]['events']],['open','area','level','death'])
        self.assertEqual(self.j.snapshot('PartyMember')['level'],44)
        self.j.db.close()
        self.start()
        self.assertEqual(d,self.read())
        self.log.write_text(self.line('Closing game gracefully',7),encoding='utf8')
        self.assertTrue(self.read()['sessions'][0]['closed'])
        self.log.write_text(sample,encoding='utf8')
        self.assertEqual(self.read()['level'],22)
        self.assertEqual(len(self.read()['sessions']),1)
        self.assertNotIn(b'@From',self.db.read_bytes())
    def test_partial_tail(self):
        line=self.line(': Mithrilborne (Duelist) is now level 23')
        self.log.write_bytes(line[:-2].encode())
        self.assertIsNone(self.read()['level'])
        with self.log.open('ab') as f:f.write(line[-2:].encode())
        self.assertEqual(self.read()['level'],23)
        self.assertEqual(self.j.version,1)

    def test_passives(self):
        self.log.write_text(''.join(self.line('Successfully '+action+' passive skill id: test1, name: Test',i)
            for i,action in enumerate(['allocated','allocated','unallocated','allocated'])))
        events=self.read()['sessions'][0]['events']
        self.assertEqual([e['kind'] for e in events],['passive','refund','passive'])
        self.assertEqual(events[-1]['name'],'Test')
    def test_builds(self):
        self.log.with_suffix('.build').write_text('{"skills":[{"id":"SkillGemCyclone","level_interval":[22,100]}]}')
        (self.log.parent/'bad.build').write_text('{')
        builds,errors=load_plans(self.log.parent)
        self.assertEqual(builds[0]['targets'][0]['lo'],22)
        self.assertEqual(errors,['bad.build'])

    def test_engine_version_warning(self):
        import whatif
        from unittest import mock
        with mock.patch.object(whatif,'engine',return_value=whatif.ENGINE):
            self.assertEqual(whatif.stamped({'a':1})['engineWarning'],'')
        with mock.patch.object(whatif,'engine',return_value='0.27.0'):
            self.assertIn('0.27.0',whatif.stamped({'a':1})['engineWarning'])

    def test_pinned_character(self):
        import settings
        from unittest import mock
        with mock.patch.dict('os.environ',{'ADVISOR_CHARACTER':'New_Hero'}):
            self.assertEqual(settings.character(),'New_Hero')
        with mock.patch.dict('os.environ',{'ADVISOR_CHARACTER':'../evil'}):
            self.assertEqual(settings.character(),'')

    def test_memory(self):
        from fastapi import HTTPException
        self.assertEqual(self.j.profile('One')['revision'],0)
        doc={'trials':[{'target':'Test'}]}
        self.assertEqual(self.j.store_profile('One',0,doc),1)
        self.assertIsNone(self.j.profile('Two')['profile'])
        self.assertEqual(self.j.store_profile('One',1,doc),2)
        with self.assertRaises(HTTPException) as stale:
            self.j.store_profile('One',1,{})
        self.assertEqual(stale.exception.status_code,409)
        self.j.db.close()
        self.start()
        self.assertEqual(self.j.profile('One'),dict(revision=2,profile=doc))
