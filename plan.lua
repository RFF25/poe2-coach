-- Judge skills, passives and supports by one number: damage over a 20 second fight that opens with a parry.
-- Path of Building measures every skill part. sequence.lua works out what order to use them in.
return function(options,json,tier,enemy,gear)
  local M=dofile('../../../sequence.lua')
  local WINDOW,BURST,REACH,POINTS=20,6,6,5
  local TIER_LEVEL={[1]=1,[3]=6,[5]=14,[7]=22,[9]=31,[11]=41,[13]=52}
  local tab,spec=build.skillsTab,build.spec
  local groups=tab.socketGroupList
  local level=build.characterLevel
  local config=build.configTab
  local input=config.configSets[config.activeConfigSetId].input
  -- PoB rates a bleed as the strongest of every hit that lands while it runs: about 22, so nearly always a critical hit.
  -- The big bleed comes from one Sword Slash after a parry, one hit from each sword. sequence.lua decides how often it is renewed.
  input.multiplierBleedsOnEnemy=2
  config:BuildModList()
  local calc=build.calcsTab:GetMiscCalculator(build)

  -- The highest gem level this character can use. Path of Building's own default is the endgame maximum.
  local function usable(g)
    local n=1
    for i,l in pairs(g.grantedEffect.levels) do if i<=(g.naturalMaxLevel or 20) and (l.levelRequirement or 0)<=level and i>n then n=i end end
    return n
  end
  local function rageIn(lines)
    local n=0
    for _,line in ipairs(lines or {}) do n=n+(tonumber((line.line or line):match('^Gain (%d+) Rage on Melee Hit$')) or 0) end
    return n
  end
  local function supportRage(group)
    local n=0
    for i=2,#group.gemList do
      local g=group.gemList[i] and group.gemList[i].gemData
      for _,set in ipairs(g and g.grantedEffect.statSets or {}) do
        for _,stat in ipairs(set.constantStats or {}) do if stat[1]=='gain_x_rage_on_melee_hit' then n=n+stat[2] end end
      end
    end
    return n
  end

  -- One saved skill group. Returns nil when it cannot deal damage or be modelled with these weapons.
  local function open(gi)
    build.mainSocketGroup=gi
    build.buildFlag=true
    runCallback('OnFrame')
    local group=groups[gi]
    local skill=group.displaySkillList and group.displaySkillList[group.mainActiveSkill or 1]
    if not skill then return end
    local effect=skill.activeEffect.grantedEffect
    local src=skill.activeEffect.srcInstance
    src.statSet=src.statSet or {}
    -- Path of Building only doubles two-weapon skills that also carry a dual wield damage penalty.
    local both={}
    for n,set in ipairs(effect.statSets) do
      local hits,known=false,false
      for _,s in ipairs(set.stats or {}) do hits=hits or s=='display_skill_hits_with_both_weapons_when_dual_wielding' end
      for _,s in ipairs(set.constantStats or {}) do known=known or s[1]=='active_skill_damage_+%_final_while_dual_wielding' end
      both[n]=hits and not known
    end
    return {both=both,group=gi,id=effect.id,name=group.gemList[1].gemData and group.gemList[1].gemData.name or effect.name,
      src=src,sets=#effect.statSets,cast=not skill.skillTypes[SkillType.Attack] and effect.castTime or nil,level=group.gemList[1].level,gem=group.gemList[1].gemData,set=build.calcsTab.mainEnv.weaponSet,attack=group.source=='Default Attack'}
  end
  -- Measure every part of one skill, optionally with passives added or removed.
  local freeTime
  local fromStance=false -- true once the chosen rotation keeps using stances
  local function measure(h,change)
    build.mainSocketGroup=h.group
    local k={id=h.id,name=h.name,cost=0,cooldown=0,parts={},rage=supportRage(groups[h.group]),fx=h.fx}
    for n=1,h.sets do
      h.src.statSet[h.id]=n
      local with={conditions={}}
      for key,v in pairs(change or {}) do with[key]=v end
      if (M.stanceParts[h.id] or {})[n] then with.conditions[1]='Readied' end
      if fromStance then with.conditions[#with.conditions+1]='UsedSkillFromReadyStanceRecently' end
      local o=calc(with,false)
      local speed=o.Speed or 0
      local part={hit=speed>0 and (o.TotalDPS or 0)/speed*(h.dual and h.both[n] and 2 or 1) or 0,time=speed>0 and 1/speed or 0,
        bleed=o.BleedDPS or 0,bleedTime=o.BleedDuration or 0,shock=math.min(1,(o.ShockChance or 0)/100),fx=h.fx}
      if n==1 then
        k.cost,k.cooldown=o.ManaCost or 0,o.Cooldown or 0
        if k.cost==0 and (o.ManaPerSecondCost or 0)>0 then k.cost,k.costPerSecond=o.ManaPerSecondCost,true end
        k.out=o
      end
      -- With a cooldown, Path of Building reports the cooldown as the use time.
      if k.cooldown>0 then part.time=h.cast or freeTime or .5 end
      k.parts[n]=part
    end
    h.src.statSet[h.id]=1
    k.dual=h.dual
    return k
  end
  local function damage(k) for _,p in ipairs(k.parts) do if p.hit>0 then return true end end return false end

  -- Gather the loadout. The best free basic attack is what "just hold attack" means.
  local held,parry,unused={}, nil, {}
  local free,freeRate
  for _,row in ipairs(options) do
    local h=open(row.id)
    if h then
      h.slots=row.slots
      h.dual=h.id=='MeleeSwordSwordPlayer' or (h.set==1 and build.itemsTab.activeItemSet['Weapon 1'].selItemId~=0 and build.itemsTab.items[build.itemsTab.activeItemSet['Weapon 2'].selItemId] and build.itemsTab.items[build.itemsTab.activeItemSet['Weapon 2'].selItemId].weaponData~=nil)
      if M.reactive[h.id] then parry=h
      else
        local k=measure(h)
        if h.attack then
          local rate=k.parts[1].time>0 and k.parts[1].hit/k.parts[1].time or 0
          if k.cost==0 and rate>(freeRate or 0) then
            free,freeRate=h,rate
            freeTime=k.parts[1].time
          end
        elseif damage(k) or (M.modelled(h.id) and k.parts[1].time>0) then held[#held+1]=h
        else unused[#unused+1]=h.name end
      end
    end
  end
  assert(free,'No basic attack to compare with')
  table.insert(held,1,free)

  -- How much each enemy state is worth, measured once on the basic attack.
  local function state(key,value)
    build.mainSocketGroup=free.group
    local before=calc(nil,false).TotalDPS
    local old=input[key]
    input[key]=value
    config:BuildModList()
    local after=calc(nil,false).TotalDPS
    input[key]=old
    config:BuildModList()
    return before>0 and after/before or 1
  end
  local fx={intimidated=state('conditionEnemyIntimidated',true),shocked=state('conditionEnemyShocked',true),rage=state('multiplierRage',30)}
  for _,h in ipairs(held) do h.fx=fx end

  local parryInfo={duration=2,more=50}
  if parry then
    open(parry.group)
    local skill=build.calcsTab.mainEnv.player.mainSkill
    parryInfo.more=(skill.skillData.parryDebuffBaseMagnitude or 50)*calcLib.mod(skill.skillModList,skill.skillCfg,'ParryDebuffMagnitude')
    parryInfo.duration=(skill.skillData.parryDebuffDuration or 2)*calcLib.mod(skill.skillModList,skill.skillCfg,'ParryDebuffDuration')
  end
  local baseRage=0
  for _,node in pairs(spec.allocNodes) do baseRage=baseRage+rageIn(node.sd) end
  for _,slot in pairs(build.itemsTab.slots) do
    local item=build.itemsTab.items[slot.selItemId]
    if item and not slot.inactive then baseRage=baseRage+rageIn(item.explicitModLines)+rageIn(item.implicitModLines) end
  end

  local function kitOf(skills)
    local o=skills[1].out
    return {skills=skills,free=1,delay=.15,rage=baseRage,parry=parryInfo,
      mana=o.ManaUnreserved or o.Mana or 0,regen=o.ManaRegenRecovery or o.ManaRegen or 0}
  end
  local skills={}
  for i,h in ipairs(held) do skills[i]=measure(h) end
  local kit=kitOf(skills)

  -- A parry pays off in the first seconds, so openers are judged there. An opener also has to survive
  -- slow fingers, so score it at a quick and a relaxed pace.
  local function steady(k,loop)
    local found=M.openers(k,loop,BURST,{})
    local top=0
    for _,f in ipairs(found) do
      f.score=(f.total+M.simulate(k,f,BURST,{parried=true,delay=.4}).total)/2
      top=math.max(top,f.score)
    end
    table.sort(found,function(a,b) return a.score>b.score end)
    local opener=found[1].opener
    for _,f in ipairs(found) do if f.score>=top*.99 and #f.opener<#opener then opener=f.opener end end
    return opener
  end
  local function plans(k)
    local loop=M.pick(M.loops(k,WINDOW,{})).loop
    return {opener=steady(k,loop),loop=loop}
  end
  local function fight(k,p) return M.simulate(k,p,WINDOW,{parried=true}).total end
  local plan=plans(kit)
  for _,step in ipairs(M.simulate(kit,{loop=plan.loop},WINDOW,{trace=true}).trace) do fromStance=fromStance or step.stance=='ready' end
  if fromStance then
    for i,h in ipairs(held) do skills[i]=measure(h) end
    kit=kitOf(skills)
  end
  local base=fight(kit,plan)

  local function describe(k,p)
    local function steps(order,opts)
      local out={}
      local trace=M.simulate(k,order,WINDOW,opts).trace
      for n=1,#(order.opener or order.loop) do
        local e=trace[n]
        if e then out[n]={name=k.skills[e.skill].name,from=e.stance,into=e.after,consumed=e.consumed or nil} end
      end
      return out
    end
    local hold={loop={1}}
    local loop={loop=p.loop}
    local r=M.simulate(k,loop,WINDOW,{})
    local uses={}
    for i,n in pairs(r.uses) do uses[#uses+1]={name=k.skills[i].name,uses=n,share=(r.byStep[i] or 0)/r.total} end
    table.sort(uses,function(a,b) return a.share>b.share end)
    local pace={}
    for n,d in ipairs({.05,.15,.3}) do pace[n]={delay=d,gain=M.simulate(k,loop,WINDOW,{delay=d}).total/M.simulate(k,hold,WINDOW,{delay=d}).total-1} end
    -- After a parry, show the opener and the first steps that follow it.
    local lead={loop=p.loop,opener={}}
    for _,v in ipairs(p.opener) do lead.opener[#lead.opener+1]=v end
    local n=0
    while #lead.opener<4 and n<4 do n=n+1 lead.opener[#lead.opener+1]=p.loop[(n-1)%#p.loop+1] end
    return {pace=pace,
      loop=steps(loop,{trace=true}),dps=r.total/WINDOW,hold=M.simulate(k,hold,WINDOW,{}).total/WINDOW,
      uses=uses,short=r.short>0,spare=M.breakeven(k,loop,WINDOW,{}),
      opener=steps(lead,{trace=true,parried=true}),
      burst=M.simulate(k,p,BURST,{parried=true}).total,burstHold=M.simulate(k,hold,BURST,{parried=true}).total,
      fight=fight(k,p)}
  end

  local report={level=level,enemy=enemy,window=WINDOW,burstWindow=BURST,tier=tier,attack=skills[1].name,unused=unused,
    parry=parryInfo,fx=fx,rage=baseRage,skills={},basic={}}
  local holding=M.simulate(kit,{loop={1}},WINDOW,{}).total
  for i,k in ipairs(skills) do
    if not M.modelled(k.id) then table.insert(report.basic,k.name) end
    local alone=M.simulate(kit,{loop={i}},k.parts[1].time+1e-6,{})
    local weave=i>1 and M.loops(kit,WINDOW,{must=i})[1]
    local names
    if weave then names={} for n,v in ipairs(weave.loop) do names[n]=skills[v].name end end
    report.skills[i]={weave=weave and weave.total/holding-1 or nil,loop=names,name=k.name,cost=k.cost,perSecond=k.costPerSecond or false,cooldown=k.cooldown,time=k.parts[1].time,hit=alone.direct}
  end
  report.now=describe(kit,plan)

  -- Only skills in the chosen plan can change its score.
  local used,order={}, {}
  for _,list in ipairs({plan.loop,plan.opener}) do for _,i in ipairs(list) do if not used[i] then used[i]=true order[#order+1]=i end end end
  if not used[1] then used[1]=true order[#order+1]=1 end

  -- PASSIVES ---------------------------------------------------------------
  local function survival(o)
    local sum,n=0,0
    for _,t in ipairs({'Physical','Fire','Cold','Lightning'}) do
      local v=o[t..'MaximumHitTaken']
      if v and v>0 and v<math.huge then sum=sum+math.log(v) n=n+1 end
    end
    local pool=o.TotalEHP
    if n>0 and pool and pool>0 and pool<math.huge then return (sum/n+math.log(pool))/2 end
    return n>0 and sum/n or 0
  end
  local baseSafe=survival(skills[1].out)
  local function judge(change,rage)
    local list={}
    for i,k in ipairs(skills) do list[i]=used[i] and measure(held[i],change) or k end
    local k=kitOf(list)
    k.rage=baseRage+rage
    return fight(k,plan)/base-1, math.exp(survival(list[1].out)-baseSafe)-1
  end
  -- trade.lua scores worn gear on the same fight and stops here.
  if gear then return gear(judge,calc,rageIn) end
  local tested=0
  local function tryNodes(set)
    local rage=0
    for node in pairs(set) do rage=rage+rageIn(node.sd) end
    tested=tested+1
    local ok,d,s=pcall(judge,{addNodes=set},rage)
    if ok then return d,s end
  end
  local targets={}
  for _,node in pairs(spec.nodes) do
    if not node.alloc and node.path and node.pathDist<=REACH and not node.ascendancyName and (node.type=='Normal' or node.type=='Notable' or node.type=='Keystone') and not node.isAttribute then
      local set,count,fine={},0,true
      for _,n in pairs(node.path) do
        if not n.alloc then set[n]=true count=count+1 end
        if n.ascendancyName then fine=false end
      end
      if fine and count>0 then
        local d,s=tryNodes(set)
        if d then targets[#targets+1]={node=node,set=set,cost=count,damage=d,safe=s} end
      end
    end
  end
  local function about(node) return {id=node.stringId or tostring(node.id),name=node.dn or node.name,notable=node.type~='Normal' or nil,stats=node.sd} end
  local function route(t)
    local steps={}
    for n in pairs(t.set) do steps[#steps+1]=n end
    table.sort(steps,function(a,b) return a.pathDist<b.pathDist end)
    local out={}
    for _,n in ipairs(steps) do out[#out+1]=about(n) end
    return out
  end
  -- Every reachable target, so the server can pick out the ones in the player's guide.
  report.reach={}
  for _,t in ipairs(targets) do
    local row=about(t.node)
    row.cost,row.damage,row.safe=t.cost,t.damage,t.safe
    report.reach[#report.reach+1]=row
  end
  local goals={
    damage=function(d,s) return d end,
    safe=function(d,s) return s end}
  report.passives={}
  for goal,value in pairs(goals) do
    table.sort(targets,function(a,b)
      local x,y=value(a.damage,a.safe)/a.cost,value(b.damage,b.safe)/b.cost
      if x==y then return a.node.id<b.node.id end
      return x>y
    end)
    local rows={}
    for _,t in ipairs(targets) do
      if #rows==5 then break end
      if value(t.damage,t.safe)>.002 then rows[#rows+1]={target=about(t.node),cost=t.cost,damage=t.damage,safe=t.safe,path=route(t)} end
    end
    -- Spend the next few points together, so shared paths and stacking bonuses count.
    local short={} for i=1,math.min(36,#targets) do short[i]=targets[i] end
    local have,count,d,s,names={},0,0,0,{}
    while count<POINTS do
      local best
      for _,t in ipairs(short) do
        local set,cost={},count
        for n in pairs(have) do set[n]=true end
        for n in pairs(t.set) do if not set[n] then set[n]=true cost=cost+1 end end
        if cost>count and cost<=POINTS then
          local nd,ns=tryNodes(set)
          if nd then
            local gain=(value(nd,ns)-value(d,s))/(cost-count)
            if gain>.0005 and (not best or gain>best.gain) then best={gain=gain,set=set,cost=cost,d=nd,s=ns,t=t} end
          end
        end
      end
      if not best then break end
      for _,n in ipairs(route(best.t)) do
        local seen=false
        for _,x in ipairs(names) do seen=seen or x.id==n.id end
        if not seen then names[#names+1]=n end
      end
      have,count,d,s=best.set,best.cost,best.d,best.s
    end
    report.passives[goal]={rows=rows,next={points=count,damage=d,safe=s,nodes=names}}
  end
  local weak={}
  for _,node in pairs(spec.allocNodes) do
    if not node.ascendancyName and (node.type=='Normal' or node.type=='Notable') and node.depends and #node.depends==1 and not node.isAttribute then
      local ok,d,s=pcall(judge,{removeNodes={[node]=true}},-rageIn(node.sd))
      if ok then local row=about(node) row.damage,row.safe=-d,-s weak[#weak+1]=row end
    end
  end
  table.sort(weak,function(a,b) return a.damage+a.safe<b.damage+b.safe end)
  report.weak=weak
  report.tested=tested

  -- SUPPORTS, ROTATION AND NEW SKILLS TOGETHER ------------------------------
  local function color(g) return g and g.grantedEffect.color or 0 end
  local function instance(g)
    return {gemData=g,gemId=g.id,nameSpec=g.name,skillId=g.grantedEffectId,level=tab:ProcessGemLevel(g),quality=0,count=1,enabled=true,enableGlobal1=true,enableGlobal2=true}
  end
  local limits,spent={}, {0,0,0}
  for i,stat in ipairs({'Str','Dex','Int'}) do limits[i]=math.floor((build.calcsTab.mainOutput[stat] or 0)/5) end
  for _,row in ipairs(options) do
    for j=2,#groups[row.id].gemList do
      local c=color(groups[row.id].gemList[j].gemData)
      if spent[c] then spent[c]=spent[c]+1 end
    end
  end

  -- Skills you do not own yet but could use at this level.
  local all,allSkills,owned={}, {}, {}
  for i,h in ipairs(held) do all[i],allSkills[i]=h,skills[i] end
  for _,row in ipairs(options) do owned[groups[row.id].gemList[1].gemData.grantedEffectId]=true end
  local candidates={}
  for _,g in pairs(data.gems) do
    if M.rules[g.grantedEffectId] and not owned[g.grantedEffectId] and not g.grantedEffect.support and g.Tier and g.Tier>=1 and (TIER_LEVEL[g.Tier] or 99)<=level then candidates[#candidates+1]=g end
  end
  table.sort(candidates,function(a,b) return a.name<b.name end)
  for _,g in ipairs(candidates) do
    tab:PasteSocketGroup(g.name..' '..usable(g)..'/0  1')
    local h=open(#groups)
    if h then
      h.dual,h.fx,h.new=held[1].dual,fx,true
      local k=measure(h)
      if damage(k) then all[#all+1],allSkills[#all+1]=h,k end
    end
  end

  report.combos=0
  local cache={}
  -- Measure a skill with two chosen supports in its first two sockets. Other sockets stay as they are.
  local function with(i,a,b)
    local key=i..'|'..(a and a.name or '')..'|'..(b and b.name or '')
    if cache[key]==nil then
      local h=all[i]
      local list=groups[h.group].gemList
      local first,second=list[2],list[3]
      list[2],list[3]=a and instance(a),b and instance(b)
      local ok,k=pcall(measure,h)
      list[2],list[3]=first,second
      report.combos=report.combos+1
      cache[key]=ok and not k.out.ManaCostWarning and k or false
    end
    return cache[key] or nil
  end
  local pools={}
  local function supportsFor(i)
    if pools[i] then return pools[i] end
    local h=all[i]
    local list=groups[h.group].gemList
    open(h.group)
    local active=groups[h.group].displaySkillList[groups[h.group].mainActiveSkill or 1]
    local blocked,out={}, {}
    for n=4,#list do local g=list[n].gemData if g then blocked[g.gemFamily or g.name]=true end end
    for _,g in pairs(data.gems) do
      local e=g.grantedEffect
      if e.support and not e.fromItem and not e.fromTree and not e.hidden and not e.legacy and not e.isLineage
        and g.Tier and g.Tier>=1 and g.Tier<=tier and not blocked[g.gemFamily or g.name]
        and ((e.levels[1] or {}).levelRequirement or 0)<=level and calcLib.canGrantedEffectSupportActiveSkill(e,active) then out[#out+1]=g end
    end
    table.sort(out,function(a,b) return a.name<b.name end)
    pools[i]=out
    return out
  end
  -- Best support choice for every colour combination, under any score.
  local function bestSupports(i,score)
    local list=groups[all[i].group].gemList
    local ranked,best={}, {}
    local function offer(gems,k)
      local v=score(k)
      local names,colors={}, {}
      for n,g in ipairs(gems) do names[n]=g.name colors[n]=color(g) end
      table.sort(colors)
      local key=table.concat(colors,'-')
      if not best[key] or best[key].v<v then best[key]={names=names,colors=colors,k=k,v=v} end
      return v
    end
    for _,g in ipairs(supportsFor(i)) do
      local k=with(i,g)
      if k then ranked[#ranked+1]={g=g,v=offer({g},k)} end
    end
    table.sort(ranked,function(a,b) if a.v==b.v then return a.g.name<b.g.name end return a.v>b.v end)
    local pool,counts={}, {}
    for _,r in ipairs(ranked) do
      local c=color(r.g)
      counts[c]=(counts[c] or 0)+1
      if counts[c]<=4 or (list[2] and list[2].gemData==r.g) or (list[3] and list[3].gemData==r.g) then pool[#pool+1]=r.g end
    end
    for a=1,#pool do for b=a+1,#pool do
      local x,y=pool[a],pool[b]
      if (x.gemFamily or x.name)~=(y.gemFamily or y.name) then
        local k=with(i,x,y)
        if k then offer({x,y},k) end
      end
    end end
    return best
  end

  -- Give the skills in one rotation the best supports the attribute budget allows.
  local function equip(p)
    local seen,order={}, {}
    for _,list in ipairs({p.loop,p.opener,{1}}) do for _,i in ipairs(list) do if not seen[i] then seen[i]=true order[#order+1]=i end end end
    local start=fight(kitOf(allSkills),p)
    local picks={}
    for n,i in ipairs(order) do
      local list=groups[all[i].group].gemList
      local mine,current={}, {}
      for j=2,3 do if list[j] and list[j].gemData then mine[#mine+1]=color(list[j].gemData) end end
      for j=2,#list do if list[j].gemData then current[#current+1]=list[j].gemData.name end end
      local choices={{keep=true,v=start,colors=mine}}
      for _,c in pairs(bestSupports(i,function(k)
        local copy={} for a,b in ipairs(allSkills) do copy[a]=b end
        copy[i]=k
        return fight(kitOf(copy),p)
      end)) do if c.v>start*1.002 then choices[#choices+1]=c end end
      picks[n]={skill=i,choices=choices,current=current,mine=mine}
    end
    local chosen,top
    local function share(n,used,gain,pick)
      if n>#picks then
        for x=1,3 do if used[x]>limits[x] and used[x]>spent[x] then return end end
        if not top or gain>top then top=gain chosen={} for a,b in ipairs(pick) do chosen[a]=b end end
        return
      end
      for _,c in ipairs(picks[n].choices) do
        local next={used[1],used[2],used[3]}
        for _,x in ipairs(picks[n].mine) do if next[x] then next[x]=next[x]-1 end end
        for _,x in ipairs(c.colors) do if next[x] then next[x]=next[x]+1 end end
        pick[n]=c
        share(n+1,next,gain+c.v-start,pick)
        pick[n]=nil
      end
    end
    share(1,spent,0,{})
    local set={} for a,b in ipairs(allSkills) do set[a]=b end
    local rows={}
    for n,q in ipairs(picks) do
      local c=chosen[n]
      local row={skill=allSkills[q.skill].name,current=q.current,keep=c.keep or false,new=all[q.skill].new}
      if not c.keep then
        set[q.skill]=c.k
        row.pick={unpack(c.names)}
        local list=groups[all[q.skill].group].gemList
        for j=4,#list do if list[j].gemData then row.pick[#row.pick+1]=list[j].gemData.name end end
        row.gain=c.v/start-1
      end
      rows[n]=row
    end
    return {plan=p,kit=kitOf(set),rows=rows,total=fight(kitOf(set),p)}
  end

  -- What each skill could do if it had the best supports. This decides which rotations are worth trying.
  local ideal={}
  for i,h in ipairs(all) do
    ideal[i]=allSkills[i]
    if damage(allSkills[i]) then
      local top
      for _,c in pairs(bestSupports(i,function(k)
        local sum,bleed=0,0
        for _,p in ipairs(k.parts) do sum=sum+p.hit bleed=math.max(bleed,p.bleed) end
        return sum/math.max(.1,k.parts[1].time)+bleed
      end)) do if not top or c.v>top.v then top=c end end
      if top then ideal[i]=top.k end
    end
  end
  local function some(list,count) local out={} for i=1,count do out[i]=list[i] end return out end
  local best=equip(plan)
  report.supports=best.rows
  report.supportGain=best.total/base-1
  report.after=describe(best.kit,best.plan)
  local other=equip(plans(kitOf(some(ideal,#held))))
  if other.total>best.total*1.02 then
    report.rebuild={gain=other.total/base-1,supports=other.rows,now=describe(other.kit,other.plan)}
    best=other
  end
  report.fresh={}
  for i=#held+1,#all do
    local list=some(best.kit.skills,#held)
    list[#list+1]=ideal[i]
    local k=kitOf(list)
    local loops=M.loops(k,WINDOW,{must=#list})
    if loops[1] then
      local loop=M.pick(loops).loop
      local opener=steady(k,loop)
      local function real(l) local out={} for n,v in ipairs(l) do out[n]=v==#list and i or v end return out end
      local got=equip({loop=real(loop),opener=real(opener)})
      local names={} for n,v in ipairs(got.plan.loop) do names[n]=allSkills[v].name end
      local supports={} for _,r in ipairs(got.rows) do if r.new then supports=r.pick or {} end end
      local alone=got.kit.skills[i]
      local free=kitOf({alone}) free.mana,free.regen,free.rage=1e9,0,baseRage
      report.fresh[#report.fresh+1]={name=allSkills[i].name,gain=got.total/best.total-1,loop=names,supports=supports,
        alone=M.simulate(free,{loop={1}},WINDOW,{}).total/WINDOW}
    end
  end
  table.sort(report.fresh,function(a,b) return a.gain>b.gain end)

  -- Gems you own that are below the highest level this character can use.
  report.behind={}
  for _,h in ipairs(held) do
    local could=h.gem and usable(h.gem)
    if could and h.level<could and not h.attack then report.behind[#report.behind+1]={name=h.name,level=h.level,could=could} end
  end
  return json.encode(report)
end
