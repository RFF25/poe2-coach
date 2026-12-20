return function(options,json,tier,enemy)
 local tab=build.skillsTab
 local groups=tab.socketGroupList
 local function color(g) return g and g.grantedEffect.color or 0 end
 local out=build.calcsTab.mainOutput
 local report={level=build.characterLevel,stats={out.Str,out.Dex,out.Int},groups=options,tier=tier,enemy=enemy}
 local function instance(g)
   return {gemData=g,gemId=g.id,nameSpec=g.name,skillId=g.grantedEffectId,level=tab:ProcessGemLevel(g),quality=0,count=1,enabled=true,enableGlobal1=true,enableGlobal2=true}
 end
 local function scan(row)
   build.mainSocketGroup=row.id
   build.buildFlag=true
   runCallback("OnFrame")
   local group=groups[row.id]
   local list=group.gemList
   local first,second=list[2],list[3]
   local o=build.calcsTab.mainOutput
   row.base=o.CombinedDPS or 0
   row.weapon=build.calcsTab.mainEnv.weaponSet
   row.original={color(first and first.gemData),color(second and second.gemData)}
   row.tested=0
   row.best={}
   local skill=group.displaySkillList and group.displaySkillList[group.mainActiveSkill or 1]
   if not skill or row.base<=0 or not o.TotalDPS or o.TotalDPS<=0 then return end
   local pool,blocked={},{}
   for i=4,#list do local g=list[i].gemData; if g then blocked[g.gemFamily or g.name]=true end end
   for _,g in pairs(data.gems) do
     local e=g.grantedEffect
     if e.support and not e.fromItem and not e.fromTree and not e.hidden and not e.legacy and not e.isLineage
       and g.Tier and g.Tier>=1 and g.Tier<=tier and not blocked[g.gemFamily or g.name]
       and ((e.levels[1] or {}).levelRequirement or 0)<=build.characterLevel
       and calcLib.canGrantedEffectSupportActiveSkill(e,skill) then table.insert(pool,g) end
   end
   table.sort(pool,function(a,b)return a.name<b.name end)
   local calc=build.calcsTab:GetMiscCalculator(build)
   local ranked={}
   for _,g in ipairs(pool) do
     list[2],list[3]=instance(g),nil
     local ok,v=pcall(calc,nil,false)
     list[2],list[3]=first,second
     if ok and v and v.CombinedDPS then
       table.insert(ranked,{g=g,d=v.CombinedDPS})
       local k='single'..color(g)
       if not v.ManaCostWarning and (not row.best[k] or row.best[k].total<v.CombinedDPS) then
         row.best[k]={names={g.name},colors={color(g)},total=v.CombinedDPS,hit=v.TotalDPS,mana=v.ManaCost}
       end
     end
   end
   table.sort(ranked,function(a,b) if a.d==b.d then return a.g.name<b.g.name end return a.d>b.d end)
   pool={}
   local counts={}
   for _,item in ipairs(ranked) do
     local g=item.g
     local k=color(g)
     counts[k]=(counts[k] or 0)+1
     if counts[k]<=4 or (first and first.gemData==g) or (second and second.gemData==g) then table.insert(pool,g) end
   end
   for i,a in ipairs(pool) do
     for j=i+1,#pool do
       local b=pool[j]
       if (a.gemFamily or a.name)~=(b.gemFamily or b.name) then
         list[2],list[3]=instance(a),instance(b)
         local ok,v=pcall(calc,nil,false)
         list[2],list[3]=first,second
         if ok and v and v.CombinedDPS and not v.ManaCostWarning then
           row.tested=row.tested+1
           local k=math.min(color(a),color(b))..'-'..math.max(color(a),color(b))
           if not row.best[k] or row.best[k].total<v.CombinedDPS then
             row.best[k]={names={a.name,b.name},colors={color(a),color(b)},total=v.CombinedDPS,hit=v.TotalDPS,mana=v.ManaCost}
           end
         end
       end
     end
   end
 end
 for _,r in ipairs(options) do local ok,err=pcall(scan,r);if not ok then r.error=tostring(err) end end
 return json.encode(report)
end
