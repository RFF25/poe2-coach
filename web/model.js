/* Single-target rotation model. All times use integer milliseconds. */
'use strict';
const CombatModel = (() => {
  const ms = seconds => Math.round(seconds * 1000);
  const step = (overrides={}) => ({
    name:'', seconds:0.5, uses:1, hit:0, hits:1, mana:0, chance:100, crit:0, bonus:100,
    dot:0, duration:0, boost:0, uptime:0, ...overrides
  });
  const blank = name => ({name, repeat:0, steps:[step()]});
  function example(){
    const attack = {name:'Main attack',hit:100,mana:4};
    return [
      {name:'Attack immediately',repeat:0,steps:[step(attack)]},
      {name:'Set up first',repeat:0,steps:[
        step({name:'Setup',seconds:1,boost:40,uptime:5,mana:15}),
        step({...attack,uses:10})
      ]}
    ];
  }
  const limits = {seconds:[.05,120],uses:[1,100],hit:[0,1e10],hits:[1,100],mana:[0,1e6],
    chance:[0,100],crit:[0,100],bonus:[0,10000],dot:[0,1e10],duration:[0,120],
    boost:[0,1000],uptime:[0,120]};
  function validate(seq){
    if(!seq.name.trim() || !seq.steps.length || seq.steps.length>24)throw Error('Name your sequence and add 1–24 steps.');
    if(!Number.isInteger(seq.repeat)||seq.repeat < -1||seq.repeat>=seq.steps.length)throw Error('Select a valid repeat point.');
    for (const s of seq.steps){
      if(!s.name.trim())throw Error('Name each step.');
      for(const [k,[min,max]] of Object.entries(limits)){
        if(!Number.isFinite(s[k])||s[k]<min||s[k]>max || (['hits','uses'].includes(k)&&!Number.isInteger(s[k])))
          throw Error('Check '+k+' on '+s.name+'.');
      }
      if(s.boost && !ms(s.uptime))throw Error('Set the boost duration on '+s.name+'.');
      if(s.dot && !ms(s.duration))throw Error('Set the damage duration on '+s.name+'.');
    }
  }
  function simulate(seq, seconds){
    validate(seq);
    const end=ms(seconds);
    if(!Number.isFinite(seconds)||end<1||end>120000)throw Error('Use a window up to 120 seconds.');
    let t=0, mana=0, direct=0, overtime=0, actions=0, index=0;
    const points=[[0,0]], byStep=seq.steps.map(()=>0);
    let effects=[], buffs=[];
    // One non-stacking damage pool. Keep weaker effects to resume after a stronger one ends.
    function advance(stop){
      while(t<stop){
        const top=effects.reduce((best,d)=>d.rate>best.rate?d:best,{rate:0,end:stop});
        const next=Math.min(stop,top.end);
        if(top.rate){
          const amount=top.rate*(next-t)/1000;
          overtime+=amount;
          byStep[top.index]+=amount;
        }
        t=next;
        effects=effects.filter(d=>d.end>t);
        points.push([t,direct+overtime]);
      }
    }
    while(index>=0 && t<end){
      const s=seq.steps[index];
      for(let i=0;i<s.uses && t<end;i++){
        const finish=t+ms(s.seconds);
        mana+=s.mana;
        advance(Math.min(finish,end));
        if(finish>end)break;
        // A boost affects later impacts through its last millisecond. Only the strongest applies.
        buffs=buffs.filter(b=>b.end>=t);
        const boost=buffs.reduce((m,b)=>Math.max(m,b.value),0);
        const amount=s.hit*s.hits*s.chance/100*(1+s.crit*s.bonus/10000)*(1+boost/100);
        direct+=amount;
        byStep[index]+=amount;
        actions++;
        points.push([t,direct+overtime]);
        if(s.dot)effects.push({index,rate:s.dot,end:t+ms(s.duration)});
        if(s.boost)buffs.push({value:s.boost,end:t+ms(s.uptime)});
      }
      if(++index===seq.steps.length)index=seq.repeat;
    }
    advance(end);
    const total=direct+overtime;
    return {total,direct,overtime,actions,mana,byStep,points,dps:total/(end/1000),efficiency:mana?total/mana:null};
  }
  const gap=(actual,expected)=>expected>0?100*(actual-expected)/expected:null;
  function median(list){
    if(!list.length)return null;
    const a=[...list].sort((x,y)=>x-y), m=Math.floor(a.length/2);
    return (a[m]+a[a.length-1-m])/2;
  }
  function measure(seq,seconds,start,finish){
    if(![start,finish,seconds].every(Number.isFinite)||seconds<.05||seconds>120||start<0||finish<start)
      throw Error('Check both readings and the elapsed time. Discard attempts where the counter reset.');
    const expected=simulate(seq,seconds).total;
    const actual=finish-start;
    return {actual,expected:expected||null,dps:actual/seconds,gap:gap(actual,expected)};
  }
  // Names and notes are part of the fingerprint so changed gear/skills stay separate.
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  function matching(history,seq,target,level,seconds){
    return history.filter(r=>!r.excluded && r.target===target && r.level===level &&
      same(seq,r.seq) && Math.abs(r.seconds-seconds)<=seconds*.05+1e-8);
  }
  function fromTrial(trial){
    const {seq,seconds,completed,actual}=trial;
    if(seq.steps.length!==1||!Number.isInteger(completed)||completed<1||completed>1000||
       seconds/completed<.05||actual<=0)throw Error('Use one isolated skill and check the number of completed uses.');
    const s=step({name:seq.steps[0].name,mana:seq.steps[0].mana,
      seconds:Math.round(1000*seconds/completed)/1000,hit:Math.round(100*actual/completed)/100,
      sample:trial.at,source:trial.target});
    validate({name:'sample',steps:[s],repeat:0});
    return s;
  }
  return {step,blank,example,limits,simulate,validate,measure,median,gap,matching,fromTrial};
})();
if(typeof module!=='undefined')module.exports=CombatModel;
