-- Keep one Path of Building session alive and score many passive trees in it.
-- engine.py loads this once with a save, then calls SCORE with a tree as often as it likes.
local xml, root = ...
package.path='../runtime/lua/?.lua;../runtime/lua/?/init.lua;./?.lua'
package.cpath='../runtime/?.dll'
arg={}
io.read=function() end
print=function() end
dofile('HeadlessWrapper.lua')
-- The same gap compare.lua fills: PoB 0.26.0 ships the new sword skills with blank flags.
-- Area is filled in too. RF's Charged Slash tooltip showed Attack Area Damage does reach it.
for _,effect in pairs(data.skills) do
  if effect.skillTypes and effect.skillTypes[SkillType.Melee] and effect.skillTypes[SkillType.Attack] and effect.statSets then
    local blank=true
    for _,set in ipairs(effect.statSets) do blank=blank and not next(set.baseFlags or {}) end
    if blank then
      for _,set in ipairs(effect.statSets) do
        local shot,area=false,false
        for _,s in ipairs(set.constantStats or {}) do shot=shot or s[1]=='base_number_of_projectiles' end
        for _,s in ipairs(set.stats or {}) do area=area or s=='is_area_damage' end
        if not shot then set.baseFlags={melee=true,area=area or nil} end
      end
    end
  end
