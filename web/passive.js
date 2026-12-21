'use strict';
// The next point in coach/endgame-plan.json. It only repeats the plan, and moves on when the log shows a point spent.
const NextPoint=(()=>{
  const safe=v=>String(v??'').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
  const tag=p=>'<span class="setTag">'+safe(p.set)+'</span>';
  const toward=p=>p.toward?'on the way to '+p.toward:'';
  const row=p=>'<li>'+tag(p)+'<b>'+safe(p.name)+'</b><small>'+safe([toward(p),p.note].filter(Boolean).join(' · '))+'</small></li>';
  function html(a){
    const n=a.next;
    if(!n)return '<section class="card" id="nextPoint"><span class="eyebrow">Next passive point</span><h2>'+(a.left?'Ask the coach':'The plan is complete')+'</h2>'+
      (a.left?'<p>Nothing left in the plan connects to your tree. A passive it needs was probably refunded.</p>':'')+'</section>';
    const sets=n.set==='GLOBAL'?a.sets:[];
    return '<section class="card" id="nextPoint"><div class="nextGrid"><div><span class="eyebrow">Next passive point</span><h2>'+safe(n.name)+' '+tag(n)+'</h2>'+
      '<p>'+safe(n.note)+'</p>'+(toward(n)?'<p class="nextNotes">'+safe(toward(n)[0].toUpperCase()+toward(n).slice(1))+'</p>':'')+
      (a.spare?'<p class="spare">'+a.spare+(a.spare>1?' levels':' level')+' gained since you last spent a point.</p>':'')+
      (a.before?'<p class="stale">First: '+safe(a.before)+'</p>':'')+
      (a.free?.length?'<h3>Free now: '+a.free.length+' for set 3</h3><ul class="points">'+a.free.map(row).join('')+'</ul>':'')+
      (a.old?.length?'<p class="nextNotes">To take more in set 3, refund its '+a.old.length+' old passives: '+safe([...new Set(a.old)].join(', '))+'.</p>':'')+
      (sets.length?'<h3>If you have a weapon set point</h3><ul class="points">'+sets.map(row).join('')+'</ul>':'')+
      '</div><div><h3>Then</h3><ul class="points">'+a.then.map(row).join('')+'</ul></div></div>'+
      '<p class="limits">From the Balanced plan: '+safe(a.stage)+'. '+a.left+' passives left.</p></section>';
  }
  let answer=null,owner='',busy=false;
  const card=state=>answer&&owner===state?.player?html(answer):'';
  async function load(player,paint){
    if(!player||busy)return;
    busy=true;
    const before=JSON.stringify([answer,owner]);
    try{
      const r=await fetch('/api/passive?'+new URLSearchParams({player}),{headers:{'X-Advisor':'compare'},cache:'no-store'});
      answer=r.ok?await r.json():null;owner=player;
    }catch{} // The page already says when the server is away. Keep the last answer.
    busy=false;
    if(JSON.stringify([answer,owner])!==before)paint();
  }
  return {card,load,html};
})();
if(typeof module!=='undefined')module.exports=NextPoint;
