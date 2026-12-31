'use strict';
// What to do with a drop, at a glance while playing. No history: RF doesn't want a recap here (2026-12-31).
// The rules match coach/selling.md. The values come from the What sells tab's price list, so refreshing that list is enough.
const PlayMode=(()=>{
  const S=typeof Sells!=='undefined'?Sells:require('./sells.js');
  const each=name=>S.priced.list.find(r=>r.name===name).each;
  const num=v=>v>=.095?String(Math.round(v*10)/10):v.toFixed(2);
  const shard=name=>num(each(name)/10)+' exalted'; // ten shards make one orb
  const quality=()=>{
    const v=['Blacksmith\'s Whetstone','Armourer\'s Scrap','Arcanist\'s Etcher','Glassblower\'s Bauble'].map(each);
    return num(Math.min(...v))+' to '+num(Math.max(...v))+' exalted for each 5%';
  };
  const go=(part,label)=>'<button class="goSells" data-part="'+part+'">'+label+'</button>';
  // RF, 2026-12-31: reading and listing take too long. So only these three kinds of drop get looked at, and each has a fixed price.
  // The belt price is from trade chat ads that night, 15 to 25 Divine for 20 to 30 belts.
  const looks=['+2 or more skill levels (+3 on a weapon)','30% movement speed','135% or more physical damage','43 or more Spirit'];
  // [what it is, what to do, why or how, worth]. The first line that fits wins, so order matters.
  const rows=()=>[
    ['White Heavy Belt or Utility Belt','List for 8 Chaos','Bought for Orb of Chance gambling. Red beam.','8 Chaos'],
    ['Yellow with teal text','Identify, quick look','List for 3 exalted if it has any one of these: <ul>'+looks.map(l=>'<li>'+l+'</li>').join('')+'</ul>','3 exalted or more'],
    ['Unique with any beam except brown','Look it up','List it if it’s worth '+S.priced.chaos+' exalted or more. '+go('Unique','Uniques list'),S.priced.chaos+' exalted or more'],
    ['Gear, flask or charm with 5%+ quality, or extra sockets','Salvage','Don’t read it or identify it. White and blue ones have a gold border.',quality()],
    ['Every other yellow and unique','Disenchant','Don’t read it.',shard('Regal Orb')+', or '+shard('Orb of Chance')+' for a unique'],
    ['Every other white and blue','Leave','','Nearly nothing'],
  ];
  const kind=act=>act==='Leave'?'leave':/^(Salvage|Disenchant)$/.test(act)?'break':'sell';
  const html=()=>'<div class="labTitle"><h2>What to do with loot</h2><span class="mode">First line that fits wins</span></div>'+
    '<section class="card loot"><table><thead><tr><th>What it is</th><th>Do this</th><th>Worth about</th></tr></thead><tbody>'+
    rows().map(([what,act,how,worth])=>'<tr class="'+kind(act)+'"><th scope="row">'+what+'</th><td><b>'+act+'</b>'+(how?'<small>'+how+'</small>':'')+'</td><td>'+worth+'</td></tr>').join('')+'</tbody></table>'+
    '<p><b>List once and forget it.</b> Don’t lower prices. If it’s still there next week, disenchant it.</p></section>'+
    '<section class="card loot"><h2>Where</h2><dl>'+
      '<dt>List</dt><dd>Ange, Manage Shop, then your Merchant’s Tab.</dd>'+
      '<dt>Salvage</dt><dd>The Salvage Bench. Sell the orbs on Ange’s Currency Exchange.</dd>'+
      '<dt>Disenchant</dt><dd>A vendor in town. Ten shards make one orb.</dd></dl></section>'+
    '<section class="card" id="survival"></section>'+
    '<p class="limits">Orb values are poe.ninja’s averages from '+S.priced.date+'. The belt price comes from trade chat ads on 2026-12-31, and 3 exalted is the coach’s guess. One orb for each 5% of quality comes from guides and the loot filter’s own notes, and isn’t checked in game yet.</p>';
  function render(){
    const root=$('play');
    if(!root.children.length){ // The journal redraws every few seconds, and this page doesn't change.
      root.innerHTML=html();
      root.onclick=e=>{
        const part=e.target.closest('.goSells')?.dataset.part;
        if(part){$('sellsNav').click();$('sell'+part+'s').click();scrollTo(0,0)}
      };
    }
    Survival.mount();
  }
  return {render,html,rows};
})();
if(typeof module!=='undefined')module.exports=PlayMode;
