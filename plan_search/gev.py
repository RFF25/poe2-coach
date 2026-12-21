import os,sys,json
from lupa.luajit21 import LuaRuntime
os.chdir('/home/user/pob/src')
lua=LuaRuntime(unpack_returned_tuples=True)
lua.execute(open('/home/user/sim/shim.lua').read())
lua.execute('''
local rawload=loadstring
function loadfile(p) local h=io.open(p,'rb'); if not h then return nil,'cannot open '..p end; local c=h:read('*a'); h:close(); c=c:gsub('^#[^\\n]*','--'); return rawload(c,'@'..p) end
function dofile(p) local fn=assert(loadfile(p)); return fn() end
package.path='../runtime/lua/?.lua;../runtime/lua/?/init.lua;./?.lua'
arg={} io.read=function() end print=function() end
dofile('HeadlessWrapper.lua')
''')
_load=lua.execute('return function(xml) loadBuildFromXML(xml,"x"); runCallback("OnFrame"); return #build.skillsTab.socketGroupList end')
_set=lua.execute('''
return function(gi, ids, vars, levels, quals, ws)
  local st=build.skillsTab
  local g=st.socketGroupList[gi]
  local keep = g.gemList[1]
  if g.source then keep=g.gemList[1] end
  local new={g.gemList[1]}
  if levels[1]>0 then g.gemList[1].level=levels[1]; g.gemList[1].quality=quals[1] end
  for i=1,#ids do
    local gi2={}
    local pv=build.data.gemsByGameId[ids[i]]
    local gd = pv and (pv[vars[i]] or select(2,next(pv)))
    if gd then
      gi2.gemId=gd.id; gi2.skillId=gd.grantedEffectId; gi2.nameSpec=gd.nameSpec or gd.name
      gi2.level=levels[i]; gi2.quality=quals[i]; gi2.enabled=true; gi2.enableGlobal1=true; gi2.enableGlobal2=true; gi2.count=1
      gi2.statSet={index=1}; gi2.statSetCalcs={index=1}
      new[#new+1]=gi2
    end
  end
  g.gemList=new
  st:ProcessSocketGroup(g)
  return #new
end''')
_m=lua.execute('''
return function(gi, ws)
  local g=build.skillsTab.socketGroupList[gi]
  local saved={g.set1,g.set2,g.set3}
  g.set1=(ws==1); g.set2=(ws==2); g.set3=(ws==3)
  build.itemsTab.activeItemSet.weaponSet=ws
  build.mainSocketGroup=gi
  build.buildFlag=true; runCallback('OnFrame')
  local o=build.calcsTab.mainOutput
  g.set1,g.set2,g.set3=saved[1],saved[2],saved[3]
  return string.format('{"dps":%.1f,"hit":%.1f,"bleed":%.1f,"avg":%.1f,"aps":%.3f,"str":%d,"dex":%d,"int":%d,"reqstr":%d,"reqdex":%d,"reqint":%d,"mana":%.1f}',o.CombinedDPS or 0,o.TotalDPS or 0,o.BleedDPS or 0,o.AverageHit or 0,o.Speed or 0,o.Str or 0,o.Dex or 0,o.Int or 0,o.ReqStr or 0,o.ReqDex or 0,o.ReqInt or 0,o.ManaCost or 0)
end''')
def load(path): return _load(open(path).read())
G=json.load(open('/home/user/full/gems.json'))
def setgems(gi, supports, level=20, quality=20, ws=1):
    t=lua.table_from
    ids=[G[n]['gemId'] for n in supports]; var=[G[n]['variantId'] for n in supports]
    lv=[level]+[1]*len(supports); q=[quality]+[0]*len(supports)
    return _set(gi,t(ids),t(var),t(lv),t(q),ws)
def measure(gi,ws): return json.loads(_m(gi,ws))
