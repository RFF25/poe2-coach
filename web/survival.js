'use strict';
const Survival=(()=>{
  const LOOK={Fire:'fire resistance',Cold:'cold resistance',Lightning:'lightning resistance',Physical:'armour or evasion'};
  // Short label for the enemy PoB really used. Reported by the engine, not assumed here.
  function enemy(r){
    if(!r.enemy)return '';
    const who={None:'Normal monsters',Boss:'Boss',Pinnacle:'Endgame boss',Uber:'Uber boss'}[r.enemy.kind]||r.enemy.kind;
    const where=r.scene&&r.scene.level===r.enemy.level&&r.enemy.kind!=='Pinnacle'?' ('+r.scene.area+')':'';
    return who+' · Level '+r.enemy.level+where+' · '+r.enemy.penalty+'% campaign resistance'+(r.engineWarning?'. '+r.engineWarning.replace(/\.$/,''):'');
  }
  function advise(r){
    // Chaos stays in the table. It is too rare in the campaign to lead the advice.
    const types=r.types.filter(t=>t.hit>0);
    const weakest=types.filter(t=>t.name!=='Chaos').sort((a,b)=>a.hit-b.hit)[0];
    const missing=r.gear.filter(g=>g.missing);
    // Uniques are often worn for their effect, so they are never called outdated.
    const worn=r.gear.filter(g=>!g.missing&&g.rarity!=='UNIQUE'&&g.found!=null);
    const old=worn.filter(g=>!g.protects||g.found<r.level*.6)
      .sort((a,b)=>a.protects-b.protects||a.found-b.found);
    const look=weakest?'life and '+LOOK[weakest.name]:'life and resistances';
    const pick=missing[0]||old[0];
    let next='No worn piece stands out as outdated. Look for '+look+' on your next upgrade.';
    if(pick?.missing)next='Your '+pick.slot.toLowerCase()+' slot is empty. Fill it, ideally with '+look+'.';
    else if(pick)next='Replace '+pick.name+' first ('+pick.slot.toLowerCase()+', item level '+pick.found+(pick.protects?'':', no life or resistance')+'). Look for '+look+(pick.speed?', and keep movement speed if you can':'')+'.';
    return {weakest,pick,next,old,sockets:r.gear.filter(g=>g.empty>0)};
  }
  let shown='',html='',serial=0,timer;
  const ask=()=>({player:data.player,enemy:pref('enemy.'+data.player)||'boss'});
  function card(r){
    const a=advise(r),top=Math.max(...r.types.map(t=>t.hit||0),1);
    const stale=data.level>r.level?'<p class="stale">This save is from level '+r.level+'. You are now level '+data.level+', so reimport in Path of Building and save.</p>':'';
    return '<div class="head"><h2>'+icon('death')+'Survival check</h2><small>Level '+r.level+' save</small></div>'+stale+
      '<p class="lead">'+(a.weakest?esc(a.weakest.name)+' is your weakest defence. ':'')+esc(a.next)+'</p>'+
      '<div class="miniStats"><div><strong>'+Math.round(r.life)+'</strong><small>Life</small></div><div><strong>'+Math.round(r.es)+'</strong><small>Energy shield</small></div><div><strong>'+Math.round(r.armour)+'</strong><small>Armour</small></div><div><strong>'+Math.round(r.evasion)+'</strong><small>Evasion</small></div></div>'+
      '<p>Biggest single hit you can survive at full health</p>'+
      r.types.map(t=>'<div class="risk hit'+(t===a.weakest?' weak':'')+'"><span>'+t.name+(t.resist==null?'':' <small>'+Math.round(t.resist)+'% resistance</small>')+'</span><meter min="0" max="'+top+'" value="'+(t.hit||0)+'"></meter><b>'+(t.hit?Math.round(t.hit):'—')+'</b></div>').join('')+
      (a.old.length>1?'<p>Next in line: '+a.old.filter(g=>g!==a.pick).slice(0,2).map(g=>esc(g.name)+' ('+g.slot.toLowerCase()+', item level '+g.found+')').join(' · ')+'</p>':'')+
      (a.sockets.length?'<p>Empty rune sockets: '+a.sockets.map(g=>esc(g.name)).join(', ')+'</p>':'')+
      '<p class="limits">'+esc(enemy(r))+'. Calculated from your saved build. Flasks, dodging and boss mechanics are not included.</p>';
  }
  async function refresh(){
    const q=ask(),key=JSON.stringify(q),id=++serial;
    try{
      const response=await fetch('/api/survival?'+new URLSearchParams(q),{headers:{'X-Advisor':'compare'},cache:'no-store'});
      const r=await response.json();
      if(id!==serial||key!==JSON.stringify(ask()))return;
      if(response.ok)html=card(r);
      else html='<h2>'+icon('death')+'Survival check</h2><p>'+(response.status===404?'Import '+esc(q.player)+' in Path of Building and save under that name to see your weakest defence.':'Could not check this save. '+esc(r.detail||''))+'</p>';
      shown=key;
    }catch{
      if(id!==serial||shown===key)return;
      html='<h2>'+icon('death')+'Survival check</h2><p>Unavailable right now. Retrying…</p>';
    }
    if($('survival'))$('survival').innerHTML=html;
  }
  // Play mode redraws on every log event. Show the last result at once, then refresh it.
  function mount(){
    if(!data?.player||!$('survival'))return;
    $('survival').innerHTML=shown===JSON.stringify(ask())?html:'<h2>'+icon('death')+'Survival check</h2><p>Checking your saved build…</p>';
    refresh();
    clearInterval(timer);
    timer=setInterval(()=>{if(!$('play').hidden)refresh()},30000);
  }
  return {mount,advise,enemy};
})();
if(typeof module!=='undefined')module.exports=Survival;
