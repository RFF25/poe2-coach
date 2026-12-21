import os,sys,json,time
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
_load=lua.execute('return function(xml) loadBuildFromXML(xml,"x"); runCallback("OnFrame"); return build.spec.curClassId end')
_eval=lua.execute('''
return function(ids, modes, groups, sets)
  local spec=build.spec
  local hl, ws = {}, {}
  for i=1,#ids do hl[#hl+1]=ids[i]; if modes[i]~=0 then ws[ids[i]]=modes[i] end end
  spec:ImportFromNodeList(nil, spec.curClassId, spec.curAscendClassId, 0, hl, ws, spec.hashOverrides or {}, {})
  local res={}
  local groupsList=build.skillsTab.socketGroupList
  for i=1,#groups do
    local g=groupsList[groups[i]]
    local saved={g.set1,g.set2,g.set3}
    g.set1=(sets[i]==1); g.set2=(sets[i]==2); g.set3=(sets[i]==3)
    build.itemsTab.activeItemSet.weaponSet=sets[i]
    build.mainSocketGroup=groups[i]
    build.buildFlag=true; runCallback('OnFrame')
    local o=build.calcsTab.mainOutput
    res[#res+1]=string.format('{"g":%d,"dps":%.1f,"hit":%.1f,"bleed":%.1f,"life":%.0f,"ehp":%.0f,"fire":%.0f,"cold":%.0f,"light":%.0f,"chaos":%.0f,"armour":%.0f,"evasion":%.0f,"str":%.0f,"dex":%.0f,"int":%.0f,"spirit":%.0f,"ms":%.3f,"aps":%.3f}',
      groups[i], o.CombinedDPS or 0, o.TotalDPS or 0, o.BleedDPS or 0, o.Life or 0, o.TotalEHP or 0, o.FireResist or 0, o.ColdResist or 0, o.LightningResist or 0, o.ChaosResist or 0, o.Armour or 0, o.Evasion or 0, o.Str or 0, o.Dex or 0, o.Int or 0, (o.SpiritUnreserved or o.Spirit or 0), o.MovementSpeedMod or 0, o.Speed or 0)
    g.set1,g.set2,g.set3=saved[1],saved[2],saved[3]
  end
  return '['..table.concat(res,',')..']'
end''')
def load(path): return _load(open(path).read())
def evaluate(tree, metrics=((1,1),(10,1),(9,2))):
    ids=list(tree); modes=[tree[i] for i in ids]
    g=[m[0] for m in metrics]; s=[m[1] for m in metrics]
    t=lua.table_from
    return json.loads(_eval(t(ids),t(modes),t(g),t(s)))