end
-- Lines PoB can't score, or scores wrongly, swapped for what they are worth on average in RF's fight. Hand estimates:
local STANDIN={
  -- PoB credits this on every hit. This build crits about 6% of the time.
  {'Magnitude of Bleeding you inflict with Critical Hits',{}},
  -- PoB drops it. War Banner stands about 60% of a fight (10 seconds, refilled by about 10 hits on a boss).
  {'Banners also grant %+25%% to all Elemental Resistances',{'+15% to all Elemental Resistances'}},
  -- A buff worth 30% armour and bleeding 10% faster for 8 seconds (poe2db), after each parry: about 60% of a fight.
  {'Gain Champion of Theopolis for 8 seconds',{'18% increased Armour','Bleeding you inflict deals Damage 6% faster'}},
}
local function honest(tree,nodes)
  for _,n in pairs(nodes) do
    local lines,changed={},false
    for _,line in ipairs(n.sd or {}) do
      local swap
      for _,s in ipairs(STANDIN) do if line:match(s[1]) then swap=s[2] end end
      changed=changed or swap~=nil
      for _,l in ipairs(swap or {line}) do lines[#lines+1]=l end
    end
    if changed then n.sd=lines tree:ProcessStats(n) end
  end
end
local json=require('dkjson')
local M=dofile(root..'/sequence.lua')
local healing=dofile(root..'/healing.lua')
loadBuildFromXML(xml,'Plan search')
runCallback('OnFrame')
honest(build.spec.tree,build.spec.tree.nodes)
honest(build.spec.tree,build.spec.nodes)
-- An empty jewel socket scores nothing, so the search walked past them. Give each one a middling Ruby (coach/endgame-plan.md, Jewels).
local RUBY={'10% increased Attack Damage','15% increased Critical Damage Bonus','10% increased Magnitude of Bleeding you inflict'}
for _,nodes in ipairs({build.spec.tree.nodes,build.spec.nodes}) do
  for id,n in pairs(nodes) do
    if n.type=='Socket' and not n.ascendancyName and (build.spec.jewels[id] or 0)==0 then n.sd={unpack(RUBY)} build.spec.tree:ProcessStats(n) end
  end
end
local groups=build.skillsTab.socketGroupList
local config=build.configTab
local input=config.configSets[config.activeConfigSetId].input
-- PoB rates a bleed as the strongest of every hit that lands while it runs: about 22, so nearly always a critical hit.
-- The big bleed comes from one Sword Slash after a parry, one hit from each sword. sequence.lua decides how often it is renewed.
input.multiplierBleedsOnEnemy=2
config:BuildModList()

local function find(id)
  for i,g in ipairs(groups) do
    local gem=g.gemList[1]
    if gem and g.enabled and (gem.skillId==id or gem.gemData and gem.gemData.grantedEffectId==id) then return i end
  end
end
local SS,BB,BC,CS=find('MeleeSwordSwordPlayer'),find('ChannelledBloodiedBladePlayer'),find('BladeConduitPlayer'),find('ChargedSlashPlayer')
assert(SS and BB and BC and CS,'The save is missing a core skill')

local ATTR={Str=1,Dex=2,Int=3}
local function plant(tree,attrs)
  local spec=build.spec
  local list,modes={}, {}
  for _,p in ipairs(tree) do
    list[#list+1]=p[1]
    if p[2]~=0 then modes[p[1]]=p[2] end
  end
  for id,which in pairs(attrs or {}) do spec:SwitchAttributeNode(tonumber(id),ATTR[which]) end
  spec:ImportFromNodeList(nil,spec.curClassId,spec.curAscendClassId,0,list,modes,spec.hashOverrides or {},{})
end

-- PoB only doubles two-weapon skills that also carry a dual wield damage penalty.
local both,effects={}, {}
for _,gi in ipairs({SS,BB,BC,CS}) do
  build.mainSocketGroup=gi
  build.buildFlag=true
  runCallback('OnFrame')
  local skill=groups[gi].displaySkillList[groups[gi].mainActiveSkill or 1]
  local effect,src=skill.activeEffect.grantedEffect,skill.activeEffect.srcInstance
  src.statSet=src.statSet or {}
  effects[gi],both[gi]={effect=effect,src=src},{}
  for n,s in ipairs(effect.statSets) do
    local hits,known=false,false
    for _,x in ipairs(s.stats or {}) do hits=hits or x=='display_skill_hits_with_both_weapons_when_dual_wielding' end
    for _,x in ipairs(s.constantStats or {}) do known=known or x[1]=='active_skill_damage_+%_final_while_dual_wielding' end
    both[gi][n]=hits and not known
  end
end
local calc
local function open(gi,set)
  for i,g in ipairs(groups) do
    if i==SS or i==BB or i==BC or i==CS then g.set1,g.set2,g.set3=set==1,set==2,set==3 end
  end
  build.itemsTab.activeItemSet.weaponSet=set
  build.mainSocketGroup=gi
  return effects[gi].effect,effects[gi].src
end

-- Every part of one skill as sequence.lua wants it. Stance parts are measured Readied.
local free
local adding,removing -- passives to count on top of the planted tree (connected or not), or to leave out
-- wanted lists the parts to measure. The first one also gives the character's own stats if stats is true.
local function measure(gi,set,wanted,stats)
  local effect,src=open(gi,set)
  local k={id=effect.id,name=effect.name,cost=0,cooldown=0,parts={},rage=0,dual=true}
  for i,n in ipairs(wanted) do
    src.statSet[effect.id]=n
    local cond={'UsedSkillFromReadyStanceRecently'}
    if (M.stanceParts[effect.id] or {})[n] then cond[2]='Readied' end
    -- RF walks during Bloodied Blade and Charged Slash (2026-12-30). Sword Slash attacks in place, so it doesn't count.
    if gi==BB or gi==CS then cond[#cond+1]='Moving' end
    local o=calc({conditions=cond,addNodes=adding,removeNodes=removing},false,nil,not (stats and i==1))
    local speed=o.Speed or 0
    local part={hit=speed>0 and (o.TotalDPS or 0)/speed*(both[gi][n] and 2 or 1) or 0,time=speed>0 and 1/speed or 0,
      bleed=o.BleedDPS or 0,bleedTime=o.BleedDuration or 0,shock=math.min(1,(o.ShockChance or 0)/100),
      area=o.AreaOfEffectMod or 1,chain=o.ChainMax or 0,projectiles=o.ProjectileCount or 0}
    if i==1 then
      k.cost,k.cooldown=o.ManaCost or 0,o.Cooldown or 0
      k.out=o
    end
    if k.cooldown>0 then part.time=free or .5 end
    k.parts[n]=part
  end
  src.statSet[effect.id]=1
  if gi==SS and set==1 then free=k.parts[1].time end
  return k
end

-- The same blend whatif.py uses: the biggest hit of each type RF can take, and the overall hit pool.
local function tough(o)
  local sum,n=0,0
  for _,t in ipairs({'Physical','Fire','Cold','Lightning'}) do
    local v=o[t..'MaximumHitTaken']
    if v and v>0 and v<math.huge then sum=sum+math.log(v) n=n+1 end
  end
  return math.exp((sum/n+math.log(o.TotalEHP))/2)
end
local KEEP={'Life','Mana','Armour','Evasion','EnergyShield','FireResist','ColdResist','LightningResist','ChaosResist','TotalEHP',
  'PhysicalMaximumHitTaken','FireMaximumHitTaken','ColdMaximumHitTaken','LightningMaximumHitTaken','ChaosMaximumHitTaken',
  'LifeRegenRecovery','LifeLeechRate','LifeLeechGainRate','ManaRegenRecovery','ManaUnreserved','Str','Dex','Int','ReqStr','ReqDex','ReqInt','SpiritUnreserved','MovementSpeedMod',
  'EffectiveBlockChance','DeflectionRating','DeflectChance','EvadeChance','PhysicalDamageReduction','StunThreshold'}
local function stats(o) local r={} for _,k in ipairs(KEEP) do local v=o[k] if type(v)=='number' and v<math.huge then r[k]=v end end return r end

local fx
local function states()
  open(SS,1)
  local function state(key,value)
    local before=calc({conditions={}},false).TotalDPS
    local old=input[key]
    input[key]=value
    config:BuildModList()
    local after=calc({conditions={}},false).TotalDPS
    input[key]=old
    config:BuildModList()
    return after/before
  end
  fx={intimidated=state('conditionEnemyIntimidated',true),shocked=state('conditionEnemyShocked',true),rage=1}
end

-- Packs: normal enemies, with kills in the last few seconds. Bosses: neither. Extra settings come from the caller.
local PACK={enemyIsBoss='None',conditionKilledRecently=true,multiplierKilledRecently=10}
local function settings(pack,extra)
  local old={}
  for _,set in ipairs({pack and PACK or {},extra or {}}) do
    for k,v in pairs(set) do if old[k]==nil then old[k]={input[k]} end input[k]=v end
  end
  config:BuildModList()
  return function() for k,v in pairs(old) do input[k]=v[1] end config:BuildModList() end
end
local function settle(q)
  plant(q.tree,q.attrs)
  open(SS,1)
  build.buildFlag=true
  runCallback('OnFrame')
  calc=build.calcsTab:GetMiscCalculator(build)
end
local function run(q)
  if q.toughOnly then
    local undo=settings(false,q.set)
    local a,b=measure(SS,1,{1},true),measure(CS,2,{2},true)
    undo()
    return json.encode({tough1=tough(a.out),tough2=tough(b.out),set1=stats(a.out),set2=stats(b.out)})
  end
  local r={}
  if not q.only or q.only==1 then
    local undo=settings(false,q.set)
    if not fx then states() end
    free=nil
    local kit={skills={measure(SS,1,{1,2,3},true),measure(BB,1,{1,2}),measure(BC,1,{1})},free=1,delay=.15,rage=0,parry={duration=2,more=50}}
    local o=kit.skills[1].out
    -- Mana is a gear and flask question, so it is reported and never limits the score.
    kit.mana,kit.regen=1e9,0
    r.manaCost=kit.skills[2].cost
    for _,k in ipairs(kit.skills) do for _,p in ipairs(k.parts) do p.fx=fx end end
    -- RF's own order: Blade Conduit is already down, so the fight starts on the parry.
    -- One fixed length would reward whatever finishes just in time, so average fights of 12 to 24 seconds.
    local plan,f={opener={2,1},loop={2,1,3}}
    local sum,n=0,0
    for window=12,24 do f=M.simulate(kit,plan,window,{parried=true}) sum=sum+f.total/window n=n+1 end
    -- That is one parry at the start. RF parries again when they can, so half the score is a parry every 7 to 9 seconds.
    local again=0
    for window=7,9 do again=again+M.simulate(kit,plan,window,{parried=true}).total/window/3 end
    r.boss,r.burst=(sum/n+again)/2,M.simulate(kit,plan,6,{parried=true}).total/6
    r.tough1,r.set1=tough(o),stats(o)
    if q.detail then
      r.parts={}
      for i,k in ipairs(kit.skills) do r.parts[i]={name=k.name,cost=k.cost,cooldown=k.cooldown,parts={}} for n,p in ipairs(k.parts) do r.parts[i].parts[n]={hit=p.hit,time=p.time,bleed=p.bleed,bleedTime=p.bleedTime,area=p.area} end end
      r.uses=f.uses r.bleed=f.bleed r.fx=fx
    end
    undo()
  end
  if not q.only or q.only==2 then
    local undo=settings(true,q.set)
    local bb,cs=measure(BB,2,{1}),measure(CS,2,{2,3})
    -- One pack cycle: hold Bloodied Blade for Ready Stance, then Charged Slash. Three spin hits, two already counted.
    local spin,bolt=cs.parts[2],cs.parts[3]
    local time=bb.parts[1].time+spin.time
    r.clearHit=spin.hit*1.5+bolt.hit
    r.clear=(spin.hit*1.5*spin.area^.5+bolt.hit)/time
    r.area,r.chain=spin.area,bolt.chain
    if q.detail then r.clearParts={spin=spin.hit*1.5,bolt=bolt.hit,time=time,projectiles=bolt.projectiles} end
    undo()
    -- Judge toughness against the same boss in both sets. Small pack hits flatter armour, and they aren't what kills RF.
    undo=settings(false,q.set)
    cs=measure(CS,2,{2},true)
    r.tough2,r.set2=tough(cs.out),stats(cs.out)
    undo()
  end
  return json.encode(r)
end
-- Each candidate alone on top of one tree, as if it were global: {{node,node...},...}. Returns a line per candidate.
VALUES=function(text)
  local q=json.decode(text)
  local ok,out=pcall(function()
    settle(q)
    local rows={}
    for i,list in ipairs(q.tries) do
      adding,removing={}, {}
      -- A negative id means: the same tree without that node.
      for _,id in ipairs(list) do
        local n=build.spec.nodes[math.abs(id)]
        if id<0 then removing[n]=true else n.allocMode=n.allocMode or 0 adding[n]=true end
      end
      if not next(adding) then adding=nil end
      if not next(removing) then removing=nil end
      rows[i]=run(q)
      adding,removing=nil,nil
      if i%40==0 then collectgarbage() end -- each worker would otherwise grow past a gigabyte
    end
    return '['..table.concat(rows,',')..']'
  end)
  adding,removing=nil,nil
  return ok and out or json.encode({error=tostring(out)})
end
SCORE=function(text)
  local q=json.decode(text)
  local ok,out=pcall(function() settle(q) return run(q) end)
  return ok and out or json.encode({error=tostring(out)})
end
-- What the passives say, with this class's own names and text.
NODES=function()
  local out={}
  for id,n in pairs(build.spec.nodes) do
    if type(id)=='number' and not n.ascendancyName and n.type~='ClassStart' then
      out[#out+1]={id=id,name=n.dn or n.name,type=n.type,stats=n.sd,attr=n.isAttribute or nil}
    end
  end
  return json.encode(out)
end
-- The next support for each skill RF owns: added in a new socket, or swapped for one already there. unlock.py ranks the rows.
-- Left out: supports whose catch the fight can't see (a cooldown, moving first, burning flask charges, needing a full flask).
local CATCH={'^Hourglass','^Ambrosia','^Overabundance','^Deliberation','^Perfection','^Expanse','^Hit and Run','^Concoct'}
local NEVER={BladeConduitPlayer={['Elemental Focus']=true}} -- it is the Shock source
-- Skills outside the boss loop and the pack cycle, and the part that does the damage. 0 means it deals none itself.
local EXTRA={HeraldOfBloodPlayer=2,HeraldOfThunderPlayer=2,RendingDashPlayer=1,WeaponmasterBloodLossReservationPlayer=0}
-- RF: the herald mostly hits enemies out at range (2026-12-23), and so do Charged Slash's bolts. 3.5 metres, where Close Combat adds nothing.
local FAR={enemyDistance=35}
local TRIES=4 -- how many of the best supports to try in place of each one already there
SUPPORTS=function(text)
  local q=json.decode(text)
  local ok,out=pcall(function()
    settle(q)
    local undo=settings(false,q.set) states() undo()
    local list,unscored,seen,spent={}, {}, {}, {0,0,0}
    for gi,g in ipairs(groups) do
      local gem=g.gemList[1]
      local effect=gem and g.enabled and gem.gemData and gem.gemData.grantedEffect
      if effect and not effect.support then
        for n=2,#g.gemList do
          local d=g.gemList[n].gemData
          local c=d and d.grantedEffect.support and d.grantedEffect.color
          if spent[c] then spent[c]=spent[c]+5 end
        end
        local main=gi==SS or gi==BB or gi==BC or gi==CS
        if not seen[effect.id] and (main or EXTRA[effect.id]) then
          open(SS,1) build.mainSocketGroup=gi build.buildFlag=true runCallback('OnFrame')
          local skill=g.displaySkillList[g.mainActiveSkill or 1]
          list[#list+1]={gi=gi,id=effect.id,name=gem.gemData.name,main=main,skill=skill,src=skill.activeEffect.srcInstance}
        elseif not seen[effect.id] and #g.gemList>1 then unscored[#unscored+1]=gem.gemData.name end
        seen[effect.id]=true
      end
    end
    open(SS,1) build.buildFlag=true runCallback('OnFrame')
    calc=build.calcsTab:GetMiscCalculator(build)
    -- Everything one skill can change. Without a skill, measure it all. The rest is copied from was.
    local function judge(s,was)
      local r={pack={},cost={}}
      local function fresh(gi) return not s or s.gi==gi end
      local undo=settings(false,q.set)
      r.kit={skills={},free=1,delay=.15,rage=0,parry={duration=2,more=50},mana=1e9,regen=0}
      for i,k in ipairs({{SS,{1,2,3}},{BB,{1,2}},{BC,{1}}}) do
        r.kit.skills[i]=fresh(k[1]) and measure(k[1],1,k[2]) or was.kit.skills[i]
        for _,p in ipairs(r.kit.skills[i].parts) do p.fx=fx end
        r.cost[k[1]]=r.kit.skills[i].cost
      end
      if not s or s.main then
        -- The same boss score as run: long fights with one parry, and a parry every 7 to 9 seconds.
        local plan,sum,again={opener={2,1},loop={2,1,3}},0,0
        for window=12,24 do sum=sum+M.simulate(r.kit,plan,window,{parried=true}).total/window/13 end
        for window=7,9 do again=again+M.simulate(r.kit,plan,window,{parried=true}).total/window/3 end
        r.boss=(sum+again)/2
      else r.boss=was.boss end
      open(SS,1)
      local o=calc({conditions={}},false)
      r.regen,r.life,r.spirit=healing(o),o.Life,o.SpiritUnreserved or 0
      r.need={o.ReqStr or 0,o.ReqDex or 0,o.ReqInt or 0}
      r.have={o.Str or 0,o.Dex or 0,o.Int or 0}
      undo()
      -- One pack: Rending Dash, Blade Conduit, Bloodied Blade, a Charged Slash cycle and one of each herald's hits all land once on a monster.
      undo=settings(true,q.set)
      if fresh(BC) then r.pack[BC]=measure(BC,2,{1}).parts[1].hit else r.pack[BC]=was.pack[BC] end
      if fresh(CS) then
        local k=measure(CS,2,{2})
        local near=settings(true,FAR)
        r.pack[CS],r.cost[CS]=k.parts[2].hit*1.5*k.parts[2].area^.5+measure(CS,2,{3}).parts[3].hit,k.cost
        near()
      else r.pack[CS],r.cost[CS]=was.pack[CS],was.cost[CS] end
      -- Two slashes, and RF uses it once per Charged Slash.
      if fresh(BB) then r.pack[BB]=measure(BB,2,{1}).parts[1].hit*2 else r.pack[BB]=was.pack[BB] end
      for _,x in ipairs(list) do if (EXTRA[x.id] or 0)>0 then
        if fresh(x.gi) then
          open(SS,1) build.mainSocketGroup=x.gi
          x.src.statSet=x.src.statSet or {}
          x.src.statSet[x.id]=EXTRA[x.id]
          local near=settings(true,x.id=='HeraldOfThunderPlayer' and FAR)
          local h=calc({conditions={}},false)
          near()
          x.src.statSet[x.id]=1
          r.pack[x.gi],r.cost[x.gi]=(h.AverageDamage or 0)*(h.AreaOfEffectMod or 1)^.5,h.ManaCost or 0
        else r.pack[x.gi],r.cost[x.gi]=was.pack[x.gi],was.cost[x.gi] end
      end end
      undo()
      r.clear=0
      for _,v in pairs(r.pack) do r.clear=r.clear+v end
      return r
    end
    local base=judge()
    -- Score a skill with this exact list of gems, then put its own back.
    local function with(s,gems)
      local own=groups[s.gi].gemList
      groups[s.gi].gemList=gems
      local fine,r=pcall(judge,s,base)
      groups[s.gi].gemList=own
      if not fine then return end
      return {boss=r.boss/base.boss-1,pack=r.clear/base.clear-1,regen=r.regen-base.regen,spirit=r.spirit,mana=r.cost[s.gi],manaWas=base.cost[s.gi]}
    end
    local function changed(own,n,g) -- socket n becomes g, or closes when g is nil
      local l={}
      for i,x in ipairs(own) do if i~=n then l[#l+1]=x elseif g then l[#l+1]=g end end
      if g and n>#own then l[#l+1]=g end
      return l
    end
    local function about(v,g,old)
      local e=g.grantedEffect
      v.name,v.tier,v.text,v.need=g.name,g.Tier,e.description,{unpack(base.need)}
      if spent[e.color] then
        local c=old and old.gemData.grantedEffect.color==e.color and 0 or 5
        v.need[e.color]=math.max(v.need[e.color],spent[e.color]+c)
      end
      return v
    end
    local level,rows=build.characterLevel,{}
    for _,s in ipairs(list) do
      local own=groups[s.gi].gemList
      local entry={name=s.name,weapon=s.gi==SS or nil,supports={},add={},swap={}}
      local taken={}
      for n=2,#own do entry.supports[n-1]=own[n].gemData.name taken[own[n].gemData.gemFamily or own[n].gemData.name]=n end
      local better,healing={},{}
      for _,g in pairs(data.gems) do
        local e=g.grantedEffect
        local fits=e.support and not e.fromItem and not e.fromTree and not e.hidden and not e.legacy and not e.isLineage and (g.Tier or 0)>=1
          and ((e.levels[1] or {}).levelRequirement or 0)<=level and not (NEVER[s.id] or {})[g.name]
        for _,c in ipairs(CATCH) do fits=fits and not g.name:match(c) end
        if fits and calcLib.canGrantedEffectSupportActiveSkill(e,s.skill) then
          local gem={gemData=g,gemId=g.id,nameSpec=g.name,skillId=g.grantedEffectId,level=build.skillsTab:ProcessGemLevel(g),quality=0,count=1,enabled=true,enableGlobal1=true,enableGlobal2=true}
          local n=taken[g.gemFamily or g.name]
          if not n then
            local v=with(s,changed(own,#own+1,gem))
            if v then entry.add[#entry.add+1]=about(v,g) better[#better+1]={v=v,g=g,gem=gem} if v.regen>0 then healing[#healing+1]={g=g,gem=gem} end end
          elseif own[n].gemData~=g then
            -- Another version of a support already there can only take that socket.
            local v=with(s,changed(own,n,gem))
            if v then about(v,g,own[n]).out=own[n].gemData.name entry.swap[#entry.swap+1]=v end
          end
        end
      end
      if s.main then
        table.sort(better,function(a,b)
          local x,y=a.v.boss+a.v.pack,b.v.boss+b.v.pack
          if x==y then return a.g.name<b.g.name end
          return x>y
        end)
        for n=2,#own do
          -- A support that measures zero does something the engine can't see (Rage I, Volt), so never offer to remove it.
          local without=with(s,changed(own,n))
          if without and without.boss+without.pack<-.003 then
            for i=1,math.min(TRIES,#better) do
              local v=with(s,changed(own,n,better[i].gem))
              if v then about(v,better[i].g,own[n]).out=own[n].gemData.name entry.swap[#entry.swap+1]=v end
            end
          end
        end
      end
      -- A herald's damage supports do little, so healing may be worth more in a socket it already has.
      if not s.main and (EXTRA[s.id] or 0)>0 then
        for n=2,#own do for _,h in ipairs(healing) do
          local v=with(s,changed(own,n,h.gem))
          if v then about(v,h.g,own[n]).out=own[n].gemData.name entry.swap[#entry.swap+1]=v end
        end end
      end
      rows[#rows+1]=entry
    end
    return json.encode({level=level,rows=rows,unscored=unscored,have=base.have,need=base.need,spirit=base.spirit,life=base.life})
  end)
  return ok and out or json.encode({error=tostring(out)})
end
return 'ready'
