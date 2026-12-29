"""The PoB sync extension in pob-ext/ and the Main.lua hooks that load it. No PoB window is opened."""
from pathlib import Path
import sys
import unittest
ROOT = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'.advisor/python'))
from lupa.luajit21 import LuaRuntime
import io
import json
import tempfile
import urllib.error
from unittest import mock
import headless_sync
import live_planner
from live_planner import PLANNER, EXTENSION

# PoB's own quest table. The planner and the headless engine ship the same file.
QUESTS = next((p for p in (PLANNER/'Data/QuestRewards.lua', ROOT/'.advisor/pob/src/Data/QuestRewards.lua') if p.exists()), None)
UPSTREAM = ROOT/'.advisor/pob/src/Modules/Main.lua'

def load(lua, name='Mithrilborne'):
    """Load the extension as PoB would, with the character the live planner passes in."""
    lua.globals().ADVISOR_NAME = name
    lua.execute("local real=os.getenv; os.getenv=function(k) if k=='ADVISOR_CHARACTER' then return ADVISOR_NAME end return real(k) end")
    return lua.execute(EXTENSION.read_text(encoding='utf8'))

class SyncTests(unittest.TestCase):
    def test_a_downloaded_character_is_imported_by_our_engine(self):
        save='<PathOfBuilding2><Build/><Items><Item>x</Item></Items><Skills><Gem/></Skills><Tree><Spec/></Tree></PathOfBuilding2>'
        with tempfile.TemporaryDirectory() as d:
            d=Path(d); live=d/'Live/A.xml'; build=d/'A.xml'; build.write_text('old')
            with mock.patch.object(live_planner,'PLANNER',d), mock.patch.object(live_planner,'CHAR',d/'c.json'), \
                 mock.patch.object(headless_sync,'imported',return_value=save.encode()) as engine:
                (d/'c.json').write_text('{}')
                live_planner.receive(live,build,'A')
                engine.assert_called_once_with(b'old',b'{}','A')
                self.assertEqual(live.read_text(),save)
                engine.side_effect=headless_sync.SyncError('no')
                (d/'c.json').write_text('{}')
                with self.assertRaises(headless_sync.SyncError): live_planner.receive(live,build,'A')
                self.assertFalse((d/'c.json').exists())
                self.assertEqual(live.read_text(),save)

    def test_timer_game_gate_and_character(self):
        lua=LuaRuntime()
        lua.execute("data={questRewards={}}")
        tick=load(lua)
        lua.globals().tick=tick
        lua.execute("""
        local f,now,n={},10000,0
        package.loaded.dkjson={encode=function(c) return 'json:'..c.name end}
        os.time=function()return now end
        os.remove=function(a) f[a]=nil end
        os.rename=function(a,b) f[b]=f[a];return true end
        io.open=function(path,mode)
          return {read=function()return f[path] end,write=function(_,v) f[path]=v;return true end,close=function()return true end}
        end
        local char={name='Mithrilborne',skills={},equipment={},passives={}}
        local sel={list={{char={name='Someone Else'}},{char=char}},selIndex=1}
        local t={charImportMode='GETACCOUNTNAME',controls={charSelect=sel}}
        function t:DownloadCharacterList() n=n+1;self.charImportMode='SELECTCHAR' end
        function t:DownloadCharacter(cb) cb(sel.list[sel.selIndex].char) end
        -- Any open build will do, and unsaved edits are safe: nothing is imported in the window.
        local a={mode='BUILD',modes={BUILD={importTab=t,dbFileName='Endgame.xml',unsaved=true}},userPath='',popups={{}}}
        local function frame(seconds,live)
          now=now+seconds
          f['advisor-game.txt']=live and now or 0
          tick(a)
        end
        frame(1,false);assert(n==0)
        t.charImportMode='AUTHENTICATION';frame(1,true);assert(n==0 and f['advisor-status.txt']:find('Authorize'))
        t.charImportMode='GETACCOUNTNAME';frame(1,true);frame(1,true)
        assert(n==1 and sel.selIndex==2 and f['advisor-char.json']=='json:Mithrilborne')
        f['advisor-char.json']=nil
        frame(898,true);assert(n==1)
        frame(1,true);assert(n==2)
        frame(1,false);assert(not f['advisor-char.json'])
        frame(900,true);char.name='Other';frame(1,true);assert(not f['advisor-char.json'])
        """)

    def test_no_character_never_imports(self):
        lua=LuaRuntime()
        lua.execute("data={questRewards={}}")
        lua.globals().tick=load(lua,'')
        lua.execute("""
local f,now,n={},10000,0
os.time=function()return now end
io.open=function(path) return {read=function()return f[path] end,write=function(_,v) f[path]=v;return true end,close=function()return true end} end
local t={charImportMode='GETACCOUNTNAME'}
function t:DownloadCharacterList() n=n+1 end
local a={mode='BUILD',modes={BUILD={importTab=t,dbFileName='AdvisorLive.xml'}},userPath='',popups={}}
for i=1,3 do now=now+1;f['advisor-game.txt']=now;tick(a) end
assert(n==0 and f['advisor-status.txt']:find('No character'))
""")

    @unittest.skipUnless(QUESTS, 'Path of Building is not installed under .advisor')
    def test_quest_rewards_from_hidden_passives(self):
        lua=LuaRuntime()
        g=lua.globals()
        g.data=lua.table(questRewards=lua.execute(QUESTS.read_text(encoding='utf8')))
        g.tick=load(lua)
        lua.execute("""
        local passives={hashes={2394,34570,46213,17386,22820,61559,61963,55625},
          skill_overrides={['22820']={stats={'+1 [Charm] Slot','30% increased [Charm] Charges gained'}},
            ['61559']={stats={'+5% to [Resistances|Cold Resistance]'}},
            ['61963']={stats={'30% increased [Armour], [Evasion] and [EnergyShield|Energy Shield]'}}}}
        local char={name='Mithrilborne',skills={},equipment={},passives=passives}
        local input={}
        input['questAct 3Azak BogIgnagduk']=true            -- the game says no: cleared
        input['questInterlude 2QimahSeven Pillars']='+5 to all Attributes'  -- not in the table: kept
        input['questAct 2Valley of the TitansMedallion']='None'
        local built=0
        local c={input=input,BuildModList=function() built=built+1 end,UpdateControls=function()end}
        local t={}
        function t:ImportPassiveTreeAndJewels()  -- PoB's own import clears everything
          for k in pairs(input) do input[k]=(type(input[k])=='string') and 'None' or false end
        end
        function t:ImportItemsAndSkills() end
        tick.import({importTab=t,configTab=c},char)
        assert(input['questAct 1ClearfellBeira']==true)
        assert(input['questAct 1FreythornKing In The Mists']==true)
        assert(input['questAct 1Ogham ManorCandlemass']==true)
        assert(input['questAct 2Spires of DesharSisters of Garukhan Shrine']==false)
        assert(input['questAct 3Azak BogIgnagduk']==false)
        assert(input['questInterlude 2QimahSeven Pillars']=='+5 to all Attributes')
        assert(input['questInterlude 3Kriar VillageLythara']==true)
        assert(input['questAct 4Eye of HinekoraSilent Hall']==false)
        assert(input["questAct 4Halls Of The DeadTasalio's Test"]=='+5% to Cold Resistance')
        assert(input['questAct 4Eye of HinekoraTribal Medicine']:find('Armour, Evasion'))
        assert(input['questAct 2Valley of the TitansMedallion']:find('Charm Charges Gained'),input['questAct 2Valley of the TitansMedallion'])
        assert(input['questAct 3Venom CryptsVenom Draught']=='None')
        assert(built==1)
        """)

