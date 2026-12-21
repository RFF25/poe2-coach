local xml, groupNo, slot = ...
package.path='../runtime/lua/?.lua;../runtime/lua/?/init.lua;./?.lua'
package.cpath='../runtime/?.dll'
arg={}
io.read=function() end
print=function() end
dofile('HeadlessWrapper.lua')
-- PoB 0.26.0 ships the new sword and dagger skills with blank flags, so "Melee Damage" never reached them.
-- Fill in the melee flag in memory. Skills that already carry flags, and projectile parts, stay as they are.
for _,effect in pairs(data.skills) do
  if effect.skillTypes and effect.skillTypes[SkillType.Melee] and effect.skillTypes[SkillType.Attack] and effect.statSets then
    local blank=true
    for _,set in ipairs(effect.statSets) do blank=blank and not next(set.baseFlags or {}) end
    if blank then
      for _,set in ipairs(effect.statSets) do
        local shot=false
        for _,s in ipairs(set.constantStats or {}) do shot=shot or s[1]=='base_number_of_projectiles' end
        if not shot then set.baseFlags={melee=true} end
      end
    end
  end
end
local json=require('dkjson')
if xml=='' then
  newBuild()
  build.skillsTab:PasteSocketGroup("Fireball 5/0  1\nControlled Destruction 1/0  1")
  build.skillsTab:PasteSocketGroup("Spark 5/0  1")
  runCallback("OnFrame")
  xml=build:SaveDB("Example")
end
loadBuildFromXML(xml,'Advisor snapshot')
runCallback('OnFrame')
-- Echo the enemy PoB really used, so the dashboard never has to assume it.
local config=build.configTab
local input=config.configSets[config.activeConfigSetId].input
local enemy={level=config.enemyLevel,kind=input.enemyIsBoss or 'Pinnacle',penalty=input.resistancePenalty or -60}
if groupNo==-2 then return dofile('../../../survival.lua')(json,enemy) end
local tab=build.skillsTab
local groups, options = tab.socketGroupList, {}
local function chooseGem(gem)
  return gem and gem.gemData and gem.gemData.grantedEffect
end
local chosen
for i,g in ipairs(groups) do
  local active=chooseGem(g.gemList[1])
  if g.enabled and active and not active.support and (not g.source or g.source=="Default Attack") and g.gemList[1].enabled then
    local entry={id=i,name=g.gemList[1].gemData.name,level=g.gemList[1].level,slots={}}
    if g.source=="Default Attack" then entry.name=entry.name.." · Group "..i end
    for j,gem in ipairs(g.gemList) do
      if j>1 and chooseGem(gem) and chooseGem(gem).support then
        table.insert(entry.slots,{id=j,name=gem.gemData.name,enabled=gem.enabled})
      end
    end
    table.insert(options,entry)
    if i==groupNo or (groupNo==0 and i==build.mainSocketGroup) then chosen=entry end
  end
end
chosen=chosen or options[1]
assert(chosen,'No active gem group')
if groupNo==-1 then return dofile('../../../pairs.lua')(options,json,slot,enemy) end
if groupNo==-4 then return dofile('../../../plan.lua')(options,json,1,enemy,dofile('../../../trade.lua')(json,slot,enemy)) end
if groupNo==-3 then return dofile('../../../plan.lua')(options,json,slot,enemy) end
build.mainSocketGroup=chosen.id
build.buildFlag=true
runCallback('OnFrame')
local group=groups[chosen.id]
local skill=group.displaySkillList and group.displaySkillList[group.mainActiveSkill or 1]
assert(skill,'No selected skill')
local function metrics(o)
  return {hit=o.TotalDPS,bleed=o.TotalBleedDPS or o.BleedDPS or 0,total=o.CombinedDPS or 0,
          mana=o.ManaCost,speed=o.Speed,costWarning=o.ManaCostWarning or false}
end
local result={groups=options,group=chosen.id,baseline=metrics(build.calcsTab.mainOutput),rows={},skipped=0,level=build.characterLevel,enemy=enemy}
if slot==0 then slot=chosen.slots[1] and chosen.slots[1].id or #group.gemList+1 end
assert(slot>1 and slot<=#group.gemList+1,'Invalid support position')
local original=group.gemList[slot]
assert(not original or (chooseGem(original) and chooseGem(original).support),'Invalid support slot')
result.slot=slot
result.add=#group.gemList+1
result.current=original and original.gemData.name or 'Empty slot'
local blocked={}
for i,gem in ipairs(group.gemList) do
  if i~=slot and gem.gemData then blocked[gem.gemData.gemFamily or gem.gemData.name]=true end
end
local calculate=build.calcsTab:GetMiscCalculator(build)
for id,g in pairs(data.gems) do
  local effect=g.grantedEffect
  if effect.support and not effect.fromItem and not effect.fromTree and not effect.legacy and not effect.isLineage
    and not blocked[g.gemFamily or g.name] and g.name~=result.current and calcLib.canGrantedEffectSupportActiveSkill(effect,skill) then
    local gem={gemData=g,gemId=g.id,nameSpec=g.name,skillId=g.grantedEffectId,level=tab:ProcessGemLevel(g),
      quality=0,count=1,enabled=true,enableGlobal1=true,enableGlobal2=true}
    group.gemList[slot]=gem
    local ok,out=pcall(calculate,nil,false)
    group.gemList[slot]=original
    if ok and out and out.CombinedDPS then
      local row=metrics(out)
      row.name=g.name
      row.level=gem.level
      row.requirement=effect.levels and effect.levels[1] and effect.levels[1].levelRequirement
      table.insert(result.rows,row)
    else result.skipped=result.skipped+1 end
  end
end
table.sort(result.rows,function(a,b) if a.total==b.total then return a.name<b.name else return a.total>b.total end end)
return json.encode(result)
