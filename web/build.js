'use strict';
const BuildPlan=(()=>{
  const pct=(v,d=0)=>(v>0?'+':v<0?'−':'')+Math.abs(v*100).toFixed(d)+'%';
  const list=names=>names.length<2?names.join(''):names.slice(0,-1).join(', ')+' and '+names.at(-1);
  // Merge repeats so "Sword Slash" four times reads as one step.
  function merge(steps){
    const out=[];
    for(const s of steps){
      const last=out.at(-1);
      if(last&&last.name===s.name&&!s.from&&!s.into&&!s.consumed)last.times++;
      else out.push({...s,times:1});
    }
    return out;
  }
  function hint(s){
    if(s.into&&s.into!==s.from)return (s.consumed?'uses up Parried, ':'')+'hold to enter '+(s.into==='blood'?'Blood':'Ready')+' Stance';
    if(s.consumed)return 'uses up Parried';
    if(s.from&&!s.into)return 'spends '+(s.from==='blood'?'Blood':'Ready')+' Stance';
    return '';
  }
  // The verdict depends on hand speed, because every skill change costs a little time.
  function verdict(r,p=r.now){
    const only=p.loop.every(s=>s.name===r.attack);
    if(only)return {hold:true,title:'Hold '+r.attack,text:'No rotation of your skills beats simply holding '+r.attack+' against a single boss.'};
    const order=list([...new Set(p.loop.map(s=>s.name))]);
    const [,normal,slow]=p.pace.map(x=>x.gain);
    const gain=pct(normal)+' damage over just holding '+r.attack;
    if(normal<=0)return {hold:true,title:'Hold '+r.attack,text:'A rotation of '+order+' only wins with perfect timing.'};
    if(slow<=0)return {title:'Rotate '+order,text:gain+', but only if you switch quickly. If each skill change costs you more than about '+p.spare.toFixed(1)+' seconds, hold '+r.attack+' instead.'};
    return {title:'Rotate '+order,text:gain+'. It still wins at a relaxed pace ('+pct(slow)+').'};
  }
  let html='',shown='',busy='',failed='',tab='damage',report=null;
  const ask=()=>({player:data.player,tier:pref('tier.'+data.player)||'2',enemy:pref('enemy.'+data.player)||'boss',guide:plan?.file||''});
  const key=q=>JSON.stringify([q,data.scene?.level,data.scene?.act]);
  const chain=steps=>'<ol class="chain">'+merge(steps).map(s=>'<li><b>'+esc(s.name)+(s.times>1?' ×'+s.times:'')+'</b><small>'+esc(hint(s))+'</small></li>').join('')+'</ol>';
  const tag=n=>n.guide?' <span class="inGuide">in your guide</span>':'';
  const stats=n=>(n.stats||[]).join(' · ');

  function rotation(r){
    const v=verdict(r),n=r.now,speeds=['Fast','Normal','Relaxed'];
    return '<section class="card advice"><span class="eyebrow">'+icon('pulse')+'Best rotation against one boss</span><h2>'+esc(v.title)+'</h2><p>'+esc(v.text)+'</p>'+
      (v.hold?'':chain(n.loop)+'<div class="miniStats">'+n.pace.map((p,i)=>'<div><strong class="'+(p.gain>0?'gain':'loss')+'">'+pct(p.gain)+'</strong><small>'+speeds[i]+' · '+p.delay+'s per change</small></div>').join('')+'</div>')+
      (n.short?'<p>You will run out of mana at times. Fill those gaps with '+esc(r.attack)+'.</p>':'')+
      '<h3>After a successful parry</h3>'+chain(n.opener)+
      '<p>'+pct(n.burst/n.burstHold-1)+' over the first '+r.burstWindow+' seconds compared with holding '+esc(r.attack)+' after the same parry.</p></section>';
  }
  function skills(r){
    return '<section class="card"><h2>'+icon('gem')+'What each skill is worth</h2><p>The best rotation that includes each skill, compared with holding '+esc(r.attack)+'.</p><div class="swapScroll"><table><thead><tr><th>Skill</th><th>Damage per use</th><th>Time</th><th>Mana</th><th>Rotation</th></tr></thead><tbody>'+
      r.skills.map((s,i)=>'<tr><td>'+esc(s.name)+(s.cooldown?' <small>'+s.cooldown.toFixed(1)+'s cooldown</small>':'')+'</td><td>'+(s.hit?Math.round(s.hit):'—')+'</td><td>'+s.time.toFixed(2)+'s</td><td>'+Math.round(s.cost)+(s.perSecond?'/s':'')+'</td><td class="'+(!i?'':s.weave>0?'gain':'loss')+'" title="'+esc((s.loop||[]).join(' → '))+'">'+(!i?'Baseline':s.weave==null?'Not enough mana':pct(s.weave))+'</td></tr>').join('')+
      '</tbody></table></div>'+(r.unused.length?'<p>Not scored: '+esc(list(r.unused))+'. They deal no damage with your current weapons, or only give a buff.</p>':'')+
      (r.basic.length?'<p>Simple model only, special rules ignored: '+esc(list(r.basic))+'.</p>':'')+'</section>';
  }
  function passives(r){
    const side=r.passives[tab],next=side.next,both=n=>[n.damage>.0005&&pct(n.damage,1)+' damage',n.safe>.0005&&pct(n.safe,1)+' toughness'].filter(Boolean).join(', ');
    const idle=r.weak.filter(n=>n.damage+n.safe<.002);
    return '<section class="card" id="buildPassives"><div class="head"><h2>'+icon('route')+'Passive tree</h2><div class="tabs"><button data-goal="damage" aria-pressed="'+(tab==='damage')+'">Damage</button><button data-goal="safe" aria-pressed="'+(tab==='safe')+'">Toughness</button></div></div>'+
      (next.points?'<p class="lead">Your next '+next.points+' points, in order: '+both(next)+'</p><ol class="nodes">'+next.nodes.map(n=>'<li><b>'+esc(n.name)+'</b>'+tag(n)+'<small>'+esc(stats(n))+'</small></li>').join('')+'</ol>':'<p>Nothing within six points improves this.</p>')+
      '<h3>Best single targets per point</h3>'+side.rows.map(x=>'<div class="target"><span><b>'+esc(x.target.name)+'</b>'+tag(x.target)+'<small>'+esc(stats(x.target))+'</small></span><em>'+x.cost+(x.cost>1?' points':' point')+'</em><strong>'+both(x)+'</strong></div>').join('')+
      (r.guide.length?'<h3>Nearby in your guide</h3>'+r.guide.map(x=>'<div class="target"><span><b>'+esc(x.name)+'</b><small>'+esc(stats(x))+'</small></span><em>'+x.cost+(x.cost>1?' points':' point')+'</em><strong>'+both(x)+'</strong></div>').join(''):r.guided?'<p>None of your guide’s passives within six points add boss damage or toughness.</p>':'')+
      (idle.length?'<h3>Doing nothing in a boss fight</h3>'+idle.map(n=>'<div class="target"><span><b>'+esc(n.name)+'</b>'+tag(n)+'<small>'+esc(stats(n))+'</small></span></div>').join('')+'<p>These may still help while clearing. They are the first to refund if bosses are the problem.</p>':'')+'</section>';
  }
  // Name only what changes, because most of a suggested set is usually already in place.
  function swap(s){
    const out=s.current.filter(x=>!s.pick.includes(x)),add=s.pick.filter(x=>!s.current.includes(x));
    if(!add.length)return 'Remove '+list(out);
    return out.length?'Swap '+list(out)+' for '+list(add):'Add '+list(add);
  }
  function supports(r){
    const rows=list=>list.map(s=>'<div class="target"><span><b>'+esc(s.skill)+'</b><small>'+esc(s.keep?s.current.join(' + ')||'No supports':swap(s))+'</small></span><strong>'+(s.keep?'Keep':pct(s.gain,1))+'</strong></div>').join('');
    const alt=r.rebuild;
    return '<section class="card"><h2>'+icon('gem')+'Supports for this plan</h2><p>Up to tier '+r.tier+', within your attributes. Together: '+pct(r.supportGain,1)+' damage in a '+r.window+' second fight.</p>'+rows(r.supports)+
      (alt?'<h3>A bigger change worth trying: '+pct(alt.gain,1)+'</h3><p>'+esc(verdict(r,alt.now).title)+'</p>'+chain(alt.now.loop)+rows(alt.supports):'')+
      (r.behind.length?'<h3>Gems below your level</h3><p>'+r.behind.map(g=>esc(g.name)+' '+g.level+' → '+g.could).join(' · ')+'</p>':'')+'</section>';
  }
  function fresh(r){
    if(!r.fresh.length)return '';
    return '<section class="card"><h2>'+icon('arrow')+'Skills you could pick up</h2><p>Best boss rotation with each one and good supports, compared with your best plan.</p>'+
      r.fresh.map(f=>'<div class="target"><span><b>'+esc(f.name)+'</b><small>'+esc(f.supports.length?'with '+f.supports.join(' + '):'no supports fit your attributes')+' · '+Math.round(f.alone)+' damage per second on its own</small></span><strong class="'+(f.gain>0?'gain':'loss')+'">'+pct(f.gain)+'</strong></div>').join('')+
      '<p>This counts one target only. A skill that hits groups can still be the better choice for clearing.</p></section>';
  }
  function draw(r){
    const old=data.level>r.level?'<p class="stale">This save is from level '+r.level+'. You are now level '+data.level+', so reimport in Path of Building and save.</p>':'';
    return old+'<div class="insightGrid"><div class="insightStack">'+rotation(r)+supports(r)+skills(r)+'</div><div class="insightStack">'+passives(r)+fresh(r)+'</div></div>'+
      '<p class="limits">'+esc(Survival.enemy(r))+'. '+(r.combos+r.tested).toLocaleString('en-US')+' setups measured with Path of Building, then played out in a '+r.window+' second simulated fight. Assumes every hit lands, Parried lasts '+r.parry.duration.toFixed(1)+' seconds (from community guides, not game data), entering a stance takes no longer than the skill itself, and Perforate’s drill hits three times. Ruptured bleeding, Intimidate’s shockwaves and bonuses against bleeding enemies are not counted. Attribute points on the way count as zero.</p>';
  }
  function paint(){
    const box=$('build');
    if(!box||box.hidden)return;
    const now=data?.player&&key(ask());
    const head='<div class="labTitle"><h2>Build</h2><span class="mode">Calculated from your save</span><div class="grow"></div></div>';
    const wait='<section class="card"><h2>'+icon('clock')+'Working out your build…</h2><p>Testing skills, supports and passives together. This takes about a minute after each new save, and runs at low priority so it will not slow the game.</p></section>';
    box.innerHTML=head+(shown===now&&report?draw(report):failed===now?html:wait);
    for(const b of box.querySelectorAll('[data-goal]'))b.onclick=()=>{tab=b.dataset.goal;paint()};
  }
  async function load(){
    if(!data?.player||busy)return;
    const q=ask(),k=key(q);
    busy=k;
    try{
      const response=await fetch('/api/plan?'+new URLSearchParams(q),{headers:{'X-Advisor':'compare'},cache:'no-store'});
      const r=await response.json();
      if(k!==key(ask()))return;
      if(response.ok){
        const same=shown===k&&JSON.stringify(report)===JSON.stringify(r);
        report=r;shown=k;failed='';
        if(!same)paint();
      }else{
        html='<section class="card"><h2>No build to calculate</h2><p>'+(response.status===404?'Import '+esc(q.player)+' in Path of Building and save under that name.':esc(r.detail||'Could not calculate this save.'))+'</p></section>';
        failed=k;shown='';paint();
      }
    }catch{
      if(shown!==k){html='<section class="card"><h2>Unavailable right now</h2><p>Retrying in half a minute…</p></section>';failed=k;paint()}
    }finally{
      busy='';
      if(data?.player&&k!==key(ask()))load();
    }
  }
  function show(){paint();load()}
  // Keep it ready in the background. The server answers from memory until the save or the enemy changes.
  if(typeof window!=='undefined'){setInterval(load,30000);window.addEventListener('journal-ready',()=>setTimeout(load,4000),{once:true})}
  return {show,verdict,merge,hint,pct,swap};
})();
if(typeof module!=='undefined')module.exports=BuildPlan;
