/* Rebuild conclusions from included trials. Never promote a simulation to a measurement. */
'use strict';
const Learning = (M=>{
  const label=x=>String(x||'').trim().replace(/\s+/g,' ').toLowerCase();
  const key=s=>JSON.stringify(s);
  const valid=r=>!r.excluded&&Number.isFinite(r.dps)&&r.dps>=0;
  const close=(elapsed,goal)=>Math.abs(elapsed-goal)<=goal*.05+1e-8;
  const sameContext=(r,c)=>label(r.target)===label(c.target)&&r.level===c.level&&
    label(r.context)===label(c.context)&&(!r.window||r.window===c.seconds)&&close(r.seconds,c.seconds);
  const setting=(db,level,seconds)=>({pair:db.pair,level,seconds,target:db.target,context:db.context||''});
  const caseKey=c=>key([c.pair,c.level,c.seconds,label(c.target),label(c.context)]);
  function find(db,c){
    const id=caseKey(c);
    return db.scenarios.find(s=>caseKey(s)===id);
  }
  function remember(db,c){
    let entry=find(db,c);
    if(!entry){
      entry={...structuredClone(c),at:new Date().toISOString(),question:'',change:'',currency:'Exalted',price:null,budget:null};
      db.scenarios.unshift(entry);
    }
    return entry;
  }
  function upgrade(old){
    const db={pair:[null,null],seconds:10,trials:[],target:'',context:'',scenarios:[],reviews:{},threshold:5,...old};
    if(!old?.scenarios&&db.target&&db.trials.length&&db.pair.some(Boolean)){
      const last=db.trials.find(r=>label(r.target)===label(db.target)&&db.pair.some(s=>key(r.seq)===key(s)));
      if(last)remember(db,setting(db,last.level,db.seconds));
    }
    return db;
  }
  function stats(history,c,seq){
    const id=key(seq);
    const rows=seq?history.filter(r=>valid(r)&&sameContext(r,c)&&key(r.seq)===id):[];
    const rates=rows.map(r=>r.dps), gaps=rows.map(r=>r.gap).filter(Number.isFinite);
    const mid=M.median(rates);
    const modeled=seq?M.simulate(seq,c.seconds).dps:null;
    const bias=M.median(gaps);
    return {rows,n:rows.length,mid,low:rates.length?Math.min(...rates):null,high:rates.length?Math.max(...rates):null,
      modeled,bias,forecast:modeled>0&&gaps.length>=3?modeled*(1+bias/100):null};
  }
  function evaluate(db,c){
    const sides=c.pair.map(s=>stats(db.trials,c,s));
    const [a,b]=sides;
    const distinct=c.pair.every(Boolean)&&key(c.pair[0])!==key(c.pair[1]);
    const ready=distinct&&a.n>=3&&b.n>=3&&c.level!=null;
    const diff=distinct&&b.n&&a.mid>0?M.gap(b.mid,a.mid):null;
    const simulated=distinct&&a.modeled&&b.modeled?M.gap(b.modeled,a.modeled):null;
    const overlap=ready&&a.low<=b.high&&b.low<=a.high;
    let result='collect';
    if(!distinct)result='setup';
    else if(ready)result=diff==null?'baseline':overlap?'mixed':Math.abs(diff)+1e-8<db.threshold||!diff?'small':diff>0?'B':'A';
    const tags={};
    const runs=[...new Set(sides.flatMap(s=>s.rows))];
    for(const r of runs)if(r.friction&&r.friction!=='clean')tags[r.friction]=(tags[r.friction]||0)+1;
    const obstacle=Object.keys(tags).sort((x,y)=>tags[y]-tags[x])[0];
    return {c,sides,diff,simulated,ready,result,runs,obstacle,frequency:tags[obstacle]||0};
  }
  const rounding=n=>Number(n.toFixed(1)).toLocaleString('en-US');
  const signed=n=>(n>0?'+':'')+rounding(n)+'%';
  const drills={
    dodge:'Put a zero-damage dodge into both rotations and retest the same opening.',
    mana:'Try one cheaper follow-up and mark whether you still run out of mana.',
    setup:'Shorten the opener by one action and retest the same window.',
    range:'Compare a shorter commitment before moving back into range.'
  };
  const labels={dodge:'Dodging',mana:'Mana shortage',setup:'Interrupted setup',range:'Lost contact'};
  function transfer(db,e){
    const name=label(e.c.change);
    if(!name)return '';
    const prior=db.scenarios.filter(c=>label(c.change)===name&&caseKey(c)!==caseKey(e.c))
      .map(c=>evaluate(db,c)).filter(other=>other.ready&&other.diff!=null&&!other.runs.some(r=>e.runs.includes(r)));
    if(!prior.length)return '';
    const nearest=prior.find(other=>other.c.seconds===e.c.seconds)||prior[0];
    const hint=nearest.result==='mixed'?'The ranges overlapped.':nearest.result==='small'?'The difference was small.':
      'Retest before relying on that result here.';
    return 'Earlier test · '+nearest.c.target+' at level '+nearest.c.level+' · '+nearest.c.seconds+'s. B vs. A was '+signed(nearest.diff)+' for “'+nearest.c.change+'”. '+hint;
  }
  function coach(e,threshold){
    const {sides:[a,b],result,c,obstacle,frequency}=e;
    if(!c.pair.some(Boolean))return 'Start with one skill you use often. Count completed uses in a solo opening to measure its real pace.';
    if(!c.pair.every(Boolean))return 'Copy your baseline to the empty slot. Change one step or support and keep the target fixed.';
    if(result==='setup')return 'A and B are identical. Change one setup before comparing them.';
    if(!c.target)return 'Name one boss and phase. Use the same opening for both setups.';
    if(c.level==null)return 'Wait for a logged level before using these trials for decisions.';
    if(result==='collect'){
      const less=a.n<=b.n?'A':'B';
      return 'Test '+less+' next for '+c.seconds+'s. Need '+Math.max(0,3-a.n)+' more A and '+Math.max(0,3-b.n)+' more B for a first comparison.';
    }
    if(result==='baseline')return 'A has zero median damage. Check the counter and repeat the baseline before estimating a percentage gain.';
    if(frequency>=2&&drills[obstacle])return labels[obstacle]+' in '+frequency+' of '+e.runs.length+' trials. '+drills[obstacle];
    if(result==='mixed')return 'The observed ranges overlap. Check outlying attempts and repeat both under the same conditions before spending.';
    if(result==='small')return 'Below your '+threshold+'% minimum gain. Keep the easier setup or test a different change.';
    if(e.simulated!=null&&e.diff*e.simulated<0)return 'The field result favors '+result+' while the model favors the other setup. Check the hit count and timing in a fresh run.';
    return result+' led in this opening. Repeat the comparison at '+(c.seconds>3?'3':'10')+'s to find out whether that advantage survives a different window.';
  }
  function priceCheck(e){
    const {price,budget,currency}=e.c;
    if(price==null)return 'Enter the extra cost of B to check value against your baseline.';
    if(budget!=null&&price>budget)return 'Over budget by '+rounding(price-budget)+' '+currency+'. Keep A at this price.';
    if(e.result!=='B'){
      if(e.result==='A'||e.result==='small')return 'Keep A. The measured gain does not justify a premium for B.';
      return 'Hold off. The field results have not established a worthwhile gain for B.';
    }
    if(!price)return 'B led with no added cost. Confirm it in another session.';
    return rounding((e.sides[1].mid-e.sides[0].mid)/price)+' extra DPS per '+currency+' · '+rounding(price/e.diff)+' '+currency+' per 1% gain.'+(budget!=null?' '+rounding(budget-price)+' left in budget.':'');
  }
  // Group by the player's repeated change. A shared trial cannot count twice in one pattern.
  function patterns(cases){
    const groups=new Map();
    for(const e of cases){
      const name=label(e.c.change);
      if(!name||!e.ready||e.diff==null)continue;
      if(!groups.has(name))groups.set(name,{name:e.c.change,used:new Set(),cases:[]});
      const g=groups.get(name);
      if(e.runs.some(r=>g.used.has(r)))continue;
      e.runs.forEach(r=>g.used.add(r));
      g.cases.push(e);
    }
    return [...groups.values()].filter(g=>g.cases.length>=2).map(g=>({
      name:g.name,n:g.cases.length,wins:g.cases.filter(e=>e.result==='B').length,
      delta:M.median(g.cases.map(e=>e.diff)),cases:g.cases
    }));
  }
  // A rolling retrospective check: predict each held-out run using earlier readings only.
  function checkForecast(history){
    const groups=new Map(),errors=[],adjusted=[];
    for(const r of history.filter(valid).slice().reverse()){
      if(!r.window||!close(r.seconds,r.window)||!Number.isFinite(r.gap)||!(r.expected>0)||r.level==null)continue;
      const k=key([r.seq,label(r.target),r.level,label(r.context),r.window]);
      if(!groups.has(k))groups.set(k,[]);
      const past=groups.get(k);
      if(past.length>=3&&r.actual>0){
        const prior=M.median(past);
        errors.push(Math.abs(M.gap(r.expected,r.actual)));
        adjusted.push(Math.abs(M.gap(r.expected*(1+prior/100),r.actual)));
      }
      past.push(r.gap);
    }
    return {n:errors.length,raw:M.median(errors),personal:M.median(adjusted)};
  }
  function review(s,trials){
    const levels=[],deaths=[],areas=new Set(),groups=new Map();
    let area=null;
    for(const e of s.events){
      if(e.kind==='area'){area=e;areas.add(e.code)}
      if(e.kind==='level')levels.push(e.level);
      if(e.kind==='death'){
        deaths.push(e);
        if(!area)continue;
        if(!groups.has(area.code))groups.set(area.code,{name:area.name,times:[]});
        groups.get(area.code).times.push(e.t);
      }
    }
    const hotspot=[...groups.values()].sort((a,b)=>b.times.length-a.times.length)[0];
    const rows=trials.filter(r=>valid(r)&&r.session===s.start);
    return {s,levels,deaths,areas:areas.size,hotspot,rows};
  }
  return {upgrade,setting,find,remember,sameContext,stats,evaluate,priceCheck,coach,patterns,transfer,checkForecast,review,labels,signed,rounding,valid};
})(typeof module!=='undefined'?require('./model.js'):CombatModel);
if(typeof module!=='undefined')module.exports=Learning;
