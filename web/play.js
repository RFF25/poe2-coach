'use strict';
const PlayMode=(()=>{
  const stamp=t=>new Date(t).getTime();
  const duration=ms=>{
    const s=Math.max(0,Math.floor(ms/1000));
    return [Math.floor(s/3600),Math.floor(s/60)%60,s%60].map(x=>String(x).padStart(2,'0')).join(':');
  };
  function analyze(sessions){
    const history=new Map(),changes=[],recent=[],past=[];
    let current;
    for(const [index,s] of sessions.entries()){
      const stats={s,levels:0,deaths:0,changes:0,areas:new Set(),route:[],hits:[],zone:null};
      for(const e of s.events){
        if(e.kind==='area'){
          stats.zone=e;stats.areas.add(e.code);
          if(stats.route.at(-1)?.code!==e.code)stats.route.push(e);
        }
        if(e.kind==='passive'||e.kind==='refund'){
          stats.changes++;
          changes.push(e);
        }
        if(e.kind==='level')stats.levels++;
        if(e.kind==='death'){
          stats.deaths++;
          stats.hits.push({...e,area:stats.zone});
        }
        if(index===0)recent.push({...e,where:stats.zone?.name});
      }
      if(!index)current=stats;
      else if(stats.levels||stats.deaths)past.push(stats);
      for(const hit of stats.hits)if(hit.area){
        const a=hit.area;
        if(!history.has(a.code))history.set(a.code,{name:a.name,n:0,last:hit.t});
        const entry=history.get(a.code);
        entry.n++;
        if(hit.t>entry.last)entry.last=hit.t;
      }
    }
    if(!current)return null;
    const code=current.zone?.code;
    const here=current.hits.filter(h=>code&&h.area?.code===code);
    const cluster=here.filter(h=>stamp(here.at(-1).t)-stamp(h.t)<=600000);
    const ranked=[...history.values()].sort((a,b)=>b.n-a.n||b.last.localeCompare(a.last));
    return {current,here,cluster,ranked,prior:(history.get(code)?.n||0)-here.length,
      recent:recent.reverse(),changes:changes.sort((a,b)=>b.t.localeCompare(a.t)),past};
  }
  function deadliest(hits){
    const places=new Map();
    for(const h of hits)if(h.area)places.set(h.area.code,{name:h.area.name,n:(places.get(h.area.code)?.n||0)+1});
    return [...places.values()].sort((a,b)=>b.n-a.n)[0];
  }
  let timer;
  function render(data,db){
    clearInterval(timer);
    const root=$('play'), info=analyze(data.sessions);
    if(!info){root.textContent='Listening for your first game session.';return}
    const {current:c,here,prior,cluster,ranked,changes,recent,past}=info;
    const ended=c.s.closed,zone=c.zone,spot=ranked[0];
    const town=zone&&(/town|hideout/i.test(zone.code));
    let title=ended?'Session complete':town?'In town':zone?'Exploring '+zone.name:'Waiting for an area';
    let tip=zone?'First recorded visit this session.':'Area tracking starts on the next zone load.';
    const worst=deadliest(c.hits);
    if(ended){
      tip=worst?.n>1?worst.n+' of your '+c.deaths+' deaths were at '+worst.name+'. Check your weakest defence before going back.':'Your session is saved. Play Mode will pick up the next launch.';
    }
    else if(cluster.length>=2&&recent[0]&&stamp(recent[0].t)-stamp(cluster.at(-1).t)<=600000){
      title=cluster.length+' deaths within ten minutes';
      tip='The survival check shows your weakest defence and the first piece to replace. The log cannot identify what killed you.';
    }else if(here.length||prior){
      tip=here.length+' deaths here this session and '+prior+' in earlier sessions. Check your weakest defence before pushing on.';
    }else if(town&&spot){
      title='Back at '+zone.name;
      tip=spot.name+' has the most recorded deaths for '+data.player+' ('+spot.n+'). Town is a good time to act on the survival check.';
    }else if(zone)tip='Area level '+zone.level+' · Visits this session: '+c.route.filter(a=>a.code===zone.code).length+'. No deaths recorded here for the pinned character.';
    const latest=changes[0];
    const takeaway=db&&data.sessions.map(s=>db.reviews[s.start]).find(Boolean);
    const row=(e,label,meta,k)=>'<div class="event '+k+'"><span>'+icon(k)+'</span><b>'+esc(label)+'</b><small>'+esc(meta)+'</small><time>'+time(e.t)+'</time></div>';
    const event=e=>{
      switch(e.kind){
        case 'area':return row(e,e.name,e.act?'Act '+e.act:'','area');
        case 'death':return row(e,'Slain',e.where,'death');
        case 'level':return row(e,'Level '+e.level,e.where,'level');
        case 'open':return row(e,'Client opened','','open');
        case 'close':return row(e,'Client closed','','end');
        default:return row(e,e.name,e.kind==='refund'?'Refunded':'Allocated','gem');
      }
    };
    const metric=(n,l)=>'<div><strong>'+n+'</strong><small>'+l+'</small></div>';
    const compare=past.slice(0,5);
    const median=k=>CombatModel.median(compare.map(x=>x[k]));
    root.innerHTML='<div class="labTitle"><h2>Play mode</h2><span class="mode">Automatic journal</span><div class="grow"></div><button id="observed">What’s tracked?</button></div>'+
      '<div class="insightGrid"><div class="insightStack"><section class="card advice"><div class="head"><span class="eyebrow">'+icon('pulse')+(ended?'Review':'Session focus')+'</span><small>Elapsed &nbsp; <b id="elapsedPlay"></b></small></div><h2>'+esc(title)+'</h2><p>'+esc(tip)+'</p>'+
      (takeaway?'<p class="memo">'+esc(takeaway)+'</p>':'')+
      '<div class="miniStats">'+metric('+'+c.levels,'Levels')+metric(c.deaths,'Deaths')+metric(c.areas.size,'Areas')+metric(c.changes,'Tree changes')+'</div>'+
      (compare.length?'<small>Session medians across '+compare.length+' previous sessions with named events · Level-ups '+median('levels')+' · Deaths '+median('deaths')+'</small>':'')+'</section>'+
      '<section class="card"><div class="head"><h2>'+icon('clock')+'Session timeline</h2><button id="toJournal">Full journal</button></div><div class="autoRows">'+recent.slice(0,20).map(event).join('')+'</div></section>'+
      '<section class="card"><h2>'+icon('gem')+'Passive changes</h2><p>From this client across characters · latest first</p><div class="autoRows">'+
      (latest?changes.slice(0,5).map(e=>row(e,e.name,(e.kind==='refund'?'Refunded':'Allocated')+' · '+e.t.slice(5,10),'gem')).join(''):'Waiting for an allocation or refund.')+'</div></section>'+
      '</div>'+
      '<div class="insightStack"><section class="card" id="survival"></section>'+
      '<section class="card"><div class="head"><h2>'+icon('area')+'Deaths by area</h2><button id="toInsights">Insights</button></div><p>'+esc(data.player||'Pinned character')+' · all recorded sessions</p>'+
      (ranked.slice(0,5).map(a=>'<div class="risk"><span>'+esc(a.name)+'</span><meter min="0" max="'+spot.n+'" value="'+a.n+'"></meter><b>'+a.n+'</b></div>').join('')||'<p>No deaths linked to an area.</p>')+
      '</section></div></div><p class="limits">Session details come from the log. Gear and defences come from your last Path of Building save. Elapsed time includes idle time.</p>';
    function tick(){
      const end=ended||data.error?stamp(c.s.end):Date.now();
      $('elapsedPlay').textContent=duration(end-stamp(c.s.start));
    }
    Survival.mount();
    tick();if(!ended)timer=setInterval(tick,1000);
    $('toInsights').onclick=()=>$('insightsNav').click();
    $('toJournal').onclick=()=>$('journalNav').click();
    $('observed').onclick=()=>dialog('Automatic observation','<p>Play Mode reads local Client.txt every two seconds. It saves session boundaries, area loads, level-ups, deaths and passive changes. Chat is skipped. No screen, clipboard, gameplay input or microphone monitoring.</p><p>The pinned name filters deaths and levels. Areas and passive changes belong to the client. These records cannot prove which character is active or reconstruct a complete tree.</p><p>Area totals count deaths, not risk per visit. Suggested experiments are hypotheses. Combat Lab measurements remain separate.</p>');
  }
  return {render,analyze,deadliest};
})();
if(typeof module!=='undefined')module.exports=PlayMode;
