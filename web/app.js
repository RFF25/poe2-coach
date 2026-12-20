'use strict';
const $ = id => document.getElementById(id);
const paths = {
  settings:'M3 7h4m4 0h10M3 17h10m4 0h4M11 7a2 2 0 1 1-4 0 2 2 0 1 1 4 0M17 17a2 2 0 1 1-4 0 2 2 0 1 1 4 0',
  expand:'M3 9V3h6m6 0h6v6m0 6v6h-6m-6 0H3v-6',
  close:'M5 5l14 14m0-14L5 19', check:'M4 12l5 5L20 6',
  pin:'M19 10c0 5-7 12-7 12S5 15 5 10a7 7 0 1 1 14 0M14.5 10a2.5 2.5 0 1 1-5 0 2.5 2.5 0 1 1 5 0',
  book:'M12 6Q8 3 2 4v15q6-1 10 2 4-3 10-2V4q-6-1-10 2v15',
  arrow:'M4 12h16m-6-6 6 6-6 6',
  level:'M4 12l8-8 8 8M4 20l8-8 8 8',
  death:'M8 21v-3C0 15 2 3 12 3s12 12 4 15v3ZM7 11l3 1-1 2H7Zm10 0-3 1 1 2h2ZM11 19v2m2-2v2',
  area:'M2 19l7-14 5 9 3-5 5 10ZM6 12l3 1 3-2',
  open:'M12 3h8v18h-8M2 12h13m-5-5 5 5-5 5',
  end:'M12 3H4v18h8m-3-9h13m-5-5 5 5-5 5',
  clock:'M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0M12 7v5l4 2',
  route:'M4 5l8-3 8 3v7l-8 10-8-10ZM8 10l4-4 4 4-4 5Z',
  gem:'M12 2 21 9 12 22 3 9ZM3 9h18M12 2 8 9l4 13 4-13Z',
  pulse:'M2 12h5l3-8 4 16 3-8h5'
};
const icon = k => '<svg aria-hidden="true" viewBox="0 0 24 24"><path d="'+paths[k]+'"/></svg>';
const esc = v => String(v??'').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const time = t => t.slice(11,16);
const date = t => new Date(t).toLocaleDateString('en-US',{month:'short',day:'numeric',year:'numeric'});
const pref = key => localStorage.getItem('advisor.'+key);
const save = (key,val) => localStorage.setItem('advisor.'+key,val);
let data, plan, requested=pref('player')||'', version='', busy=false, failed=false;
let period='latest', highlights=pref('filter')==='key', selected='', lastLevel=null;
const planKey = () => 'build.'+data.player;
const doneKey = item => JSON.stringify([data.player,plan.file,item.key]);
const done = item => pref(doneKey(item))==='yes';
const ordered = () => (plan?.targets||[]).filter(x=>x.lo!=null).sort((a,b)=>a.lo-b.lo);
const active = item => data.level!=null && item.lo<=data.level && data.level<=item.hi;
const statusLabels = {closed:'Game closed',waiting:'Waiting for events',missing:'Log unavailable',idle:'Log quiet',active:'Log active'};
function connection(){
  $('connection').innerHTML='<i></i>'+(failed?'Reconnecting…':(data?.error?'Log unavailable':'Watching log'))+
    (data&&!failed?'<span> / &nbsp;'+(data.error?'Retrying':statusLabels[data.status])+'</span>':'');
  $('connection').classList.toggle('bad',!!(failed||data?.error));
  let messages=failed?['Connection lost. Showing the last snapshot while reconnecting.']:[data?.error];
  if(data?.errors.length)messages.push('Could not import '+data.errors.join(', '));
  $('warning').textContent=messages.filter(Boolean).join(' ');
  $('warning').hidden=!$('warning').textContent;
}
async function update(){
  if(busy)return;
  busy=true;
  const query=requested, old=version;
  try {
    const r=await fetch('/api/state?'+new URLSearchParams({player:query,version:old}),{cache:'no-store',signal:AbortSignal.timeout(12000)});
    if(!r.ok)throw Error(r.status);
    if(r.status!==204){
      const next=await r.json();
      if(query!==requested||old!==version)return;
      if(data && data.player!==next.player){period='latest';selected='';lastLevel=null}
      data=next;
      requested=data.player;
      if(requested)save('player',requested);
      plan=data.builds.find(x=>x.file===pref(planKey())) || data.builds[0];
      if(lastLevel!==data.level){
        selected='';
        const unlocked=ordered().filter(item=>item.lo===data.level);
        if(lastLevel!=null&&unlocked.length)save('kind',unlocked[0].kind);
      }
      lastLevel=data.level;
      render();
      version=data.version;
    }
    failed=false;
  } catch(err) {failed=true;console.error(err)}
  finally {connection();busy=false}
}
function render(){
  const a=data.area;
  $('layout').hidden=false;
  $('hero').innerHTML='<div class="badge"><strong>'+(data.level??'–')+'</strong><small>Level</small></div>'+
    '<div class="identity"><span class="eyebrow">'+esc(data.cls||'Character')+'</span><h1>'+esc(data.player||'Awaiting character')+'</h1>'+
    '<div class="location" title="'+esc(a.code)+'">'+icon('pin')+(a.act?'Act '+a.act+'<em> / </em>':'')+esc(a.name||'Area unknown')+'</div></div>'+
    '<div class="last">'+(a.t?'Area logged &nbsp; '+esc(date(a.t))+' &nbsp;·&nbsp; '+time(a.t):'')+'</div>';
  renderBuild();
  periods();
  activity();
  window.dispatchEvent(new Event('journal-ready'));
}
function renderBuild(){
  const all=ordered(), due=all.filter(active), pending=due.filter(x=>!done(x)).sort((a,b)=>b.lo-a.lo);
  const future=all.filter(x=>x.lo>data.level);
  const target=all.find(x=>x.key===selected)||pending[0]||future[0]||due.at(-1);
  const up=target&&target.lo>data.level;
  const label=target&&done(target)?'Reviewed idea':'Guide reference';
  const name=target?.name || (plan?'Unscheduled build':'Select a build');
  const support=target?.details||[];
  $('focus').innerHTML='<div class="head"><span class="eyebrow">'+icon('gem')+label+'</span>'+
      (target?'<span class="tag">Level '+target.lo+'</span>':'')+'</div>'+
      '<h2>'+esc(name)+'</h2>'+
      (target?'<p>'+(target.kind==='Gear'?'Gear target':support.length?'Suggested supports':'Skill milestone')+
        (up&&data.level?' &nbsp;·&nbsp; In '+(target.lo-data.level)+' levels':'')+'</p>'+
        '<div class="chips">'+support.map(s=>'<span>'+esc(s)+'</span>').join('')+'</div>':
        '<p>'+(plan?'This plan has no level ranges. Open the guide to see its skills.':'Choose a local Build Planner file in settings.')+'</p>')+
      (target&&active(target)?due.filter(i=>i.lo===target.lo&&i!==target&&!done(i)).map(i=>'<p class="also">Also at level '+i.lo+' · '+esc(i.name)+'</p>').join(''):'')+
      '<div class="actions">'+(target&& !up?'<button id="mark" class="primary">'+icon('check')+(done(target)?'Undo review':'Mark reviewed')+'</button>':'')+
      '<button id="guide">'+(plan?'View build':'Settings')+icon('arrow')+'</button></div>';
  $('guide').onclick=plan?guide:settings;
  if($('mark'))$('mark').onclick=()=>{save(doneKey(target),done(target)?'no':'yes');selected='';renderBuild()};
  const list=all.length?all:plan?.targets||[];
  $('road').innerHTML='<div class="head"><h2>'+icon('route')+'Build roadmap</h2>'+
      '<div class="tabs"><button id="skills" aria-pressed="'+(pref('kind')!=='Gear')+'">Skills</button><button id="gear" aria-pressed="'+(pref('kind')==='Gear')+'">Gear</button></div></div>'+
      '<div class="steps"></div><button class="source" id="source">'+icon('book')+esc(plan?.name||'Choose build')+'</button>';
  const kind=pref('kind')||'Skill';
  const steps=$('road').querySelector('.steps');
  for(const item of list.filter(x=>x.kind===kind)){
    const row=document.createElement('button');
    row.className='step '+(target===item?'chosen':active(item)?'reached':'');
    const note=done(item)?'Reviewed':item.lo==null?'Guide':!data.level?'':active(item)?'Review':item.hi<data.level?'Past':item.lo===future[0]?.lo?'Next':'';
    row.innerHTML='<i></i><span>'+(item.lo!=null?'Lv. '+item.lo:'—')+'</span><b>'+esc(item.name)+'</b><small>'+note+'</small>';
    row.onclick=()=>{if(item.lo==null)return guide();selected=item.key;renderBuild()};
    steps.append(row);
  }
  if(!steps.children.length)steps.textContent='No '+kind.toLowerCase()+' milestones in this plan.';
  $('skills').onclick=()=>{save('kind','Skill');renderBuild()};
  $('gear').onclick=()=>{save('kind','Gear');renderBuild()};
  $('source').onclick=settings;
}
function periods(){
  const select=$('period');
  const latest=data.sessions[0];
  const day=latest?.end.slice(0,10);
  const opts=[new Option(day?date(latest.end)+' · All day':'No sessions','latest')];
  for(const s of data.sessions){
    opts.push(new Option(date(s.start)+' · '+time(s.start)+' – '+(!s.closed&&s===latest&&data.status==='active'?'Now':time(s.end)),s.id));
  }
  if(!opts.some(o=>o.value===period))period='latest';
  select.replaceChildren(...opts);select.value=period;
}
function activity(reset=false){
  const day=data.sessions[0]?.end.slice(0,10);
  const sessions=period==='latest'?data.sessions:data.sessions.filter(s=>String(s.id)===period);
  const events=sessions.flatMap(s=>s.events.slice().reverse()).filter(e=>period!=='latest'||e.t.startsWith(day));
  const count=k=>events.filter(x=>x.kind===k).length;
  const zones=new Set(events.filter(e=>e.code).map(e=>e.code)).size;
  const stats=[['level','+'+count('level'),'Levels'],['death',count('death'),'Deaths'],['area',zones,'Areas']];
  $('stats').innerHTML=stats.map(([k,n,label])=>'<div class="'+k+'">'+icon(k)+'<strong>'+n+'</strong><small>'+label+'</small></div>').join('');
  $('all').setAttribute('aria-pressed',String(!highlights));
  $('key').setAttribute('aria-pressed',String(highlights));
  $('feedTitle').textContent=period==='latest'?'Event log':'Session log';
  const feed=$('feed'),scroll=feed.scrollTop;
  const visible=events.filter(e=>!highlights||['death','level','passive','refund'].includes(e.kind));
  feed.innerHTML=visible.map(e=>{
    const k=e.kind;
    const label=k==='level'?'Reached level '+e.level:k==='death'?'Slain':k==='open'?'Session started':k==='close'?'Session ended':e.name;
    let meta=e.kind==='passive'?'Allocated':e.kind==='refund'?'Refunded':e.act?'Act '+e.act:'';
    if(k==='death'||k==='level'){
      const area=events.slice(events.indexOf(e)+1).find(a=>['open','area'].includes(a.kind));
      meta=area?.name||'';
    }
    return '<div class="event '+k+'" title="'+esc(e.t+' '+(e.code||''))+'"><span>'+icon(e.node?'gem':k==='close'?'end':k)+'</span><b>'+esc(label)+'</b><small>'+esc(meta)+'</small><time>'+time(e.t)+'</time></div>';
  }).join('')||'<p>No '+(highlights?'level-ups or deaths':'events')+' in this period.</p>';
  feed.scrollTop=reset?0:scroll;
}
function dialog(title,html){
  $('dialogTitle').textContent=title;
  $('content').innerHTML=html;
  $('modal').showModal();$('modal').scrollTop=0;
}
function settings(){
  if(!data)return;
  dialog('Tracking settings','<label>Tracked character<select id="players"></select></label><p>The log includes party members. Pin your character to filter level-ups and deaths. Area history follows this game client across characters.</p>'+
    '<label>Reference guide<select id="builds"></select></label><p>These ideas come from Build Planner. They never supply combat stats or change your sequences.</p>'+
    '<button id="apply" class="primary">Save settings</button>');
  const players=$('players'), builds=$('builds');
  for(const [name,cls] of Object.entries(data.players))players.add(new Option(name+(cls?' · '+cls:''),name));
  players.value=data.player;
  builds.add(new Option('First available guide','-'));
  for(const b of data.builds)builds.add(new Option(b.file.replace(/\.build$/i,''),b.file));
  builds.value=plan?.file||'-';
  players.onchange=()=>{builds.value=pref('build.'+players.value)||'-'};
  $('apply').onclick=()=>{
    requested=players.value;save('player',requested);save('build.'+requested,builds.value);
    selected='';version='';$('modal').close();update();
  };
}
function guide(){
  dialog('Build guide','<h3>'+esc(plan.name)+'</h3><p>'+esc(plan.author)+' · '+plan.passives+' passive entries</p>'+
    '<p>These are guide targets. Review marks are personal reminders and do not verify equipped items or gems.</p>'+
    plan.targets.map(t=>'<article><b>'+esc(t.name)+'</b><small>'+t.kind+(t.lo!=null?' · Lv. '+t.lo+'–'+t.hi:'')+'</small><p>'+t.details.map(esc).join(' · ')+'</p></article>').join(''));
}
function info(){
  if(!data)return;
  dialog('Tracking details','<h3>'+esc(statusLabels[data.status])+'</h3><p>'+data.sessions.length+' client sessions indexed. Updates every two seconds while the dashboard is open. The date view follows the newest logged day. Highlights show level-ups and deaths.</p>'+
    '<p>Last named event for '+esc(data.player)+': '+(data.seen?date(data.seen)+' at '+time(data.seen):'unknown')+'. A quiet log does not confirm whether the game is running.</p>'+
    '<p>Journal events and your own experiments stay local. The log cannot confirm equipment or identify the active player. Some areas display internal identifiers.</p>'+
    '<h3>Game log</h3><p>'+esc(data.log)+'</p><h3>Build plans</h3><p>'+esc(data.folder)+'</p>');
}
$('config').innerHTML=icon('settings');$('config').onclick=settings;
$('expand').innerHTML=icon('expand');
$('expand').onclick=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen();
$('close').innerHTML=icon('close');$('close').onclick=()=>$('modal').close();
$('connection').onclick=$('info').onclick=info;
$('period').onchange=e=>{period=e.target.value;activity(true)};
for(const id of ['all','key'])$(id).onclick=()=>{highlights=id==='key';save('filter',id);activity(true)};
window.addEventListener('online',update);
update();setInterval(update,2000);
