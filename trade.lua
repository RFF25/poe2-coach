-- What each mod on one gear slot is worth to this character, for trade.py to turn into a search.
-- plan.lua passes its judge: the share of boss-fight damage and of survivability a swap gains or loses.
-- Nothing here goes online. Stat ids come from the copy of the trade site's stat list that ships with Path of Building.
local SLOTS={'Weapon 1','Weapon 2','Helmet','Body Armour','Gloves','Boots','Amulet','Ring 1','Ring 2','Belt'}
local SAFE=1.5     -- One percent of survivability counts as this many percent of damage: defence is the build's weak side.
local LEAST=2      -- Leave out mods worth less than this many points. The fight sim can't tell them from noise.
local HEAL=3       -- Seconds of regeneration that count as extra life. By hand: it can't save RF from one big hit.
local STEP=5       -- Each attribute passive gives this much of whichever attribute RF picks.
local healing=dofile('../../../healing.lua')
return function(json,number,enemy)
  local slot=assert(SLOTS[number],'Unknown gear slot')
  return function(judge,calc,rageIn)
    local tab,level=build.itemsTab,build.characterLevel
    local worn=tab.items[tab.slots[slot].selItemId]
    assert(worn and worn.base,'Nothing is worn in '..slot)
    local category=LoadModule('Classes/TradeHelpers').getTradeCategory(slot,worn)

    local now=calc(nil,false)
    local healed,life=healing(now),now.Life
    -- RF puts the same runes and quality on whatever replaces the worn item, so every test item has them too.
    -- Without this, a listing had to beat the worn item's mods and its runes, and searches came back empty.
    local runes={}
    for _,m in ipairs(worn.runeModLines or {}) do runes[#runes+1]='{enchant}{rune}'..m.line end
    local top='Rarity: RARE\nStat Tester\n'..worn.baseName..'\nQuality: '..(worn.quality or 0)..'\nImplicits: '..#runes..'\n'
    if #runes>0 then top=top..table.concat(runes,'\n')..'\n' end
    local function item(lines) return new('Item'):Item(top..table.concat(lines,'\n')) end
    local function value(lines)
      local it=item(lines)
      local d,s=judge({repSlotName=slot,repItem=it},rageIn(it.explicitModLines)-rageIn(worn.explicitModLines)-rageIn(worn.implicitModLines))
      local heal=healing(calc({repSlotName=slot,repItem=it},false))-healed
      s=s+HEAL*heal/life
      return 100*(d+SAFE*s),100*d,100*s,heal
    end
    -- "+(6-10)% to Fire Resistance" and "+8% to Fire Resistance" both become "#% to fire resistance".
    local function template(line) return (line:gsub('%(%-?[%d%.]+%-[%d%.]+%)','#'):gsub('%d[%d%.]*','#'):gsub('%+',''):lower()) end
    -- The middle of each range, and the one number the trade site compares: the average when a mod has two.
    local function middle(line)
      line=line:gsub('%((%-?[%d%.]+)%-([%d%.]+)%)',function(a,b) return tostring(math.floor((tonumber(a)+tonumber(b))/2+.5)) end)
      local sum,n=0,0
      for x in line:gmatch('%d[%d%.]*') do sum=sum+tonumber(x) n=n+1 end
      return line,n>0 and sum/n or 1
    end

    local known,implicitId,explicitId={}, {}, {}
    for _,group in ipairs(LoadModule('Data/TradeSiteStats')) do
      for _,e in ipairs(group.entries) do
        known[e.id]=true
        if group.id=='implicit' then implicitId[template(e.text)]=e.id end
        if group.id=='explicit' then explicitId[template(e.text)]=e.id end
      end
    end

    -- Every mod that can roll on this base by now. Keep the two best tiers of each kind.
    local kinds={}
    for name,mod in pairs(data.itemMods.Item) do
      if (mod.type=='Prefix' or mod.type=='Suffix') and mod.level<=level and worn:GetModSpawnWeight(mod)>0 then
        local kind=mod.type..mod.group
        kinds[kind]=kinds[kind] or {type=mod.type,tiers={}}
        table.insert(kinds[kind].tiers,{mod=mod,name=name})
      end
    end
    local blank,blankDamage,blankSafe=value({})
    local stats={}
    local function learn(id,line)
      if stats[id] or not known[id] then return end
      local text,amount=middle(line)
      local v,d,s=value({text})
      stats[id]={id=id,text=text,template=template(line),amount=amount,damage=d-blankDamage,safe=s-blankSafe,gain=v-blank,weight=(v-blank)/amount}
    end
    -- RF swaps attribute passives freely (2026-12-23), so Strength and Dexterity are one pool. Dexterity or Intelligence on gear
    -- lets a passive go back to Strength, so each point is worth a point of Strength, as far as there are passives to switch.
    local chosen={Str=0,Dex=0,Int=0}
    for id,node in pairs(build.spec.hashOverrides) do
      local key=({Strength='Str',Dexterity='Dex',Intelligence='Int'})[node.dn]
      if key and node.isAttribute and build.spec.allocNodes[id] then chosen[key]=chosen[key]+1 end
    end
    local function pool()
      local each
      for _,s in pairs(stats) do if s.template=='# to strength' then each={damage=s.damage/s.amount,safe=s.safe/s.amount} end end
      if not each then return end
      for _,s in pairs(stats) do
        local moves=({['# to dexterity']='Dex',['# to intelligence']='Int'})[s.template]
        local n=moves and math.min(s.amount,STEP*chosen[moves]) or 0
        if n*(each.damage+SAFE*each.safe)>s.gain then
          s.damage,s.safe=n*each.damage,n*each.safe
          s.gain=s.damage+SAFE*s.safe
          s.weight=s.gain/s.amount
        end
      end
    end
    local affixes={}
    for kind,k in pairs(kinds) do
      table.sort(k.tiers,function(a,b) if a.mod.level==b.mod.level then return a.name<b.name end return a.mod.level>b.mod.level end)
      -- A single-stat mod gives a cleaner reading, so hybrids go last.
      local pick=k.tiers[2] or k.tiers[1]
      local n=0 for _ in pairs(pick.mod.tradeHashes) do n=n+1 end
      -- Breach tree mods are real but rare, so they count in the search and not in the fair buy.
      local rare=false
      for _,key in ipairs(pick.mod.weightKey) do rare=rare or key:match('^genesis_tree')~=nil end
      affixes[#affixes+1]={kind=kind,type=k.type,mod=pick.mod,lines=n,rare=rare}
    end
    table.sort(affixes,function(a,b) if a.lines==b.lines then return a.kind<b.kind end return a.lines<b.lines end)
    for _,a in ipairs(affixes) do
      for hash,lines in pairs(a.mod.tradeHashes) do learn('explicit.stat_'..hash,table.concat(lines,' ')) end
    end
    pool()
    for _,a in ipairs(affixes) do
      a.gain,a.parts=0,{}
      for hash,lines in pairs(a.mod.tradeHashes) do
        local id,line='explicit.stat_'..hash,table.concat(lines,' ')
        local text,amount=middle(line)
        a.parts[#a.parts+1]={id=id,text=text,amount=amount}
        a.gain=a.gain+(stats[id] and stats[id].weight*amount or 0)
      end
    end
    for _,base in pairs(data.itemBases) do
      if base.type==worn.base.type and base.implicit and not base.hidden and (base.req and base.req.level or 0)<=level then
        for line in base.implicit:gmatch('[^\n]+') do
          local id=implicitId[template(line)]
          if id then learn(id,line) end
        end
      end
    end

    -- The site files the same mod under other ids when it was fractured, desecrated or crafted. Miss those and good items vanish.
    local function also(id)
      local out,hash={},id:match('^explicit%.(.+)')
      for _,source in ipairs({'fractured','desecrated','crafted'}) do
        if hash and known[source..'.'..hash] then out[#out+1]=source..'.'..hash end
      end
      return out
    end

    -- What the other gear and gems stop working without. A replacement has to bring these itself.
    local before,after=calc(nil,false),calc({repSlotName=slot,repItem=item({})},false)
    local must={}
    -- Attributes RF has without the worn item. Anything that needs more can't be equipped.
    local wear={}
    for _,key in ipairs({'Str','Dex','Int'}) do wear[key:lower()]=math.floor(after[key] or 0) end
    local function demand(text,amount)
      for _,s in pairs(stats) do
        if s.template==text and s.id:match('^explicit') then must[#must+1]={id=s.id,text=text,min=math.ceil(amount)} return end
      end
      -- This base can't roll it, but another base in the same slot can.
      must[#must+1]={id=assert(explicitId[text],'No trade stat for '..text),text=text,min=math.ceil(amount),other=true}
    end
    if (after.SpiritUnreserved or 0)<0 and after.SpiritUnreserved<(before.SpiritUnreserved or 0) then demand('# to spirit',-after.SpiritUnreserved) end
    -- Strength and Dexterity cover each other by switching passives. Intelligence isn't covered: RF doesn't want more passives on it.
    local over,switch=function(key) return (after[key] or 0)-(after['Req'..key] or 0) end,nil
    for key,text in pairs({Str='# to strength',Dex='# to dexterity',Int='# to intelligence'}) do
      local short=-over(key)
      if short>0 and short>(before['Req'..key] or 0)-(before[key] or 0) then
        local from=({Str='Dex',Dex='Str'})[key]
        local n=from and math.max(0,math.min(math.ceil(short/STEP),chosen[from],math.floor(over(from)/STEP))) or 0
        if n>0 then
          switch={count=n,from=from,to=key}
          wear[key:lower()],wear[from:lower()]=wear[key:lower()]+STEP*n,wear[from:lower()]-STEP*n
        end
        if short>STEP*n then demand(text,short-STEP*n) end
      end
    end
    local have=0
    for _,line in ipairs(worn.explicitModLines) do have=math.max(have,tonumber(line.line:match('^(%d+)%% increased Movement Speed')) or 0) end
    -- Movement speed matters most to RF on boots (2026-12-21), so never offer slower ones.
    if have>0 then demand('#% increased movement speed',have) end
    for _,m in ipairs(must) do
      m.any=also(m.id)
      if m.text:match('^# to %a+$') and m.text~='# to spirit' then
        local all=explicitId['# to all attributes']
        if all then m.any[#m.any+1]=all for _,id in ipairs(also(all)) do m.any[#m.any+1]=id end end
      end
    end
    table.sort(must,function(a,b) return a.text<b.text end)

    -- A fair buy: two prefixes and two suffixes, one tier below the best this level allows, with what it must have.
    local free,lines,sum={Prefix=2,Suffix=2},{},0
    for _,a in ipairs(affixes) do
      a.first=false
      for _,m in ipairs(must) do for _,p in ipairs(a.parts) do a.first=a.first or (#a.parts==1 and p.id==m.id) end end
    end
    for _,m in ipairs(must) do
      if m.other then free.Suffix=free.Suffix-1 lines[#lines+1]=m.text:gsub('#','+'..m.min,1) end
    end
    table.sort(affixes,function(a,b)
      if a.first~=b.first then return a.first end
      if a.gain==b.gain then return a.kind<b.kind end
      return a.gain>b.gain
    end)
    for _,a in ipairs(affixes) do
      if free[a.type]>0 and (a.first or a.gain>LEAST and not a.rare) then
        free[a.type]=free[a.type]-1
        sum=sum+a.gain
        for _,p in ipairs(a.parts) do lines[#lines+1]=p.text end
      end
    end
    local fair,fairDamage,fairSafe,fairHeal=value(lines)
    local mods={}
    for _,s in pairs(stats) do if s.gain>LEAST then s.also=also(s.id) mods[#mods+1]=s end end
    table.sort(mods,function(a,b) if a.gain==b.gain then return a.id<b.id end return a.gain>b.gain end)
    return json.encode({slot=slot,level=level,enemy=enemy,category=category,worn=worn.title or worn.name,base=worn.baseName,
      -- Stat weights can't see a better or worse weapon base, so the search also asks for this much damage per second.
      physical=worn.weaponData and worn.weaponData[1] and worn.weaponData[1].PhysicalDPS or nil,
      blank={score=blank,damage=blankDamage,safe=blankSafe},mods=mods,must=must,wear=wear,switch=switch,
      fair={score=fair,damage=fairDamage,safe=fairSafe,heal=fairHeal,sum=sum,lines=lines}})
  end
end
