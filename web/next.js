'use strict';
// The one card to glance at mid-game: which support to add when the next slot opens.
const NextUnlock=(()=>{
  const pct=v=>(v>0?'+':'−')+Math.abs(v*100).toFixed(0)+'%';
  const safe=v=>String(v??'').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
  // Only what changes. A zero would read like a measured cost.
  function gains(v){
    const out=[];
    if(Math.abs(v.boss)>=.005)out.push(pct(v.boss)+' bosses');
    if(Math.abs(v.pack)>=.005)out.push(pct(v.pack)+' packs');
    if(v.regen>0)out.push('+'+Math.round(v.regen)+' life a second');
    return out.join(', ');
  }
  function notes(v){
    const out=['Level '+v.tier+' uncut support'];
    if(v.out)out.push('replaces '+v.out);
    if(Math.abs(v.mana-v.manaWas)>=1)out.push('mana cost '+Math.round(v.manaWas)+' to '+Math.round(v.mana));
    if(v.free&&!v.out)out.push('opens by itself at level 64');
    if(v.shorter)out.push('half the reach');
    if(v.first)out.push('first '+v.first);
    return out.join(' · ');
  }
  function row(v){
    const c=v.cheaper;
    return '<li><span><b>'+safe(v.name)+'</b> on '+safe(v.skill)+'<small>'+safe(notes(v))+'</small>'+
      (c?'<small>Lower gem: '+safe(c.name)+' (level '+c.tier+'), '+safe(gains(c))+(c.shorter?', half the reach':'')+'</small>':'')+
      '</span><strong>'+safe(gains(v))+'</strong></li>';
  }
  const blocked=g=>g.blocked?'<p class="almost">'+(g.picks.length?'Better':'Worth it')+', but you need '+safe(g.blocked.lacks)+': '+safe(g.blocked.name)+' on '+safe(g.blocked.skill)+', '+safe(gains(g.blocked))+'.</p>':'';
  function group(title,g,empty){
    return '<h3>'+title+'</h3>'+(g.picks.length?'<ol class="picks">'+g.picks.map(row).join('')+'</ol>':'<p>'+empty+'</p>')+blocked(g);
  }
  // Picked by hand, because the engine can't score mana or a buff that comes and goes.
  function hand([top,...rest]){
    const about=h=>'Level '+h.tier+' uncut support · '+(h.out?'replaces '+h.out:'goes in the open socket');
    return '<span class="eyebrow">Do this first · picked by hand</span><h2>'+safe(top.name)+' on '+safe(top.skill)+'</h2><p class="nextGain">'+safe(top.gain)+'</p><p>'+safe(top.why)+'</p><p class="nextNotes">'+safe(about(top))+'</p>'+
      (rest.length?'<h3>Then</h3><ol class="picks" start="2">'+rest.map(h=>'<li><span><b>'+safe(h.name)+'</b> on '+safe(h.skill)+'<small>'+safe(about(h))+'</small><small>'+safe(h.gain+'. '+h.why)+'</small></span></li>').join('')+'</ol>':'');
  }
  function html(a){
    const [top,...rest]=a.third.picks,first=a.hand?.length;
    return '<section class="card advice" id="nextUnlock"><div class="nextGrid"><div>'+(first?hand(a.hand):'<span class="eyebrow">Next third slot</span>'+
      (top?'<h2>'+safe(top.name)+' on '+safe(top.skill)+'</h2><p class="nextGain">'+safe(gains(top))+'</p><p>'+safe(top.text)+'</p><p class="nextNotes">'+safe(notes(top))+'</p>'+
        blocked(a.third)+(rest.length?'<h3>Then</h3><ol class="picks" start="2">'+rest.map(row).join('')+'</ol>':'')
        :'<h2>Nothing worth an orb</h2><p>No support adds 3% or more in a third slot.</p>'+blocked(a.third)))+
      '</div><div>'+(first?group('Next third slot',a.third,'Nothing worth an orb. No support adds 3% or more.'):'')+group('Swap now, no new slot',a.swap,'No swap beats the margin of error.')+
      group('Next fourth slot',a.fourth,'Nothing worth it yet.')+'</div></div>'+
      '<p class="limits">Level '+a.level+' save from '+safe(a.saved.slice(0,16).replace('T',' '))+'. Packs counts each skill landing once per monster. Not scored: '+safe(a.unscored.join(', '))+'.</p></section>';
  }
  let answer=null,owner='',busy=false,problem='';
  function card(state){
    const mine=answer&&owner===state?.player;
    if(!mine)return '<section class="card" id="nextUnlock"><span class="eyebrow">Next unlock</span><p>'+safe(problem||'Ranking your next supports. About half a minute after a new save.')+'</p></section>';
    return (problem?'<p class="stale">'+safe(problem)+' Showing the last answer.</p>':'')+html(answer);
  }
  async function load(player,paint){
    if(!player||busy)return;
    busy=true;
    const before=JSON.stringify([answer,owner,problem]);
    try{
      const r=await fetch('/api/next?'+new URLSearchParams({player}),{headers:{'X-Advisor':'compare'},cache:'no-store'});
      const found=await r.json();
      if(r.ok){answer=found;owner=player;problem=''}else problem=found.detail||'Could not rank your supports.';
    }catch{problem='The Advisor is not answering.'}
    busy=false;
    if(JSON.stringify([answer,owner,problem])!==before)paint();
  }
  return {card,load,html,gains,notes};
})();
if(typeof module!=='undefined')module.exports=NextUnlock;