HOOKED = 'local AdvisorSync'

SETTINGS = ('<?xml version="1.0" encoding="UTF-8"?>\n<PathOfBuilding2><Misc theme="dark"/>'
            '<Accounts lastAccountName="RF#1" lastRealm="poe2" lastToken="old" lastRefreshToken="r1" tokenExpiry="1000"/>'
            '</PathOfBuilding2>')

class Reply(io.BytesIO):
    def __enter__(self): return self
    def __exit__(self, *a): self.close()

class Opener:
    """Stands in for urlopen: records each request and answers from a list."""
    def __init__(self, *answers):
        self.answers, self.seen = list(answers), []
    def __call__(self, req, timeout=None):
        self.seen.append(req)
        answer = self.answers.pop(0)
        if isinstance(answer, int):
            raise urllib.error.HTTPError(req.full_url, answer, 'no', {'Retry-After': '30'}, None)
        return Reply(json.dumps(answer).encode())

class HeadlessTests(unittest.TestCase):
    def settings(self):
        folder = Path(tempfile.mkdtemp())
        path = folder/'Settings.xml'
        path.write_text(SETTINGS, encoding='utf-8')
        return path

    def test_valid_token_is_not_refreshed(self):
        login = headless_sync.load_login(self.settings())
        self.assertEqual(login, dict(token='old', refresh='r1', expiry=1000))
        opener = Opener()
        self.assertEqual(headless_sync.fresh(login, now=600, opener=opener), (login, False))
        self.assertEqual(opener.seen, [])

    def test_expired_token_is_refreshed_and_saved_for_pob(self):
        path = self.settings()
        opener = Opener(dict(access_token='new', refresh_token='r2', expires_in=36000))
        login, changed = headless_sync.fresh(headless_sync.load_login(path), now=900, opener=opener)
        self.assertTrue(changed)
        self.assertEqual(login, dict(token='new', refresh='r2', expiry=36900))
        sent = opener.seen[0]
        self.assertEqual(sent.full_url, headless_sync.TOKEN_URL)
        self.assertIn(b'grant_type=refresh_token', sent.data)
        self.assertIn(b'refresh_token=r1', sent.data)
        headless_sync.save_login(login, path)
        self.assertEqual(headless_sync.load_login(path), login)
        text = path.read_text(encoding='utf-8')
        self.assertIn('theme="dark"', text)
        self.assertIn('lastAccountName="RF#1"', text)

    def test_refused_login_asks_to_log_in_again(self):
        login = dict(token='', refresh='r1', expiry=0)
        with self.assertRaisesRegex(headless_sync.SyncError, 'Log in again'):
            headless_sync.fresh(login, now=0, opener=Opener(400))

    def test_missing_login_says_how_to_add_one(self):
        path = self.settings()
        path.write_text('<PathOfBuilding2><Accounts/></PathOfBuilding2>', encoding='utf-8')
        with self.assertRaisesRegex(headless_sync.SyncError, 'Authorize'):
            headless_sync.load_login(path)

    def test_download_sends_token_and_checks_the_name(self):
        login = dict(token='new', refresh='r2', expiry=0)
        opener = Opener(dict(character=dict(name='Mithrilborne')))
        body = headless_sync.download('Mithrilborne', login, opener=opener)
        self.assertEqual(json.loads(body)['character']['name'], 'Mithrilborne')
        self.assertEqual(opener.seen[0].full_url, headless_sync.API+'Mithrilborne')
        self.assertEqual(opener.seen[0].get_header('Authorization'), 'Bearer new')
        with self.assertRaisesRegex(headless_sync.SyncError, 'did not return'):
            headless_sync.download('Mithrilborne', login, opener=Opener(dict(character=dict(name='Other'))))
        with self.assertRaisesRegex(headless_sync.SyncError, 'slow down'):
            headless_sync.download('Mithrilborne', login, opener=Opener(429))

