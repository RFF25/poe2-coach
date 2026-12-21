-- Runs in the dedicated portable UI. headless_sync.py reuses import() without the window.
-- Source of truth: pob-ext/AdvisorSync.lua in the repo. live_planner.py copies it into the planner.
-- live_planner.py passes the character to refresh. Without one, nothing is imported.
local NAME=os.getenv('ADVISOR_CHARACTER') or ''
local function read(name)
  local f=io.open(name,'r')
  if not f then return 0 end
  local n=tonumber(f:read('*l'))
  f:close()
  return n or 0
end
local function write(name,value)
  local f=assert(io.open(name,'w'))
  assert(f:write(tostring(value)))
  assert(f:close())
end
local function active()
  local age=os.time()-read('advisor-game.txt')
  return age>=0 and age<=5
end
-- PoE2 1.0 reports campaign rewards as hidden passives, but PoB still reads quest_stats
-- (PoB-PoE2 issue #2835), so every import unticks them. Hashes from that issue (RePoE 1.0.0.4).
local REWARDS={[34570]='Beira',[46213]='King In The Mists',[17386]='Candlemass',[22820]='Medallion',
  [49308]='Sisters of Garukhan Shrine',[14354]='Ignagduk',[52660]='Venom Draught',[49123]='Blackjaw'}
local KNOWN={}
for _,info in pairs(REWARDS) do KNOWN[info]=true end
local function lines(text)
  local out,n={},0
  for line in tostring(text):gmatch('[^\r\n]+') do
    line=line:gsub('%[[^%]|]*|([^%]]*)%]','%1'):gsub('[%[%]]',''):lower():gsub('^%s+',''):gsub('%s+$','')
    if line~='' then out[line]=true;n=n+1 end
  end
  return out,n
end
local function same(a,b)
  local x,n=lines(a)
  local y,m=lines(b)
  if n~=m then return false end
  for k in pairs(x) do if not y[k] then return false end end
  return true
end
-- Rewards the game names are set exactly. Others keep the planner's earlier value.
local function quests(b,before,passives)
  local c=b.configTab
  local owned,overrides={},passives.skill_overrides or {}
  for _,h in ipairs(passives.hashes or {}) do if REWARDS[h] then owned[REWARDS[h]]=h end end
  local changed=false
  for _,q in ipairs(data.questRewards) do
    if q.useConfig then
      local var='quest'..q.Description..q.Area..q.Info
      local value=c.input[var]
      if KNOWN[q.Info] and q.Stat then
        value=owned[q.Info]~=nil
      elseif KNOWN[q.Info] then
        value='None'
        if owned[q.Info] then
          value=before[var] or value
          local o=overrides[tostring(owned[q.Info])]
          for _,option in ipairs(type(o)=='table' and o.stats and q.Options or {}) do
            if same(option,table.concat(o.stats,'\n')) then value=option end
          end
        end
      elseif not value or value=='None' then
        value=before[var] or value
      end
      if c.input[var]~=value then c.input[var]=value;changed=true end
    end
  end
  if changed then
    c:BuildModList();c:UpdateControls();c.modFlag=true;b.buildFlag=true
  end
end
-- Import a character from GGG's API into build b, keeping the quest rewards PoB would untick.
local function import(b,char)
  local t=b.importTab
  local before={}
  for k,v in pairs(b.configTab.input) do if tostring(k):match('^quest') then before[k]=v end end
  t:ImportPassiveTreeAndJewels(char)
  t:ImportItemsAndSkills(char)
  quests(b,before,char.passives)
end
local last,stage,started=0,'wait',0
local function status(s) write('advisor-status.txt',s) end
local function tick(app)
  local now=os.time()
  if now==last and stage~='save' then return end
  last=now
  if not active() then stage='wait';return end
  if stage=='failed' then return end
  if NAME=='' then status('No character set · reopen the live planner');return end
  if app.mode~='BUILD' or app.newMode or app.popups[1] then return end
  local b=app.modes.BUILD
  local t=b.importTab
  if not t or b.dbFileName~=app.userPath..'AdvisorLive.xml' then return end
  if stage=='save' then
    if b.buildFlag then return end
    if not active() then return end
    local xml=assert(b:SaveDB('AdvisorLive'))
    write('advisor-stage.xml',xml)
    assert(os.rename('advisor-stage.xml','advisor-ready.xml'))
    b:ResetModFlags()
    stage='wait'
    return
  end
  if b.unsaved or b.actionOnSave then status('Paused for unsaved edits');return end
  if stage=='wait' then
    if now<read('advisor-next.txt') then return end
    if t.charImportMode=='AUTHENTICATION' then status('Authorize in Path of Building');return end
    if t.charImportMode~='GETACCOUNTNAME' and t.charImportMode~='SELECTCHAR' then return end
    write('advisor-next.txt',now+900)
    started=now
    stage='list'
    status('Checking character list')
    t:DownloadCharacterList()
  elseif now-started>90 then
    stage='wait'
    status('Import timed out · waiting until next interval')
  elseif stage=='list' and t.charImportMode=='SELECTCHAR' then
    local sel=t.controls.charSelect
    local item=sel.list[sel.selIndex]
    if not item or not item.char or item.char.name~=NAME then
      stage='wait';status('Select '..NAME..' in the correct league');return
    end
    stage='download'
    local attempt=started
    status('Refreshing '..NAME)
    t:DownloadCharacter(function(char)
      if stage~='download' or started~=attempt then return end
      stage='wait'
      if not active() or app.mode~='BUILD' or b.importTab~=t or b.unsaved or app.popups[1]
         or char.name~=NAME or not char.passives or not char.skills or not char.equipment then return end
      stage='failed'
      local ok=pcall(import,b,char)
      if ok and not app.popups[1] then stage='save'
      else status('Import incomplete · review Path of Building') end
    end)
  end
end
-- Callable from Main.lua's hook. headless_sync.py's sync.lua reuses import() so both routes match.
return setmetatable({import=import},{__call=function(_,app)
  if stage=='failed' then return end
  if not pcall(tick,app) then stage='failed';pcall(status,'Sync paused · reopen the live planner') end
end})
