'use strict';
// What to do with a drop, at a glance while playing. No history: RF doesn't want a recap here (2026-12-31).
// The rules match coach/selling.md. The values come from the What sells tab's price list, so refreshing that list is enough.
const PlayMode=(()=>{
  const S=typeof Sells!=='undefined'?Sells:require('./sells.js');
  const each=name=>S.priced.list.find(r=>r.name===name).each;
  const num=v=>v>=.095?String(Math.round(v*10)/10):v.toFixed(2);
  const shard=name=>num(each(name)/10)+' exalted'; // ten shards make one orb
  const quality=()=>{
    const v=['Blacksmith\'s Whetstone','Armourer\'s Scrap','Arcanist\'s Etcher'].map(each);
    return num(Math.min(...v))+' to '+num(Math.max(...v))+' exalted for each 5%';
  };
  const go=(part,label)=>'<button class="goSells" data-part="'+part+'">'+label+'</button>';
  // [what it is, what to do, why or how, worth, 'key' to highlight it]. The first line that fits wins, so order matters.
  const tables=()=>[
    ['White and blue gear',[
      ['White Heavy or Utility Belt','List','Or use a spare Orb of Chance on it. Red beam.','Price-check first'],
      ['Extra sockets, or 21%+ quality','Price-check','List it. If it’s cheap, salvage it.','Varies'],
      ['5%+ quality','Salvage','The main reason to pick up white and blue gear. No need to identify it.',quality(),'key'],
      ['Blue with teal text','Price-check','Identify it first.','Varies'],
      ['Any other blue','Leave','Disenchanting isn’t worth the bag space.',shard('Orb of Transmutation')],
      ['Any other white','Leave','It can’t be disenchanted.','A little gold'],
    ]],
    ['Yellows and uniques',[
      ['Yellow that matches its card','List','Teal text first. '+go('Yellow','Yellow cards'),'1 exalted or more'],
      ['Any other yellow with 5%+ quality','Salvage','',quality()],
      ['Any other yellow','Disenchant','Or sell it to a vendor if you need gold.',shard('Regal Orb')],
      ['Unique on the list','Price-check','Then list it. '+go('Unique','Uniques list'),S.uniques.least+' exalted or more'],
      ['Any other unique','Disenchant','Or keep it for the anvil.',shard('Orb of Chance')],
    ]],
  ];
  const kind=act=>act==='Leave'?'leave':act==='List'||act==='Price-check'?'sell':'break';
  const table=([title,rows])=>'<section class="card loot"><h2>'+title+'</h2><table><thead><tr><th>What it is</th><th>Do this</th><th>Worth about</th></tr></thead><tbody>'+
    rows.map(([what,act,how,worth,key=''])=>'<tr class="'+kind(act)+' '+key+'"><th scope="row">'+what+'</th><td><b>'+act+'</b>'+(how?'<small>'+how+'</small>':'')+'</td><td>'+worth+'</td></tr>').join('')+'</tbody></table></section>';
  const html=()=>'<div class="labTitle"><h2>What to do with loot</h2><span class="mode">First line that fits wins</span></div>'+
    '<div class="lootGrid">'+tables().map(table).join('')+'</div>'+
    '<section class="card loot"><h2>How</h2><dl>'+
      '<dt>Price-check</dt><dd>Hold Shift+Alt and click it, in town or your hideout.</dd>'+
      '<dt>List</dt><dd>Put it in your Merchant’s Tab, through Ange.</dd>'+
      '<dt>Salvage</dt><dd>Use the Salvage Bench. Sell the orbs on Ange’s Currency Exchange.</dd>'+
      '<dt>Disenchant</dt><dd>Use a vendor in town. Ten shards make one orb.</dd></dl></section>'+
    '<section class="card" id="survival"></section>'+
    '<p class="limits">Values are poe.ninja’s averages from '+S.priced.date+'. One orb for each 5% of quality comes from guides and isn’t checked in game yet.</p>';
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
  return {render,html,tables};
})();
if(typeof module!=='undefined')module.exports=PlayMode;
