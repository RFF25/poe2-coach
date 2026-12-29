'use strict';
(() => {
const M=CombatModel, tag=i=>i?'B':'A', color=i=>i?'b':'a';
const number=(v,places=0)=>v==null?'—':v.toLocaleString('en-US',{maximumFractionDigits:places});
const percent=n=>n==null?'—':(n>0?'+':'')+number(n,1)+'%';
const badge=i=>'<span class="letter '+color(i)+'">'+tag(i)+'</span>';
const lab=$('lab'), modal=$('modal');
let owner=null, db, demo, windowSec, pair, contextLevel, trialToken='', view=location.hash==='#whatif'?'what':location.hash==='#insights'?'insights':location.hash==='#play'?'play':'build';
const L=Learning;
let memory, reviewId='', loading='', saveCount=0;
function storageFailure(reason,body){
  const box=$('storageError');
  box.hidden=false;
  box.textContent=reason+' ';
  if(body){
    const backup=document.createElement('button');
    backup.textContent='Export unsaved copy';
    backup.onclick=()=>Insights.download(body);
    box.append(backup);
  }
}
function persist(){
  const handle=memory,body=JSON.stringify(db);
  if(handle.conflict){storageFailure('Another window saved changes. Export this copy and reload.',body);return false}
  saveCount++;
  $('saved').textContent='Saving experiments…';
  handle.pending=handle.pending.then(async()=>{
    if(handle.conflict)throw Error('Another window saved changes. Export this copy and reload.');
    const response=await fetch(handle.url+'&revision='+handle.revision,{
      method:'PUT',headers:{'Content-Type':'application/json','X-Advisor':'memory'},body,signal:AbortSignal.timeout(10000)});
    if(response.status===409){handle.conflict=true;throw Error('Another window saved changes. Export this copy and reload.')}
    if(!response.ok)throw Error('Local save failed. Export a copy before leaving.');
    handle.revision=(await response.json()).revision;
    handle.failed=false;
    if(memory===handle)$('storageError').hidden=true;
  }).catch(err=>{handle.failed=true;storageFailure(err.message,body)}).finally(()=>{
    if(!--saveCount)$('saved').textContent=handle.failed?'Changes not saved':'Saved locally · '+handle.player;
  });
  return true;
}
window.addEventListener('beforeunload',e=>{if(saveCount||memory?.failed){e.preventDefault();e.returnValue=true}});
function navigate(dest){
  if(!db)return;
  view=dest;
  save('view',dest);
  lab.hidden=dest!=='lab';
  $('what').hidden=dest!=='what';
  $('whatNav').setAttribute('aria-pressed',String(dest==='what'));
  if(dest==='what')WhatIf.show(data.player);
  $('build').hidden=dest!=='build';
  $('buildNav').setAttribute('aria-pressed',String(dest==='build'));
  if(dest==='build')BuildPlan.show();
  $('sells').hidden=dest!=='sells';
  $('sellsNav').setAttribute('aria-pressed',String(dest==='sells'));
  if(dest==='sells')Sells.show();
  $('play').hidden=dest!=='play';
  $('playNav').setAttribute('aria-pressed',String(dest==='play'));
  if(dest==='play')PlayMode.render(data,db);
  $('layout').hidden=dest!=='journal';
  $('insights').hidden=dest!=='insights';
  document.body.classList.toggle('testing',dest!=='journal');
  $('labNav').setAttribute('aria-pressed',String(!lab.hidden));
  $('journalNav').setAttribute('aria-pressed',String(dest==='journal'));
  $('insightsNav').setAttribute('aria-pressed',String(dest==='insights'));
  if(dest==='insights')showInsights();
}
async function refresh(){
  if(!data)return;
  if(owner!==data.player||!db){
    if(loading&&loading===data.player)return;
    if(modal.open)modal.close();
    const player=data.player;
    if(!player){$('lab').hidden=$('insights').hidden=$('layout').hidden=true;owner=null;db=null;$('play').hidden=false;PlayMode.render(data,null);return}
    loading=player;
    $('layout').hidden=lab.hidden=$('insights').hidden=true;
    const url='/api/memory?'+new URLSearchParams({player});
    try{
      if(memory)await memory.pending;
      const r=await fetch(url,{headers:{'X-Advisor':'memory'},cache:'no-store',signal:AbortSignal.timeout(9000)});
      if(!r.ok)throw Error('Cannot load experiments.');
      const result=await r.json();
      if(data.player!==player)return;
      const legacy=result.profile?null:JSON.parse(pref('experiments.v1.'+player)||'null');
      db=L.upgrade(result.profile||legacy);
      owner=player;reviewId='';
      memory={player,url,revision:result.revision,pending:Promise.resolve()};
      $('saved').textContent='Local journal · '+owner;
      if(legacy)persist();
    }catch{
      storageFailure('Could not open the local experiment history. Reload to retry.');
      db=null;return;
    }finally{if(loading===player)loading=''}
    demo=!db.pair.some(Boolean);
    windowSec=db.seconds;
    contextLevel=undefined;
  }
  if(contextLevel!==data.level || !lab.children.length){contextLevel=data.level;draw()}
  navigate(view);
}
$('labNav').onclick=()=>navigate('lab');
$('playNav').onclick=()=>navigate('play');
$('buildNav').onclick=()=>navigate('build');
$('sellsNav').onclick=()=>navigate('sells');
$('whatNav').onclick=()=>navigate('what');
$('insightsNav').onclick=()=>navigate('insights');
$('journalNav').onclick=()=>navigate('journal');
window.addEventListener('journal-ready',refresh);
refresh();

function chart(results){
  const max=Math.max(...results.map(r=>r?.total||0),1);
  const y=v=>Number((186-164*v/max).toFixed(2));
  const x=t=>Number((65+676*t/(windowSec*1000)).toFixed(2));
  const fmt=new Intl.NumberFormat('en-US',{notation:'compact',maximumFractionDigits:1});
  let svg='<svg class="curve" role="img" aria-label="Cumulative expected damage over '+windowSec+' seconds" viewBox="0 0 760 219">';
  for(let i=0;i<=4;i++){
    const top=y(max*i/4),left=x(windowSec*i*250);
    svg+='<path class="rule" d="M65 '+top+'H742"/><text x="54" y="'+(top+4)+'" text-anchor="end">'+fmt.format(max*i/4)+'</text>'+
      '<text x="'+left+'" y="211" text-anchor="middle">'+number(windowSec*i/4,2)+'s</text>';
  }
  for(const [i,r] of results.entries()){
    if(!r)continue;
    const path=r.points.map(([t,v])=>x(t)+' '+y(v)).join(' L');
    svg+='<g class="'+color(i)+'"><path class="line" d="M'+path+'"/><circle cx="741" cy="'+y(r.total)+'" r="4"/></g>';
  }
  return svg+'</svg>';
}
function explain(results){
  if(!results.every(r=>r?.total))return 'Add two sequences with hit or damage-over-time values to compare their timing. You can also run a field test with just a named sequence.';
  const [a,b]=results;
  if(Math.abs(a.total-b.total)<.001)return 'Equal modeled damage in this window. Compare mana cost or try a shorter opening.';
  const lead=Number(b.total>a.total), other=1-lead;
  let sentence=tag(lead)+' deals '+number(M.gap(results[lead].total,results[other].total),1)+'% more in '+windowSec+'s.';
  const compare=windowSec>3?3:10;
  const alt=pair.map(s=>M.simulate(s,compare));
  if(alt[other].total>alt[lead].total)sentence+=' At '+compare+'s, '+tag(other)+' wins by '+number(alt[other].total-alt[lead].total,1)+' damage.';
  else if(results[lead].mana>results[other].mana)sentence+=' It costs '+number(results[lead].mana-results[other].mana,1)+' extra mana.';
  else if(results[lead].mana<results[other].mana)sentence+=' It also saves '+number(results[other].mana-results[lead].mana,1)+' mana.';
  return sentence;
}
function seqCard(seq,i){
  const steps=seq?.steps||[];
  return '<section class="card seq '+color(i)+'"><div class="head"><h3>'+badge(i)+esc(seq?.name||'New sequence')+'</h3>'+
    '<button class="tiny" id="edit'+i+'">'+(demo?'Adapt':seq?'Edit':'Create')+'</button></div>'+
    '<div class="strip">'+(steps.map(s=>'<span>'+esc(s.name)+(s.uses>1?' × '+s.uses:'')+'</span>').join(icon('arrow'))||'<p>Enter skill timings or name a field test.</p>')+'</div>'+
    '<div class="seqfoot"><small>'+(seq?(seq.repeat===-1?'Once':seq.repeat===0?'Repeat all':'Loop from step '+(seq.repeat+1)):'')+'</small>'+
    (seq&&!demo?'<button id="run'+i+'">Test '+tag(i)+' '+icon('arrow')+'</button>':!seq&&pair[1-i]?'<button id="copy'+i+'">Copy '+tag(1-i)+' & edit</button>':'')+'</div></section>';
}
function row(name,values,cls=''){
  return '<div class="metric '+cls+'"><span>'+name+'</span>'+values.map(v=>'<b>'+v+'</b>').join('')+'</div>';
}
function trialsPanel(){
  const e=L.evaluate(db,L.setting(db,data.level,windowSec));
  const sides=e.sides, verdict=L.coach(e,db.threshold);
  return '<section class="card field"><div class="head"><h2>'+icon('clock')+'Field trials</h2><button id="history">History ('+db.trials.length+')</button></div>'+
    (demo?'<p class="prompt">What happens when the boss moves after three seconds? Switch the window above the chart, then try your own attacks.</p><button class="primary" id="begin">Use my skills '+icon('arrow')+'</button>':
     '<p class="target">'+esc(db.target||'No target recorded')+' · '+windowSec+'s ±5% · Lv. '+(data.level??'?')+(db.context?' · '+esc(db.context):'')+'</p>'+
     row('Matched runs',sides.map((s,i)=>tag(i)+' · '+s.n))+
     row('Median DPS',sides.map(s=>number(s.mid,1)))+row('vs. prediction',sides.map(s=>percent(s.bias)))+
     (sides.some(s=>s.forecast!=null)?row('Personal DPS estimate',sides.map(s=>number(s.forecast,1))):'')+
     '<p class="prompt">'+esc(verdict)+'</p><div class="trialButtons">'+pair.map((s,i)=>s?'<button class="tiny" id="test'+i+'">Test '+tag(i)+'</button>':'').join('')+'<button class="tiny" id="review">Insights</button></div>')+'</section>';
}
function draw(){
  pair=demo?M.example():db.pair;
  const results=pair.map(s=>s&&M.simulate(s,windowSec));
  const values=key=>results.map(r=>r?.total?number(r[key],1):'—');
  lab.innerHTML='<div class="labTitle"><h2>Combat lab</h2>'+
    (demo?'<span class="tag">Example numbers</span>':'<span class="mode">My sequences</span>')+
    '<div class="grow"></div>'+(!demo&&pair.some(Boolean)?'<button id="scenario" class="tiny">Scenario & cost</button>':'')+'<button id="explain">How it works</button><button class="tiny" id="mode">'+(demo?'My sequences':'See example')+'</button></div>'+
    '<div class="workbench"><div class="leftPane"><section class="card graph"><div class="head"><h2>Cumulative damage</h2>'+
    '<div class="tabs">'+[3,5,10,20].map(n=>'<button data-seconds="'+n+'" aria-pressed="'+(windowSec===n)+'">'+n+'s</button>').join('')+
    '<label><input type="number" id="window" aria-label="Seconds" min="0.5" max="120" step=".1" value="'+windowSec+'"> s</label></div></div>'+
    '<div class="legend">'+pair.map((s,i)=>'<span>'+badge(i)+esc(s?.name||'Empty')+'</span>').join('')+'</div>'+
    (results.some(r=>r?.total)?chart(results):'<div class="emptyChart"><h2>What do you want to test?</h2><p>Start with one attack. Copy it to B and change one thing.</p><button id="createA" class="primary">'+(pair[0]?'Edit A':'Create sequence A')+'</button></div>')+
    '<div class="insight">'+icon('pulse')+'<span>'+esc(explain(results))+'</span></div></section>'+
    '<div class="sequences">'+pair.map(seqCard).join('')+'</div></div>'+
    '<div class="rightPane"><section class="card forecast"><div class="head"><h2>Prediction</h2><span class="eyebrow">'+windowSec+' seconds</span></div>'+
    row('Single target',[badge(0),badge(1)],'letters')+
    row('Total damage',values('total'),'mainMetric')+row('Average DPS',values('dps'))+
    row('First '+Math.min(3,windowSec)+'s',pair.map((s,i)=>results[i]?.total?number(M.simulate(s,Math.min(3,windowSec)).total,1):'—'))+
    row('Mana spent',results.map(r=>r?number(r.mana,1):'—'))+row('Damage / mana',values('efficiency'))+
    '<button class="details" id="detail">View damage breakdown '+icon('arrow')+'</button></section>'+trialsPanel()+'</div></div>';
  $('mode').onclick=()=>{demo=!demo;windowSec=demo?10:db.seconds;draw()};
  $('explain').onclick=help;
  $('detail').onclick=breakdown;
  $('history').onclick=history;
  if($('scenario'))$('scenario').onclick=()=>scenario();
  if($('review'))$('review').onclick=()=>navigate('insights');
  for(let i=0;i<2;i++){
    $('edit'+i).onclick=()=>edit(i,pair[i]);
    if($('copy'+i))$('copy'+i).onclick=()=>edit(i,{...pair[1-i],name:pair[1-i].name+' variant'});
    for(const id of ['run','test'])if($(id+i))$(id+i).onclick=()=>trial(i);
  }
  if($('begin'))$('begin').onclick=()=>{demo=false;windowSec=db.seconds;draw();if(!pair[0])edit(0)};
  if($('createA'))$('createA').onclick=()=>edit(0,pair[0]);
  function setWindow(value){
    if(value>=.5&&value<=120){
      windowSec=Math.round(value*10)/10;
      if(!demo){db.seconds=windowSec;persist()}
    }
    draw();
  }
  for(const el of lab.querySelectorAll('[data-seconds]'))el.onclick=()=>setWindow(+el.dataset.seconds);
  $('window').onchange=e=>setWindow(+e.target.value);
}
function scenario(entry){
  const c=entry||L.setting(db,data.level,windowSec);
  const saved=L.find(db,c);
  Insights.edit(c,saved,db.threshold,(updated,threshold)=>{
    const next=L.remember(db,updated);
    Object.assign(next,updated);
    if(!entry){db.context=updated.context;db.target=updated.target}
    db.threshold=threshold;
    persist();draw();navigate(view);
  },db.scenarios);
}
function showInsights(){
  Insights.render({db,data,reviewId,history,scenario,
    pick:id=>{reviewId=id;showInsights()},
    note:(id,text)=>{db.reviews[id]=text;persist();showInsights()},
    open:(c,seconds)=>{
      if(seconds){db.seconds=seconds;persist()}
      if(c){
        if(db.pair.some(Boolean)&&JSON.stringify(c.pair)!==JSON.stringify(db.pair)&&
          !confirm('Replace both working slots with these saved sequences?'))return;
        db.pair=structuredClone(c.pair);db.target=c.target;db.context=c.context||'';
        db.seconds=c.seconds;persist();
      }
      demo=false;windowSec=db.seconds;draw();navigate('lab');
      if(!db.pair[0])edit(0);
    }});
}
function help(){
  dialog('How to run a fair test',
    '<h3>1 · Choose the opening</h3><p>Try three seconds for a short opening or ten for sustained contact. Count setup, movement and recovery. Add a zero-damage step for a dodge or pause.</p>'+
    '<h3>2 · Change one thing</h3><p>Copy A into B and swap a support, reorder skills or add setup. Enter stats for each version. Use the same target assumptions throughout. Give different gear or passive setups distinct names.</p>'+
    '<h3>3 · Measure a solo attempt</h3><p>Time a single uninterrupted boss counter. Start at zero or subtract a known initial reading. Stop before a reset, an immunity phase or another player’s hit. If the number disappears, discard that attempt.</p>'+
    '<h3>4 · Compare like with like</h3><p>The field panel groups identical saved sequences by character, level, exact target label and duration within 5% of the selected window. Try three runs each. Measured DPS includes downtime. A gap can reflect missed attacks, mitigation or inaccurate timing.</p>'+
    '<h3>What the model counts</h3><p>Enter effective non-critical damage per connected hit after defenses. If your average already includes crits and misses, keep crit at 0% and hit chance at 100%. Never enter DPS as hit damage. Use game skill details or a configured Path of Building calculation.</p>'+
    '<p>Each use costs mana at the start. All hits land together at completion. The strongest active boost applies to later hits through its endpoint. One non-stacking damage-over-time effect deals the highest active DPS. The model assumes these effects always apply. There is no automatic gear, cooldown, ailment, charge or passive calculation.</p>');
}
function breakdown(){
  dialog('What contributes damage',pair.map((s,i)=>{
    if(!s)return '';
    const r=M.simulate(s,windowSec);
    return '<h3>'+tag(i)+' · '+esc(s.name)+'</h3><p>'+number(r.direct,1)+' from hits + '+number(r.overtime,1)+' over time · '+r.actions+' completed uses</p>'+
      s.steps.map((a,k)=>'<article><b>'+esc(a.name)+'</b><small>'+number(r.byStep[k],1)+' damage</small><p>'+a.uses+' × '+a.seconds+'s'+(a.boost?' · +'+a.boost+'% to later hits for '+a.uptime+'s':'')+'</p></article>').join('');
  }).join('')+'<p>Boosted damage is credited to the skill that lands the hit. Incomplete actions still spend mana.</p>');
}

function edit(i,source){
  const seq=structuredClone(source||M.blank('Sequence '+tag(i)));
  const samples=db.trials.filter(r=>r.completed&&!r.excluded&&r.level===data.level&&(r.context||'')===db.context);
  const skillNames=[...new Set([...data.builds.flatMap(b=>b.targets.filter(t=>t.kind==='Skill').map(t=>t.name)),...db.pair.flatMap(s=>s?s.steps.map(x=>x.name):[])])];
  dialog('Edit sequence '+tag(i),'<form id="editor">'+
    (demo?'<p class="attention">Illustrative values. Replace them with your stats. Saving writes only slot '+tag(i)+' in My sequences.</p>':'')+
    '<label>Setup name<input required id="seqName" maxlength="64" value="'+esc(seq.name)+'"></label>'+
    '<p>Use seconds per action and average non-critical damage per hit after defenses. Leave damage at zero for timing-only tests. Suggested names are optional.</p>'+
    '<datalist id="known">'+skillNames.map(n=>'<option value="'+esc(n)+'"></option>').join('')+'</datalist>'+
    (samples.length?'<label>Build from a solo measurement<select id="sample"><option value="">Choose a run to add a step…</option>'+
    samples.map((r,k)=>'<option value="'+k+'">'+esc(r.seq.steps[0].name)+' · '+esc(r.target)+' · '+number(r.actual/r.completed,2)+' / use · '+esc(new Date(r.at).toLocaleString())+'</option>').join('')+'</select></label>':'')+
    '<div id="blocks"></div><button type="button" class="tiny" id="addStep">+ Add step</button>'+
    '<label>After the last step<select id="repeat"></select></label>'+
    '<p id="editError" class="problem" role="alert"></p><div class="actions"><button class="primary">Save sequence</button><button type="button" id="back">Cancel</button></div></form>');
  modal.classList.add('wide');
  function blocks(){
    $('blocks').innerHTML=seq.steps.map((s,k)=>{
      const input=(key,label)=>{
        const [min,max]=M.limits[key];
        return '<label>'+label+'<input data-field="'+key+'" type="number" required min="'+min+'" max="'+max+'" step="'+(['hits','uses'].includes(key)?1:'any')+'" value="'+s[key]+'"></label>';
      };
      return '<fieldset><div class="head"><strong>Step '+(k+1)+'</strong><div class="tabs">'+
        (k?'<button type="button" data-up="'+k+'">Move up</button>':'')+
        (seq.steps.length>1?'<button type="button" data-remove="'+k+'">Remove</button>':'')+'</div></div>'+
        (s.sample?'<p>Based on '+esc(s.source)+' · '+esc(new Date(s.sample).toLocaleString())+'. One effective hit per use already includes misses, crits and mitigation. Keep those multipliers neutral.</p>':'')+
        '<div class="formgrid"><label class="skillName">Skill or pause<input data-field="name" list="known" required maxlength="64" placeholder="Enter a name" value="'+esc(s.name)+'"></label>'+
        input('seconds','Seconds / use')+input('uses','Uses')+input('hit','Damage / hit')+input('mana','Mana / use')+'</div>'+
        '<details'+(s.boost||s.dot||s.crit||s.hits!==1||s.chance!==100?' open':'')+'><summary>Hits, criticals, timed effects</summary><div class="extras">'+
        input('hits','Hits / use')+input('chance','Hit chance %')+input('crit','Crit chance %')+input('bonus','Extra crit %')+
        input('dot','Ongoing DPS')+input('duration','Duration (s)')+input('boost','Later hits +%')+input('uptime','Boost (s)')+
        '</div><p>Extra crit 100% means double damage on a crit. Ongoing DPS and boosts begin after the action. Only the strongest of each applies, even if refreshed. Enter effective values assuming guaranteed application.</p></details></fieldset>';
    }).join('');
    const repeat=$('repeat');
    repeat.replaceChildren(new Option('Stop attacking','-1'),...seq.steps.map((s,k)=>new Option(k?'Repeat from step '+(k+1):'Repeat all steps',k)));
    repeat.value=seq.repeat;
    repeat.onchange=()=>{seq.repeat=+repeat.value};
    $('blocks').querySelectorAll('fieldset').forEach((el,k)=>{
      el.oninput=e=>{
        const key=e.target.dataset.field;
        if(key)seq.steps[k][key]=key==='name'?e.target.value:e.target.valueAsNumber;
      };
    });
    for(const b of $('blocks').querySelectorAll('[data-remove]'))b.onclick=()=>{
      const k=+b.dataset.remove;
      seq.steps.splice(k,1);
      if(k<seq.repeat||seq.repeat===seq.steps.length)seq.repeat--;
      blocks();
    };
    for(const b of $('blocks').querySelectorAll('[data-up]'))b.onclick=()=>{
      const k=+b.dataset.up;
      [seq.steps[k-1],seq.steps[k]]=[seq.steps[k],seq.steps[k-1]];
      blocks();
    };
    $('addStep').disabled=seq.steps.length>=24;
    if($('sample'))$('sample').disabled=seq.steps.length>=24;
  }
  blocks();
  if($('sample'))$('sample').onchange=e=>{
    if(e.target.value==='')return;
    const s=M.fromTrial(samples[+e.target.value]);
    if(seq.steps.length===1&&!seq.steps[0].name)seq.steps[0]=s;
    else seq.steps.push(s);
    e.target.value='';blocks();
    $('blocks').lastElementChild.scrollIntoView({block:'nearest'});
  };
  $('addStep').onclick=()=>{seq.steps.push(M.step());blocks();$('blocks').lastElementChild.querySelector('input').focus()};
  $('back').onclick=()=>modal.close();
  $('editor').onsubmit=e=>{
    e.preventDefault();
    seq.name=$('seqName').value.trim();
    try{M.validate(seq)}catch(err){$('editError').textContent=err.message;return}
    db.pair[i]=seq;
    db.seconds=windowSec;
    demo=false;
    persist();modal.close();draw();
  };
}
function history(){
  dialog('Experiment history','<p>Snapshots for '+esc(owner)+'. Load an old setup into either slot to compare it with your current idea. Excluded runs stay in history.</p><div id="past"></div>');
  modal.classList.add('wide');
  function list(){
    $('past').innerHTML=db.trials.map((r,k)=>
      '<article><div class="head"><h3>'+badge(r.i)+esc(r.seq.name)+'</h3><small>'+esc(new Date(r.at).toLocaleString())+'</small></div>'+
      '<p>'+esc(r.target)+' · Lv. '+(r.level??'?')+' · '+r.seconds+'s · '+esc(r.area||'Unknown area')+' · '+esc(r.context||'Default setup')+(r.excluded?' · Excluded':'')+'</p>'+
      '<b>'+number(r.actual,1)+' measured · '+number(r.dps,1)+' DPS</b> &nbsp; '+number(r.expected,1)+' predicted ('+percent(r.gap)+')'+
      (r.completed?'<p>'+r.completed+' uses · '+number(r.actual/r.completed,2)+' damage per use · '+number(r.seconds/r.completed,3)+'s per use</p>':'')+
      '<p>'+esc(r.note)+'</p><details><summary>Setup and readings</summary><p>'+number(r.start)+' → '+number(r.finish)+' · '+(r.seq.repeat<0?'No repeat':'Repeat from step '+(r.seq.repeat+1))+'</p>'+
      r.seq.steps.map(s=>'<p>'+esc(s.name)+' · '+s.uses+' × '+s.seconds+'s · '+s.hits+' × '+s.hit+' per hit · '+s.mana+' mana</p>').join('')+'</details>'+
      '<div class="actions"><button data-exclude="'+k+'">'+(r.excluded?'Reinstate':'Exclude')+'</button><button data-restore="'+k+'" data-slot="0">Load A</button><button data-restore="'+k+'" data-slot="1">Load B</button></div></article>'
    ).join('')||'<p>No field trials yet. Choose a sequence and log a boss attempt.</p>';
    for(const b of $('past').querySelectorAll('[data-exclude]'))b.onclick=()=>{
      const r=db.trials[b.dataset.exclude];r.excluded=!r.excluded;persist();list();draw();navigate(view);
    };
    for(const b of $('past').querySelectorAll('[data-restore]'))b.onclick=()=>{
      const r=db.trials[b.dataset.restore],slot=+b.dataset.slot;
      if(db.pair[slot]&&!confirm('Replace sequence '+tag(slot)+' with this saved setup?'))return;
      db.pair[slot]=structuredClone(r.seq);db.target=r.target;db.context=r.context||'';
      windowSec=db.seconds=r.window||Math.max(.5,Math.round(r.seconds*10)/10);
      demo=false;persist();modal.close();draw();navigate('lab');
    };
  }
  list();
  if(db.trials.length){
    const btn=document.createElement('button');btn.className='tiny';btn.textContent='Export JSON';
    btn.onclick=()=>{
      const url=URL.createObjectURL(new Blob([JSON.stringify(db,null,2)],{type:'application/json'}));
      const link=document.createElement('a');link.href=url;link.download='combat-trials.json';link.click();
      setTimeout(()=>URL.revokeObjectURL(url),1000);
    };
    $('past').before(btn);
  }
}
async function api(action,token='',images=false){
  const r=await fetch('/api/trial/'+action+'?'+new URLSearchParams({token,images}),{
    method:'POST',headers:{'X-Advisor':'trial'},signal:AbortSignal.timeout(5000)});
  if(!r.ok)throw Error((await r.json()).detail||'Timer unavailable');
  return r.json();
}
let trialId=0;
function cancelTimer(){
  trialId++;
  const token=trialToken;trialToken='';
  if(token)api('cancel',token).catch(()=>{});
}
modal.addEventListener('close',()=>{modal.classList.remove('wide');cancelTimer()});
window.addEventListener('pagehide',cancelTimer);
function trial(i){
  const seq=structuredClone(pair[i]), level=data.level;
  const session=data.status==='active'?data.sessions[0]?.start:null;
  const area=session?data.area.name:null;
  dialog('Field trial '+tag(i)+' · '+seq.name,
    '<form id="trialForm"><p>Use one uninterrupted solo boss counter. Keep the same phase and gear. Discard a run if the counter resets or another source contributes.</p>'+
    '<div class="trialMeta"><label>Boss and phase<input id="target" required maxlength="100" value="'+esc(db.target)+'" placeholder="Name the target and phase"></label>'+
    '<label>Gear / patch label<input id="context" maxlength="80" value="'+esc(db.context)+'" placeholder="Default setup"></label></div>'+
    '<div class="timerBox"><div class="head"><span class="eyebrow" id="timerLabel">Goal · '+windowSec+'s</span><b id="timer">0.00s</b></div>'+
    '<label class="consent"><input id="images" type="checkbox"> Include a boss-bar snapshot per F8 press</label>'+
    '<p>Optional. F8 starts and stops the clock with PoE2 in front. When checked, each press reads the upper middle of the game once. Images stay in memory. No keys are sent to PoE2.</p>'+
    '<button type="button" class="tiny" id="arm">Arm F8</button><p id="timerError" class="problem"></p></div>'+
    '<div id="frames"></div><div class="readings"><label>Start damage<input type="number" id="startValue" required min="0" max="100000000000000" value="0"></label>'+
    '<label>End damage<input type="number" id="endValue" required min="0" max="100000000000000" placeholder="Reading"></label>'+
    '<label>Elapsed (s)<input type="number" id="elapsed" required min=".05" max="120" step="any" placeholder="'+windowSec+'"></label></div>'+
    (seq.steps.length===1?'<details><summary>Measure this skill for future combos</summary><label>Completed uses, including misses<input id="completed" type="number" min="1" max="1000" placeholder="Optional"></label><p>For an uninterrupted single-skill run only. Avoid lingering effects and other damage. The editor can reuse damage and time per use at this level. Validate on a separate run against the same target.</p></details>':'')+
    '<div class="trialMeta"><label>What got in the way?<select id="friction"><option value="">Not recorded</option><option value="clean">Nothing</option>'+Object.entries(L.labels).map(([k,v])=>'<option value="'+k+'">'+v+'</option>').join('')+'</select></label>'+
    '<label>Notes<input id="note" maxlength="400" placeholder="Anything else?"></label></div>'+
    '<p id="preview" aria-live="polite">Enter readings and actual elapsed time, or arm the timer.</p>'+
    '<div class="actions"><button class="primary" id="record">Save trial</button><button type="button" id="cancelRun">Cancel</button></div></form>');
  modal.classList.add('wide');
  const form=$('trialForm');
  function readings(){
    const seconds=$('elapsed').valueAsNumber,start=$('startValue').valueAsNumber,finish=$('endValue').valueAsNumber;
    return {seconds,start,finish,...M.measure(seq,seconds,start,finish)};
  }
  function preview(){
    if(!$('elapsed').value||!$('endValue').value){$('preview').textContent='Enter readings and elapsed time.';return}
    try{
      const m=readings();
      $('preview').textContent=number(m.actual)+' measured · '+number(m.dps,1)+' DPS · '+
        (m.expected?number(m.expected,1)+' predicted ('+percent(m.gap)+')':'No damage prediction')+
        (Math.abs(m.seconds-windowSec)>windowSec*.05?' · Outside selected window. Saved to history only.':'');
    }catch(e){$('preview').textContent=e.message}
  }
  form.oninput=preview;
  function armed(b){
    $('images').disabled=$('record').disabled=b;
    $('arm').textContent=b?'Disarm F8':'Arm F8';
    if(!b)$('timerLabel').textContent='Goal · '+windowSec+'s';
  }
  $('arm').onclick=async()=>{
    if($('images').disabled){cancelTimer();armed(false);return}
    const id=++trialId;
    armed(true);
    $('frames').replaceChildren();$('timerError').textContent='';
    $('timer').textContent='0.00s';$('elapsed').value='';$('endValue').value='';preview();
    try{
      const a=await api('arm','',$('images').checked);
      if(id!==trialId){await api('cancel',a.id);return}
      trialToken=a.id;
      if(a.error)throw Error(a.error);
      $('timerLabel').textContent='F8 in game to start';
      while(id===trialId){
        await new Promise(resolve=>setTimeout(resolve,120));
        if(id!==trialId)return;
        const st=await api('status',a.id);
        if(id!==trialId)return;
        if(st.error)throw Error(st.error);
        $('timer').textContent=st.seconds.toFixed(2)+'s';
        if(st.count===1)$('timerLabel').textContent=st.seconds>=windowSec?'F8 · Stop now':'F8 to stop · '+windowSec+'s goal';
        if(st.count!==2)continue;
        const result=await api('finish',a.id);
        if(id!==trialId)return;
        trialToken='';
        $('elapsed').value=result.seconds;
        $('timerError').textContent=result.message;
        result.frames.forEach((frame,j)=>{
          if(!frame)return;
          const image=new Image();
          image.alt=(j?'End':'Start')+' boss bar';image.src='data:image/png;base64,'+frame;
          const label=document.createElement('small');label.textContent=image.alt+' · Click to enlarge';
          image.onclick=()=>image.classList.toggle('zoom');
          $('frames').append(label,image);
        });
        armed(false);preview();return;
      }
    }catch(e){
      if(id===trialId){cancelTimer();armed(false);$('timerError').textContent=e.message+'. Manual entry is available.'}
    }
  };
  $('cancelRun').onclick=()=>modal.close();
  form.onsubmit=e=>{
    e.preventDefault();
    if($('record').disabled)return;
    try{
      const target=$('target').value.trim();
      if(!target)throw Error('Enter a boss and phase.');
      if(data.level!==level)throw Error('Your level changed. Reopen the trial with the new level.');
      const context=$('context').value.trim();
      const r={...readings(),seq,i,target,level,area,session,context,window:windowSec,
        friction:$('friction').value,note:$('note').value,at:new Date().toISOString()};
      if($('completed')?.value){r.completed=$('completed').valueAsNumber;M.fromTrial(r)}
      db.target=target;db.context=context;
      L.remember(db,L.setting(db,level,windowSec));
      db.trials.unshift(r);
      if(!persist()){db.trials.shift();return}
      modal.close();draw();
    }catch(err){$('preview').textContent=err.message}
  };
}
})();