class WatchTests(unittest.TestCase):
    def setUp(self):
        self.saved = {k: getattr(headless_sync, k) for k in ('sync', 'planner_open', 'status')}
        self.playing = live_planner.playing
        self.calls, self.notes = [], []
        headless_sync.sync = lambda locked=False: self.calls.append(locked)
        headless_sync.status = self.notes.append
        headless_sync.planner_open = lambda: False
        live_planner.playing = lambda: True

    def tearDown(self):
        for k, v in self.saved.items():
            setattr(headless_sync, k, v)
        live_planner.playing = self.playing

    def test_refreshes_once_per_interval_while_playing(self):
        due = headless_sync.tick(0, 100)
        self.assertEqual((due, self.calls), (100 + headless_sync.INTERVAL, [True]))
        self.assertEqual(headless_sync.tick(due, 200), due)
        self.assertEqual(headless_sync.tick(due, due), due + headless_sync.INTERVAL)
        self.assertEqual(len(self.calls), 2)

    def test_waits_without_the_game_or_with_pob_open(self):
        live_planner.playing = lambda: False
        self.assertEqual(headless_sync.tick(0, 100), 0)
        live_planner.playing = lambda: True
        headless_sync.planner_open = lambda: True
        self.assertEqual(headless_sync.tick(0, 100), 0)
        self.assertEqual(self.calls, [])
        self.assertIn('Path of Building is open', self.notes[-1])

    def test_a_refused_login_waits_a_full_interval(self):
        def refuse(locked=False):
            raise headless_sync.SyncError('GGG refused the saved login. Log in again in the live planner.')
        headless_sync.sync = refuse
        self.assertEqual(headless_sync.tick(0, 100), 100 + headless_sync.INTERVAL)
        self.assertIn('Log in again', self.notes[-1])

class PatchTests(unittest.TestCase):
    SHAPE = ('function main:Shutdown()\r\nend\r\n\r\nfunction main:OnFrame()\r\n\tself.screenW = 1\r\n'
             '\tself:CallMode("OnFrame", self.inputEvents, self.viewPort)\r\nend\r\n')

    def test_hooks_once_and_keeps_line_endings(self):
        out=live_planner.patch_main(self.SHAPE)
        self.assertEqual(out.count(HOOKED),1)
        self.assertEqual(out.count('\r\n'),out.count('\n'))
        self.assertLess(out.index(HOOKED),out.index('function main:OnFrame'))
        self.assertLess(out.index('CallMode("OnFrame"'),out.index('if AdvisorSync then AdvisorSync(self) end'))
        self.assertEqual(live_planner.patch_main(out),out)

    def test_refuses_an_unknown_shape(self):
        with self.assertRaises(ValueError):
            live_planner.patch_main('function main:OnFrame()\nend\n')

    def test_install_copies_extension_and_backs_up(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            planner=Path(tmp)
            (planner/'Modules').mkdir()
            (planner/'Modules/Main.lua').write_bytes(self.SHAPE.encode())
            live_planner.install(planner)
            live_planner.install(planner)
            self.assertEqual((planner/'AdvisorSync.lua').read_bytes(),EXTENSION.read_bytes())
            self.assertEqual((planner/'Modules/Main.lua.original').read_bytes(),self.SHAPE.encode())
            self.assertEqual((planner/'Modules/Main.lua').read_text().count(HOOKED),1)

    @unittest.skipUnless(UPSTREAM.exists(), 'Headless PoB is not installed under .advisor')
    def test_upstream_main_still_matches(self):
        self.assertIn(HOOKED,live_planner.patch_main(UPSTREAM.read_bytes().decode('utf-8')))

if __name__=='__main__':
    unittest.main()
