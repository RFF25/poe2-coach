-- Pure combat model: stances, Parried, Frenzy, cooldowns, mana, Rage, Shock and one active Bleed.
-- It never touches Path of Building. plan.lua supplies measured numbers; tests supply hand-made ones.
local M={}
local DRILL_HITS=3      -- The game data gives 0.15s between drill hits but no total. Three is a cautious count.
local FINAL_SLOW=0.85   -- Perforate's final strike is listed as 15% slower.
local SPIN=3            -- One Cyclone step is three seconds of spinning.

-- Each rule returns {parts={{index,times}}, time=seconds} and changes the stance state.
-- Rules follow the in-game skill text. Parts are numbered as in Path of Building.
local function slash(k,s)
  local p={{1,1}}
  if s.stance=='ready' then p[2]={2,1} elseif s.stance=='blood' then p[2]={3,1} end
  s.stance=nil
  return {parts=p,time=k.parts[1].time}
end
M.rules={
  MeleeSwordSwordPlayer=slash, Melee1HSwordPlayer=slash, MeleeSwordShieldPlayer=slash, Melee2HSwordPlayer=slash,
  ChannelledBloodiedBladePlayer=function(k,s)
    local burst=false
    local p={{1,k.dual and 2 or 1}}
    if s.parried then burst=true s.consume=true elseif s.frenzy>0 then burst=true s.frenzy=s.frenzy-1 end
    if burst then p[2]={2,1} end
    s.stance=burst and 'blood' or 'ready'
    return {parts=p,time=k.parts[1].time}
  end,
  EngagePlayer=function(k,s)
    local p={{1,1}}
    if s.parried then p[2]={2,1} s.consume=true s.frenzy=math.min(s.frenzy+1,3) end
    s.stance=nil
    return {parts=p,time=k.parts[1].time}
  end,
  ChargedSlashPlayer=function(k,s)
    local ready=s.stance
    s.stance=nil
    -- Three hits in all while dual wielding. Path of Building's number already holds two of them.
    if ready then return {parts={{2,k.dual and 1.5 or 1},{3,1}},time=k.parts[2].time} end
    return {parts={{1,1}},time=k.parts[1].time}
  end,
  PerforatePlayer=function(k,s)
    local stance,t=s.stance,k.parts[1].time
    s.stance=nil
    local p={{1,stance and 1 or (k.dual and 2.5 or 3)},{2,DRILL_HITS}}
    if stance=='blood' then p[3]={3,1} end
    return {parts=p,time=(stance and 0 or 2*t)+t/FINAL_SLOW}
  end,
  HaemorrhagePlayer=function(k,s)
    local stance=s.stance
    s.stance=nil
    local p={{2,1}}
    if not stance then p[2]={1,k.dual and 1.5 or 2} end
    if s.bleeding then p[#p+1]={3,stance and 1 or 3} end
    return {parts=p,time=(stance and 0 or 2*k.parts[1].time)+k.parts[2].time}
  end,
  RendingDashPlayer=function(k,s) return {parts={{1,1}},time=k.parts[1].time} end,
  IntimidatePlayer=function(k,s) s.intimidate=8 return {parts={},time=k.parts[1].time} end,
  CyclonePlayer=function(k,s)
    local p={{1,math.floor(SPIN/k.parts[1].time)}}
    if s.stance=='blood' then p[2]={3,math.floor(SPIN/.62)} end
    s.stance=nil
    return {parts=p,time=SPIN,spin=true}
  end,
}
-- These need an enemy attack, so they are a starting point and never a loop step.
-- Parts that only happen from a stance, so bonuses "while Readied" apply to them.
M.stanceParts={MeleeSwordSwordPlayer={[2]=1,[3]=1},Melee1HSwordPlayer={[2]=1,[3]=1},MeleeSwordShieldPlayer={[2]=1,[3]=1},Melee2HSwordPlayer={[2]=1,[3]=1},
  ChargedSlashPlayer={[2]=1,[3]=1},PerforatePlayer={[3]=1},CyclonePlayer={[3]=1}}
M.reactive={ParrySwordPlayer=true,ParrySwordTwoHandPlayer=true}

local function generic(k,s) s.stance=nil return {parts={{1,1}},time=k.parts[1].time} end
function M.modelled(id) return M.rules[id]~=nil end

-- plan = {opener={skill,...}, loop={skill,...}}. Skill numbers index kit.skills.
-- opts = {parried=bool, delay=seconds lost when changing skill, trace=bool}
function M.simulate(kit,plan,window,opts)
  opts=opts or {}
  local delay=opts.delay or kit.delay or 0.1
  local s={frenzy=0,stance=nil,rage=0}
  local parriedTo=opts.parried and kit.parry.duration or -1
  local intimTo,rageAt,drained=-1,-99,0
  local ready,uses,byStep,lack={}, {}, {}, {}
  local t,mana,direct,overtime,short=0,kit.mana,0,0,0
  local bleeds,trace={}, opts.trace and {} or nil
  -- Each shock lasts 8 seconds. The enemy is shocked unless every attempt in the last 8 seconds failed.
  local attempts,oldest={}, 1
  local function shocked()
    while attempts[oldest] and attempts[oldest].to<=t do oldest=oldest+1 end
    local miss=1
    for n=oldest,#attempts do miss=miss*attempts[n].miss end
    return 1-miss
  end
  local function advance(to)
    while t<to-1e-9 do
      local top,stop=nil,to
      for _,b in ipairs(bleeds) do if b.to>t+1e-9 and (not top or b.rate>top.rate) then top=b end end
      if top then
        stop=math.min(to,top.to)
        local amount=top.rate*(stop-t)
        overtime=overtime+amount
        byStep[top.skill]=(byStep[top.skill] or 0)+amount
      end
      t=stop
    end
    for i=#bleeds,1,-1 do if bleeds[i].to<=t+1e-9 then table.remove(bleeds,i) end end
  end
  local last
  local function act(i)
    local k=kit.skills[i]
    if (ready[i] or -1)>t+1e-9 then return false end
    local start=t+((last and last~=i) and delay or 0)
    s.parried=start+k.parts[1].time<parriedTo-1e-9  -- judged when the first hit lands, like every other effect
    s.bleeding=#bleeds>0
    s.consume,s.intimidate=false,nil
    local stance,frenzy=s.stance,s.frenzy
    local use=(M.rules[k.id] or generic)(k,s)
    local cost=k.cost*(use.spin and k.costPerSecond and use.time or 1)
    if cost>mana+(start+use.time-t)*kit.regen then
      s.stance,s.frenzy=stance,frenzy
      short=short+1
      lack[i]=(lack[i] or 0)+1
      return false
    end
    local finish=start+use.time
    local credit=1
    if finish>window+1e-9 then
      -- Count the unfinished last action in proportion, so a small speed gain is not lost to rounding.
      credit=math.max(0,(window-start)/use.time)
      finish=window
    end
    mana=math.min(kit.mana,mana+(finish-t)*kit.regen)-cost
    advance(finish)
    -- Game constants: nothing is lost for 4 seconds after a gain, then 5 a second.
    s.rage=math.max(0,s.rage-5*math.max(0,t-math.max(rageAt+4,drained)))
    drained=t
    local amount,shock=0,shocked()
    for _,p in ipairs(use.parts) do
      local part,times=k.parts[p[1]],p[2]
      if part and part.hit>0 then
        local m=1
        if t<intimTo then m=m*part.fx.intimidated end
        if shock>0 then m=m*(1+shock*(part.fx.shocked-1)) end
        if s.rage>0 then m=m*(1+(part.fx.rage-1)*s.rage/30) end
        -- An explosion follows the hit that consumed Parried, so it does not get the bonus itself.
        if s.parried and not (s.consume and p[1]>1) then m=m*(1+kit.parry.more/100) end
        amount=amount+part.hit*times*m
        if part.bleed>0 then bleeds[#bleeds+1]={rate=part.bleed,to=t+part.bleedTime,skill=i} end
        if part.shock>0 then
          local miss=(1-part.shock)^times
          attempts[#attempts+1]={miss=miss,to=t+8}
          shock=1-(1-shock)*miss
        end
      end
    end
    local gain=kit.rage+(k.rage or 0)
    if #use.parts>0 and gain>0 then
      s.rage=math.min(30,s.rage+gain*use.parts[1][2])
      rageAt=t
    end
    amount=amount*credit
    if s.consume then parriedTo=-1 end
    if s.intimidate then intimTo=t+s.intimidate end
    if k.cooldown>0 then ready[i]=t+k.cooldown end
    direct=direct+amount
    byStep[i]=(byStep[i] or 0)+amount
    if credit==1 then uses[i]=(uses[i] or 0)+1 end
    last=i
    if trace and credit==1 then trace[#trace+1]={skill=i,at=start,done=t,hit=amount,stance=stance,after=s.stance,consumed=s.consume,mana=mana} end
    return credit==1 or 'end'
  end
  local over=false
  for _,i in ipairs(plan.opener or {}) do if act(i)=='end' then over=true break end end
  while not over do
    local moved=false
    for _,i in ipairs(plan.loop) do
      local r=act(i)
      if r=='end' then over=true break end
      moved=moved or r
    end
    if not over and not moved then
      -- Nothing was affordable or off cooldown. Fall back to a free attack, as a player would.
      local r=kit.free and act(kit.free)
      if r=='end' then over=true elseif not r then
        local to=math.min(window,t+.1)
        mana=math.min(kit.mana,mana+(to-t)*kit.regen)
        advance(to)
        over=t>=window-1e-9
      end
    end
  end
  advance(window)
  return {total=direct+overtime,direct=direct,bleed=overtime,uses=uses,byStep=byStep,short=short,lack=lack,mana=mana,trace=trace}
end

local function better(list,item,keep)
  list[#list+1]=item
  if #list>keep*8 then
    table.sort(list,function(a,b) return a.total>b.total end)
    for i=#list,keep+1,-1 do list[i]=nil end
  end
end

-- Try every loop of up to four steps. The free attack may repeat, because players hold it down.
function M.loops(kit,window,opts)
  local usable={}
  for i,k in ipairs(kit.skills) do if not M.reactive[k.id] and not k.unusable then usable[#usable+1]=i end end
  local found={}
  local function grow(loop,steps)
    local has=not (opts and opts.must)
    for _,v in ipairs(loop) do has=has or v==opts.must end
    if #loop>0 and has then
      local copy={} for n,v in ipairs(loop) do copy[n]=v end
      local r=M.simulate(kit,{loop=copy},window,opts)
      -- A loop the mana pool cannot pay for is really just the basic attack under another name.
      local real=true
      for _,v in ipairs(copy) do real=real and (r.uses[v] or 0)>=2 and (r.lack[v] or 0)<=r.uses[v]/2 end
      if r.total>0 and real then better(found,{loop=copy,total=r.total,short=r.short},40) end
    end
    if steps==4 then return end
    for _,i in ipairs(usable) do
      if loop[#loop]~=i then
        for n=1,(i==kit.free) and 4 or 1 do
          local size=#loop
          for _=1,n do loop[#loop+1]=i end
          grow(loop,steps+1)
          for x=#loop,size+1,-1 do loop[x]=nil end
        end
      end
    end
  end
  grow({},0)
  table.sort(found,function(a,b) return a.total>b.total end)
  return found
end

-- From a successful parry: every opening of up to four actions, then the given loop.
function M.openers(kit,loop,window,opts)
  local usable,found={}, {}
  for i,k in ipairs(kit.skills) do if not M.reactive[k.id] and not k.unusable then usable[#usable+1]=i end end
  local o={parried=true,delay=opts and opts.delay}
  local function grow(list)
    local copy={} for n,v in ipairs(list) do copy[n]=v end
    better(found,{opener=copy,loop=loop,total=M.simulate(kit,{opener=copy,loop=loop},window,o).total},20)
    if #list==4 then return end
    for _,i in ipairs(usable) do list[#list+1]=i grow(list) list[#list]=nil end
  end
  grow({})
  table.sort(found,function(a,b) return a.total>b.total end)
  return found
end

local function distinct(loop) local seen,n={},0 for _,i in ipairs(loop) do if not seen[i] then seen[i]=true n=n+1 end end return n end
M.distinct=distinct
-- Within 2% the simpler rotation wins: fewer skills, then fewer presses.
function M.pick(found,limit)
  local best
  for _,f in ipairs(found) do
    if not limit or distinct(f.loop)<=limit then
      if not best then best=f
      elseif f.total>=found[1].total*.98 and (distinct(f.loop)<distinct(best.loop) or (distinct(f.loop)==distinct(best.loop) and #f.loop<#best.loop)) then best=f end
    end
  end
  return best
end

-- Largest delay per skill change at which the rotation still matches just holding the free attack.
function M.breakeven(kit,plan,window,opts)
  if not kit.free then return nil end
  local function ahead(d)
    local o={parried=opts and opts.parried,delay=d}
    return M.simulate(kit,plan,window,o).total>=M.simulate(kit,{loop={kit.free}},window,o).total
  end
  if not ahead(0) then return 0 end
  local high
  for n=1,40 do if not ahead(n*.05) then high=n*.05 break end end
  return high and high-.05 or 2
end
return M
