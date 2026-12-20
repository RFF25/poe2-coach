'use strict';
const Insights=(()=>{
  const L=Learning, num=L.rounding, delta=x=>x==null?'—':L.signed(x);
  const labels={collect:'Collecting runs',setup:'Baseline only',mixed:'Ranges overlap',baseline:'Check baseline',small:'Small difference',A:'A leads',B:'B leads'};
  function download(body){
    const url=URL.createObjectURL(new Blob([body],{type:'application/json'}));
    const link=document.createElement('a');link.href=url;link.download='advisor-memory.json';link.click();
    setTimeout(()=>URL.revokeObjectURL(url),1000);
  }
  function edit(c,entry,threshold,submit,scenarios){
    const base=entry||c;
    const choices=key=>'<datalist id="known-'+key+'">'+[...new Set(scenarios.map(s=>s[key]).filter(Boolean))].map(x=>'<option value="'+esc(x)+'"></option>').join('')+'</datalist>';
    dialog('Scenario & cost','<form id="scenarioForm"><p>'+esc(c.pair.map(s=>s?.name||'Empty').join(' / '))+' · '+c.seconds+'s · Level '+(c.level??'?')+'</p>'+
      '<label>Question<input id="question" maxlength="120" value="'+esc(base.question)+'" placeholder="Does setup pay off before the boss moves?"></label>'+
      choices('change')+choices('target')+choices('context')+
      '<label>What changed from A to B?<input list="known-change" id="change" maxlength="70" value="'+esc(base.change)+'" placeholder="e.g. Add a setup attack"></label>'+
      '<p>Reuse this label across tests to learn where the same change works. Keep A as your baseline.</p>'+
      '<div class="trialMeta"><label>Boss and phase<input list="known-target" id="caseTarget" maxlength="100" required value="'+esc(base.target)+'"></label>'+
      '<label>Gear / patch label<input list="known-context" id="caseContext" maxlength="80" value="'+esc(base.context)+'" placeholder="Default setup"></label></div>'+
      '<p>Changing the target or gear label creates a separate comparison. Use a new label whenever the shared setup changes.</p>'+
      '<div class="trialMeta"><label>Extra cost of B<input type="number" min="0" max="1000000000" step="any" id="price" value="'+(base.price??'')+'" placeholder="Optional"></label>'+
      '<label>Available budget<input type="number" min="0" max="1000000000" step="any" id="budget" value="'+(base.budget??'')+'" placeholder="Optional"></label>'+
      '<label>Currency<input id="currency" maxlength="24" required value="'+esc(base.currency||'Exalted')+'"></label>'+
      '<label>Minimum gain for this character (%)<input id="threshold" type="number" min="0" max="1000" step=".1" required value="'+threshold+'"></label></div>'+
      '<p>Enter your own prices. The gain threshold applies to all comparisons for this character.</p><button class="primary">Save scenario</button></form>');
    $('modal').classList.add('wide');
    $('scenarioForm').onsubmit=e=>{
      e.preventDefault();
      const get=id=>$(id).value.trim(), amount=id=>get(id)===''?null:$(id).valueAsNumber;
      if(!get('caseTarget')||!get('currency'))return;
      const next={pair:structuredClone(c.pair),seconds:c.seconds,level:c.level,target:get('caseTarget'),
        context:get('caseContext'),change:get('change'),question:get('question'),price:amount('price'),budget:amount('budget'),currency:get('currency')};
      submit(next,amount('threshold'));$('modal').close();
    };
  }
  const title=c=>c.question||c.pair.filter(Boolean).map(s=>s.name).join(' vs. ');
  const context=c=>[c.target,c.seconds+'s','Lv. '+(c.level??'?'),c.context].filter(Boolean).join(' · ');
  function caseRow(e,k){
    const c=e.c;
    return '<article class="case"><div class="head"><h3>'+esc(title(c))+'</h3><span class="mode">'+labels[e.result]+'</span></div>'+
      '<p>'+esc(context(c))+(c.change?' · '+esc(c.change):'')+'</p>'+
      e.sides.map((s,i)=>!c.pair[i]?'':'<div class="side"><b class="'+(i?'b':'a')+'">'+(i?'B':'A')+'</b><span>'+esc(c.pair[i].name)+'</span><small>'+s.n+(s.n===1?' run':' runs')+'</small><strong>'+(s.n?num(s.mid)+' DPS':'—')+'</strong></div>').join('')+
      '<p>Model '+delta(e.simulated)+' · Measured '+delta(e.diff)+' median DPS for B vs. A</p>'+
      (c.price!=null?'<p class="money">'+esc(c.price+' '+c.currency+' · '+L.priceCheck(e))+'</p>':'')+
      '<p>'+esc(L.coach(e,e.threshold))+'</p><div class="actions"><button data-open="'+k+'">Open in lab</button><button data-edit="'+k+'">Scenario & cost</button><button data-evidence="'+k+'">Evidence</button></div></article>';
  }
  function evidence(e){
    dialog('Comparison evidence','<p>'+esc(title(e.c))+' · '+esc(context(e.c))+'</p>'+
      '<p>Only included attempts within 5% of the intended duration count. The first decision needs three runs on each side, separate DPS ranges and a gain of at least '+e.threshold+'%. These checks are practical heuristics.</p>'+
      e.sides.map((s,i)=>!e.c.pair[i]?'':'<h3>'+(i?'B':'A')+' · '+esc(e.c.pair[i].name)+'</h3><p>'+
        (s.n?'Range '+num(s.low)+'–'+num(s.high)+' DPS · Median '+num(s.mid)+' DPS':'No matched trials')+'</p>'+
        s.rows.map(r=>'<article><b>'+num(r.dps)+' DPS · '+r.seconds+'s</b> <small>'+esc(new Date(r.at).toLocaleString())+'</small><p>'+
          esc([L.labels[r.friction],r.note].filter(Boolean).join(' · '))+'</p></article>').join('')).join(''));
    $('modal').classList.add('wide');
  }
  function reviewPanel(review,db){
    if(!review)return '<p>No level, death or trial events for this character yet.</p>';
    const {s,levels,deaths,areas,hotspot,rows}=review;
    const seen=hotspot?.times||[];
    const span=seen.length>1?Math.round((new Date(seen.at(-1))-new Date(seen[0]))/1000):0;
    const report=seen.length>=2?seen.length+' deaths in '+hotspot.name+' over '+Math.floor(span/60)+'m '+span%60+'s. The log cannot identify the cause.':
      deaths.length?'No repeated deaths in a single known area.':'No deaths recorded for this character.';
    const prior=db.reviews[s.start];
    return '<div class="miniStats">'+[[levels.length,'Level-ups'],[deaths.length,'Deaths'],[areas,'Areas'],[rows.length,'Trials']].map(([n,label])=>'<div><strong>'+n+'</strong><small>'+label+'</small></div>').join('')+'</div>'+
      '<p>'+esc(report)+'</p>'+
      (levels.length?'<p>Reached level '+levels.at(-1)+'. Areas follow the game client.</p>':'')+
      (rows.length?'<p>Tested '+esc([...new Set(rows.map(r=>r.seq.name))].join(', '))+'.</p>':'')+
      (prior?'<p class="memo">'+esc(prior)+'</p>':'')+
      '<button id="writeNote">'+(prior?'Edit takeaway':'+ Save a takeaway')+'</button>';
  }
  function render({db,data,reviewId,pick,note,history,scenario,open}){
    const all=db.trials.filter(L.valid);
    const reviews=data.sessions.map(s=>L.review(s,all)).filter(r=>r.rows.length||r.deaths.length||r.levels.length||db.reviews[r.s.start]);
    const review=reviews.find(r=>r.s.start===reviewId)||reviews[0];
    const cases=db.scenarios.map(c=>({...L.evaluate(db,c),threshold:db.threshold}));
    const live=L.setting(db,data.level,db.seconds);
    const current=L.find(db,live)||live, focus=L.evaluate(db,current);
    const prior=L.transfer(db,focus);
    const patterns=L.patterns(cases), test=L.checkForecast(all);
    const area=reviews[0]?.hotspot;
    const incident=area?.times.length>=2&&!db.pair.some(Boolean);
    const action=incident?'Test a shorter opening':!db.pair.some(Boolean)?'Measure a baseline':title(current);
    const main=incident?'After '+area.times.length+' deaths in '+area.name+', try a 3s opening. Compare attacking continuously against stopping early to move. Record the damage you give up.':L.coach(focus,db.threshold);
    const latestNote=reviews.find(r=>db.reviews[r.s.start]);
    $('insights').innerHTML='<div class="labTitle"><h2>Personal insights</h2><div class="grow"></div><button id="method">How I learn</button><button id="exportProfile" class="tiny">Export memory</button></div>'+
      '<div class="insightGrid"><div class="insightStack"><section class="card advice"><span class="eyebrow">'+icon('pulse')+'Next experiment</span><h2>'+esc(action)+'</h2>'+
      '<p>'+esc(main)+'</p>'+(prior?'<p class="memo">'+esc(prior)+'</p>':'')+
      (current.price!=null?'<p class="money">'+esc(L.priceCheck(focus))+'</p>':'')+
      (latestNote?'<p class="memo">Your last takeaway · '+esc(db.reviews[latestNote.s.start])+'</p>':'')+
      '<div class="actions"><button class="primary" id="goLab">'+(db.pair.some(Boolean)?'Return to lab':incident?'Start a 3s test':'Set up a trial')+icon('arrow')+'</button>'+
      (db.pair.some(Boolean)?'<button id="editLive">Scenario & cost</button>':'')+'</div></section>'+
      '<section class="card library"><div class="head"><h2>'+icon('book')+'Scenario history</h2><button id="records">'+db.trials.length+(db.trials.length===1?' trial':' trials')+'</button></div>'+
      (cases.length?cases.map(caseRow).join(''):'<p>Save a scenario or log a field trial. Each comparison keeps its setups, target, level and timing.</p><p>For a purchase decision, enter the extra cost of B and your budget. I’ll calculate damage gained per unit of currency once the field results separate.</p>')+'</section></div>'+
      '<div class="insightStack"><section class="card sessionReview"><div class="head"><h2>'+icon('clock')+'Session review</h2>'+
      (review?'<select aria-label="Sessions with character activity" id="sessionReview"></select>':'')+'</div>'+reviewPanel(review,db)+'</section>'+
      '<section class="card"><div class="head"><h2>Prediction accuracy</h2><span class="mode">'+test.n+(test.n===1?' check':' checks')+'</span></div>'+
      (test.n?'<div class="miniStats"><div><strong>'+num(test.raw)+'%</strong><small>Model error</small></div><div><strong>'+num(test.personal)+'%</strong><small>Personal error</small></div></div><p>Median absolute error on later attempts. Lower is better. Each estimate uses only earlier matched runs.</p>':
        '<p>After three comparable runs, the lab estimates your next result from your past prediction errors. The fourth positive-damage run checks that estimate.</p>')+
      '</section><section class="card"><h2>Patterns across tests</h2>'+
      (patterns.length?patterns.map(g=>'<article><h3>'+esc(g.name)+'</h3><p>B led in '+g.wins+' of '+g.n+' comparisons · '+delta(g.delta)+' median change.</p><details><summary>Show comparisons</summary>'+g.cases.map(e=>'<p>'+esc(context(e.c))+' · '+delta(e.diff)+'</p>').join('')+'</details></article>').join(''):
      '<p>Use the same change label in two comparisons, such as “Add a setup attack”. Each comparison needs its own trials. I’ll compare the percentage changes across targets and levels.</p>')+
      '</section></div></div>';
    $('goLab').onclick=()=>open(null,incident?3:null);
    if($('editLive'))$('editLive').onclick=()=>scenario();
    $('records').onclick=history;
    $('exportProfile').onclick=()=>download(JSON.stringify(db,null,2));
    $('method').onclick=()=>dialog('How I learn','<h3>Comparable trials</h3><p>I group by pinned character, level, target and phase, gear label, intended window and exact sequence. Excluded attempts never count. Give changed gear or passives a new label. The log cannot detect those conditions reliably.</p>'+
      '<h3>Decisions</h3><p>Start with three runs per side. I withhold a winner when observed DPS ranges overlap or the median difference falls below your '+db.threshold+'% threshold. Edit it in Scenario & cost. This rule does not prove a change caused the gain.</p>'+
      '<h3>Forecasts</h3><p>I multiply modeled damage by your median observed-to-predicted ratio. I check later nonzero results against estimates from previous runs. No examples or hypothetical numbers enter the measured history.</p>'+
      '<h3>Session notes</h3><p>Only client sessions with a named level-up, death, linked trial or takeaway appear here. The latest appears first. Trials entered outside a live session remain in your experiment history.</p>');
    if(review){
      const select=$('sessionReview');
      reviews.forEach(r=>select.add(new Option(date(r.s.start)+' · '+time(r.s.start),r.s.start)));
      select.value=review.s.start;
      select.onchange=()=>pick(select.value);
      $('writeNote').onclick=()=>{
        const id=review.s.start;
        dialog('Session takeaway','<form id="takeaway"><label>What should you remember next time?<input maxlength="300" id="memo" value="'+esc(db.reviews[id])+'"></label><button class="primary">Save takeaway</button></form>');
        $('takeaway').onsubmit=e=>{e.preventDefault();note(id,$('memo').value.trim());$('modal').close()};
      };
    }
    for(const b of $('insights').querySelectorAll('[data-open]'))b.onclick=()=>open(cases[b.dataset.open].c);
    for(const b of $('insights').querySelectorAll('[data-edit]'))b.onclick=()=>scenario(cases[b.dataset.edit].c);
    for(const b of $('insights').querySelectorAll('[data-evidence]'))b.onclick=()=>evidence(cases[b.dataset.evidence]);
  }
  return {render,edit,download};
})();
