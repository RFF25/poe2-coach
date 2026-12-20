from pathlib import Path
import sys
sys.path.insert(0,'.advisor/python')
from lupa.luajit21 import LuaRuntime
from live_planner import PLANNER

lua=LuaRuntime()
lua.execute("data={questRewards={}}")
tick=lua.execute((PLANNER/'AdvisorSync.lua').read_text())
lua.globals().tick=tick
lua.execute("""
local f,now,n,trees,items={},10000,0,0,0
os.time=function()return now end
os.rename=function(a,b) f[b]=f[a];return true end
io.open=function(path,mode)
  return {read=function()return f[path] end,write=function(_,v) f[path]=v;return true end,close=function()return true end}
end
local char={name='Mithrilborne',skills={},equipment={},passives={}}
local t={charImportMode='GETACCOUNTNAME',controls={charSelect={list={{char=char}},selIndex=1}}}
function t:DownloadCharacterList() n=n+1;self.charImportMode='SELECTCHAR' end
function t:DownloadCharacter(cb) cb(char) end
function t:ImportPassiveTreeAndJewels() trees=trees+1 end
function t:ImportItemsAndSkills() items=items+1 end
local b={importTab=t,dbFileName='AdvisorLive.xml',ResetModFlags=function()end,SaveDB=function()return 'xml' end,configTab={input={}}}
local a={mode='BUILD',modes={BUILD=b},userPath='',popups={}}
local function frame(seconds,live)
  now=now+seconds
  f['advisor-game.txt']=live and now or 0
  tick(a)
end
frame(1,false);assert(n==0)
b.unsaved=true;frame(1,true);assert(n==0)
b.unsaved=false;frame(1,true);frame(1,true);frame(1,true)
assert(n==1 and trees==1 and items==1 and f['advisor-ready.xml']=='xml')
frame(897,true);assert(n==1)
frame(1,true);assert(n==2)
frame(1,false);assert(trees==1)
frame(900,true);char.name='Other';frame(1,true);assert(trees==1)
""")
print('Timer, game gate, character checks and simulated save passed')

# Quest rewards: PoE2 1.0 sends them as hidden passive hashes (PoB-PoE2 issue #2835).
lua=LuaRuntime()
g=lua.globals()
g.data=lua.table(questRewards=lua.execute((PLANNER/'Data/QuestRewards.lua').read_text(encoding='utf8')))
g.tick=lua.execute((PLANNER/'AdvisorSync.lua').read_text(encoding='utf8'))
lua.execute("""
local f,now={},10000
os.time=function()return now end
os.rename=function(a,b) f[b]=f[a];return true end
io.open=function(path) return {read=function()return f[path] end,write=function(_,v) f[path]=v;return true end,close=function()return true end} end
local passives={hashes={2394,34570,46213,17386,22820},
  skill_overrides={['22820']={stats={'+1 [Charm] Slot','30% increased [Charm] Charges gained'}}}}
local char={name='Mithrilborne',skills={},equipment={},passives=passives}
local input={}
input['questAct 3Azak BogIgnagduk']=true            -- the game says no: cleared
input['questAct 4Eye of HinekoraSilent Hall']=true  -- not in the table: kept
input['questAct 2Valley of the TitansMedallion']='None'
local built=0
local c={input=input,BuildModList=function() built=built+1 end,UpdateControls=function()end}
local t={charImportMode='GETACCOUNTNAME',controls={charSelect={list={{char=char}},selIndex=1}}}
function t:DownloadCharacterList() self.charImportMode='SELECTCHAR' end
function t:DownloadCharacter(cb) cb(char) end
function t:ImportPassiveTreeAndJewels()  -- PoB's own import clears everything
  for k in pairs(input) do input[k]=(type(input[k])=='string') and 'None' or false end
end
function t:ImportItemsAndSkills() end
local b={importTab=t,dbFileName='AdvisorLive.xml',ResetModFlags=function()end,SaveDB=function()return 'xml' end,configTab=c}
local a={mode='BUILD',modes={BUILD=b},userPath='',popups={}}
for i=1,4 do now=now+1;f['advisor-game.txt']=now;b.buildFlag=false;tick(a) end
assert(f['advisor-ready.xml']=='xml','sync did not finish: '..tostring(f['advisor-status.txt']))
assert(input['questAct 1ClearfellBeira']==true)
assert(input['questAct 1FreythornKing In The Mists']==true)
assert(input['questAct 1Ogham ManorCandlemass']==true)
assert(input['questAct 2Spires of DesharSisters of Garukhan Shrine']==false)
assert(input['questAct 3Azak BogIgnagduk']==false)
assert(input['questAct 4Eye of HinekoraSilent Hall']==true)
assert(input['questAct 2Valley of the TitansMedallion']:find('Charm Charges Gained'),input['questAct 2Valley of the TitansMedallion'])
assert(input['questAct 3Venom CryptsVenom Draught']=='None')
assert(built==1)
""")
print('Quest rewards from hidden passives passed')
