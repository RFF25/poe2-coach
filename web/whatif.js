'use strict';
const WhatIf=(()=>{
  let owner,source='',file='',files=[],state=null,request=0,pins=[],timer,scored='';
  const enemy=()=>pref('enemy.'+data.player)||'boss';
  // A new zone or act changes the enemy, so results scored against the old one are out of date.
  const scene=()=>JSON.stringify([data.scene?.level,data.scene?.act,enemy()]);
  const num=v=>v==null?'—':v.toLocaleString('en-US',{maximumFractionDigits:2});
  function show(player){
    if(owner===player&&$('snapshot'))return;
    owner=player;source='';file='';state=null;request++;
    $('what').innerHTML='<div class="labTitle"><h2>Support comparison</h2><span class="mode">PoB 2 · 0.26.0</span><div class="grow"></div><button id="refreshBuild">Refresh saves</button></div>'+
      '<div class="card"><div class="selectors"><label>Snapshot<select id="snapshot"></select></label><label>Active skill<select id="activeSkill"></select></label><label>Support to replace<select id="supportSlot"></select></label><label>Score against<select id="enemy"></select></label></div>'+
      '<p id="scoredAgainst"></p>'+
      '<p id="snapshotInfo"></p><div id="importGuide"><h2>Bring in '+esc(owner)+'</h2><ol><li>Run <b>Open Path of Building.cmd</b> in the project folder.</li><li>In Import/Export Build, authorize with Path of Exile. Choose '+esc(owner)+' and import both the passive tree and items &amp; skills.</li><li>Save as <b>'+esc(owner)+'</b>. This panel checks for new saves every five seconds.</li></ol><p>After changing equipment, reimport and save again. The Advisor never needs your password or account token.</p><button class="primary" id="demoSwap">Explore a sample swap</button></div>'+
      '<section id="batch" hidden><div class="head"><h2>All skills</h2><select id="tier" aria-label="Highest available support tier"></select></div><div id="plan"></div><p>Reimport Items and Skills in PoB, refresh Passive Tree and Jewels if changed, then save. The local comparison updates automatically. The game itself does not update this file.</p></section>'+
      '<p id="swapStatus" role="status"></p><section id="results" hidden><div class="head"><h2>Damage per second</h2><input type="search" id="filterGems" placeholder="Find a support…" aria-label="Find a support"></div>'+
      '<p>Pin up to two candidates. Totals use the enemy chosen above and your other saved PoB settings. Conditional effects, resource costs and tradeoffs can change the ranking.</p>'+
      '<div class="swapScroll"><table><thead><tr><th>Support</th><th>Hit DPS</th><th>Bleed DPS</th><th>Combined DPS</th><th>Change</th><th>Mana cost</th><th>Uses/s</th></tr></thead><tbody id="swapRows"></tbody></table></div>'+
      '<p id="caveat"></p></section></div>';
    $('refreshBuild').onclick=()=>scan(true);
    $('enemy').replaceChildren(new Option('Boss in my area','boss'),new Option('Normal monsters in my area','normal'),new Option('Enemy set in Path of Building','pob'));
    $('enemy').value=enemy();
    $('enemy').onchange=()=>{save('enemy.'+owner,$('enemy').value);scan(true)};
    $('tier').replaceChildren(...[1,2,3,4,5].map(n=>new Option('Up to tier '+n,n)));
    $('tier').value=pref('tier.'+owner)||'2';
    $('tier').onchange=()=>{save('tier.'+owner,$('tier').value);batch()};
    $('snapshot').onchange=e=>select(e.target.value);
    $('demoSwap').onclick=()=>select('sample');
    $('activeSkill').onchange=e=>calculate(+e.target.value,0);
    $('supportSlot').onchange=e=>calculate(+$('activeSkill').value,+e.target.value);
    $('filterGems').oninput=rows;
    clearInterval(timer);timer=setInterval(()=>{if(!$('what').hidden)scan()},5000);scan(true);
  }
  async function scan(force=false){
    const who=owner;
    try{
      const r=await fetch('/api/snapshots',{cache:'no-store'});
      if(!r.ok)throw Error();
      const list=await r.json();
      if(owner!==who)return;
      const preferred=list.find(f=>f.name.toLowerCase()===who.toLowerCase());
      const next=list.find(f=>file&&f.name===file)||preferred;
      const moved=scored!==scene();
      if(force||moved||JSON.stringify(files)!==JSON.stringify(list)){
        scored=scene();
        files=list;
        $('snapshot').replaceChildren(new Option('Choose a saved character',''),...files.map(f=>new Option(f.name,f.id)),new Option('Example · Fireball','sample'));
        const id=next?.id||(source==='sample'?'sample':'');
        $('snapshot').value=id;
        if(id!==source||force||moved)select(id);
      }
    }catch{$('swapStatus').textContent='Unable to list local saves. Retrying…'}
  }
  function select(id){
    request++;source=id;
    const meta=files.find(f=>f.id===id);
    file=meta?.name||'';
    $('snapshot').value=id;
    $('importGuide').hidden=!!meta;
    $('batch').hidden=!meta;
    if(meta)batch();
    $('snapshotInfo').textContent=meta?'Saved '+new Date(meta.saved).toLocaleString()+' · File snapshot · Reimport in PoB to update equipment.':id?'Example numbers only · This is not your character.':'No character selected.';
    $('results').hidden=true;
    $('activeSkill').replaceChildren();$('supportSlot').replaceChildren();
    $('swapStatus').textContent='';$('scoredAgainst').textContent='';
    if(id)calculate(0,0);
  }
  let batchRequest=0;
  async function batch(){
    const id=++batchRequest,uid=source,tier=$('tier').value;
    $('plan').textContent='Testing support combinations across the saved loadout…';
    try{
      const response=await fetch('/api/compare?'+new URLSearchParams({uid,group:-1,slot:tier,enemy:enemy()}),{headers:{'X-Advisor':'compare'},cache:'no-store'});
      const r=await response.json();
      if(uid!==source||id!==batchRequest)return;
      if(!response.ok)throw Error(r.detail);
      const color=['Strength','Dexterity','Intelligence'];
      const budget=r.used?color.map((name,i)=>name+' '+r.used[i]*5+' / '+r.stats[i]).join(' · '):'No complete plan fits the support budget.';
      $('plan').innerHTML='<p class="gain">Lv. '+r.level+' · '+budget+'</p>'+
        '<div class="swapScroll"><table><thead><tr><th>Skill</th><th>Current supports</th><th>Damage plan</th><th>Current</th><th>Plan DPS</th><th>Gain</th></tr></thead><tbody>'+
        r.groups.map(g=>{
          const v=g.pick,base=g.base,ok=v&&!v.keep&&base>0;
          const current=g.slots.map(x=>x.name).join(' + ')||'None';
          const suggestion=g.error?'Check in PoB':!g.tested?'Keep · no damage score':!v?'Check budget':ok?v.names.join(' + '):'Keep current';
          return '<tr><td><button data-group="'+g.id+'">'+esc(g.name)+'</button></td><td>'+esc(current)+'</td><td>'+esc(suggestion)+'</td><td>'+num(base||null)+'</td><td>'+num(ok?v.total:null)+'</td><td class="gain">'+(ok?'+'+num(100*(v.total/base-1))+'%':'—')+'</td></tr>';
        }).join('')+'</tbody></table></div><p>Estimates per skill, weighted equally. Tests shortlisted standard supports in the first two sockets. Assumes two available sockets and enough copies. Utility, uptime and cross-skill effects need review. Zero scores are left unchanged.</p>';
      for(const b of $('plan').querySelectorAll('button'))b.onclick=()=>{calculate(+b.dataset.group,0);$('swapStatus').scrollIntoView({block:'center'})};
    }catch(err){if(id===batchRequest)$('plan').textContent=err.message}
  }
  async function calculate(group,slot){
    const serial=++request;
    $('swapStatus').textContent='Calculating support swaps locally…';
    $('results').hidden=true;
    $('supportSlot').disabled=true;
    try{
      const response=await fetch('/api/compare?'+new URLSearchParams({uid:source,group,slot,enemy:enemy()}),{headers:{'X-Advisor':'compare'},cache:'no-store'});
      const r=await response.json();
      if(serial!==request)return;
      if(!response.ok)throw Error(r.detail);
      state=r;pins=[];
      $('scoredAgainst').textContent='Scored against: '+Survival.enemy(r);
      $('activeSkill').replaceChildren(...r.groups.map(g=>new Option(g.name+' · Lv. '+g.level,g.id)));
      $('activeSkill').value=r.group;
      const selected=r.groups.find(g=>g.id===r.group);
      $('supportSlot').replaceChildren(...selected.slots.map(s=>new Option(s.name+(s.enabled?'':' (disabled)'),s.id)),new Option('Add hypothetical socket',r.add));
      $('supportSlot').value=r.slot;
      $('filterGems').value='';
      $('swapStatus').textContent=(source==='sample'?'Example · ':'Character level '+r.level+' · ')+r.rows.length+' candidates · '+(r.baseline.total?'Ranked by combined DPS':'No baseline DPS. Check your weapon and skill configuration.');
      $('caveat').textContent='Standard supports at 0 quality. Check socket availability, requirements, skill-specific limitations and conditional uptime in PoB. Mana is per use where available. '+(r.skipped?r.skipped+' candidates unavailable.':'');
      rows();$('results').hidden=false;
    }catch(err){if(serial===request)$('swapStatus').textContent=err.message}
    finally{if(serial===request)$('supportSlot').disabled=false}
  }
  function rows(){
    const q=$('filterGems').value.toLowerCase(),base=state.baseline;
    const row=(r,i)=>{
      const diff=base.total>0?(r.total/base.total-1)*100:null;
      const pinned=pins.includes(i);
      return '<tr class="'+(i<0?'baseline':pinned?'pinned':'')+'"><td>'+(i<0?'Current · '+esc(state.current):'<button data-pin="'+i+'" aria-pressed="'+pinned+'">'+(pinned?'◆':'◇')+' '+esc(r.name)+'</button>')+'</td><td>'+num(r.hit)+'</td><td>'+num(r.bleed)+'</td><td>'+num(r.total)+'</td><td class="'+(diff>0?'gain':diff<0?'loss':'')+'">'+(i<0||diff==null?'—':(diff>0?'+':'')+num(diff)+'%')+'</td><td>'+num(r.mana)+(r.costWarning?' ⚠':'')+'</td><td>'+num(r.speed)+'</td></tr>';
    };
    $('swapRows').innerHTML=row(base,-1)+pins.map(i=>row(state.rows[i],i)).join('')+state.rows.map((r,i)=>!pins.includes(i)&&r.name.toLowerCase().includes(q)?row(r,i):'').join('');
    for(const b of $('swapRows').querySelectorAll('button'))b.onclick=()=>{
      const i=+b.dataset.pin;
      pins=pins.includes(i)?pins.filter(x=>x!==i):[...pins,i].slice(-2);
      rows();
    };
    $('swapRows').parentElement.parentElement.scrollTop=0;
  }
  // Keep the active character's batch warm even when the player stays on Play.
  let warmed='',working=false;
  async function watch(){
    if(!data?.player||working||!$('what').hidden)return;
    const who=data.player;
    working=true;
    try{
      const list=await (await fetch('/api/snapshots',{cache:'no-store'})).json();
      const f=list.find(x=>x.name.toLowerCase()===who.toLowerCase());
      const tier=pref('tier.'+who)||'2';
      const key=f?.id+':'+tier+':'+scene();
      if(!f||warmed===key)return;
      const r=await fetch('/api/compare?'+new URLSearchParams({uid:f.id,group:-1,slot:tier,enemy:enemy()}),{headers:{'X-Advisor':'compare'}});
      if(r.ok)warmed=key;
    }catch{}finally{working=false}
  }
  setInterval(watch,30000);
  return {show};
})();
