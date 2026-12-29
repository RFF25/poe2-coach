'use strict';
// Which spare yellows are worth listing. The numbers live only here; coach/selling.md has the routine around them.
// They are strong rolls for drops from item level 65 to 75, read from PoB 0.26.0's ModItem.lua.
// What buyers want is the coach's judgement, so change a line when RF learns what sells.
const Sells=(()=>{
  const safe=v=>String(v??'').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
  const res='Fire, cold or lightning resistance 31%+ (each one counts)',chaos='Chaos resistance 16%+';
  const added='Added attack damage: up to 18+ physical, or up to 48+ lightning';
  const items=[
    {name:'Boots',who:'everyone',need:'Skip anything under 25% movement speed.',
      alone:['30% movement speed with any life or resistance'],two:['Life 120+',res,chaos]},
    {name:'Gloves',who:'attack builds',alone:['+2 melee skill levels'],two:['Attack speed 14%+',added,'Critical hit chance 30%+','Life 120+',res,chaos]},
    {name:'Helmet',who:'everyone; minion builds pay most',alone:['+2 minion skill levels'],two:['Life 140+','Critical hit chance 30%+',res,chaos]},
    {name:'Body armour',who:'everyone',alone:['Spirit 50+'],two:['Life 160+','92%+ increased armour, evasion or energy shield',res,chaos]},
    {name:'Belt',who:'everyone',alone:[],two:['Life 140+',res,chaos]},
    {name:'Ring',who:'everyone',alone:[],two:['Life 100+',res,'All elemental resistances 12%+',chaos,added,'Rarity of items found 15%+','Cast speed 17%+']},
    {name:'Amulet',who:'everyone',alone:['+2 or +3 levels to any skill type','Spirit 43+'],two:['Life 120+','Critical damage bonus 30%+','All elemental resistances 12%+',res,'Rarity of items found 15%+','Cast speed 19%+']},
    {name:'One-hand melee',who:'attack builds',alone:['135%+ physical damage','+3 melee skill levels'],two:['110%+ physical damage','Added physical damage, up to 36+','Added lightning damage, up to 111+','Attack speed 20%+']},
    {name:'Two-hand melee',who:'attack builds',alone:['135%+ physical damage','+4 melee skill levels'],two:['110%+ physical damage','Added physical damage, up to 46+','Added lightning damage, up to 154+','Attack speed 20%+']},
    {name:'Bow or crossbow',who:'ranged builds',alone:['135%+ physical damage','Bow: +3 projectile skill levels','Crossbow: +4 projectile skill levels'],two:['110%+ physical damage','Added physical damage, up to 36+','Added lightning damage, up to 111+','Attack speed 14%+','Bow: 75%+ chance for an additional projectile']},
    {name:'Wand',who:'casters',alone:['+3 to all spell levels','+4 to one type of spell'],two:['42%+ more spell damage','25%+ damage as extra fire, cold or lightning','Cast speed 22%+','Spell critical hit chance 54%+','+3 to one type of spell']},
    {name:'Staff',who:'casters',alone:['+3 to all spell levels','+4 to one type of spell'],two:['67%+ more spell damage','49%+ damage as extra fire, cold or lightning','Cast speed 34%+','Spell critical hit chance 80%+']},
    {name:'Sceptre',who:'minion builds',alone:['+3 minion skill levels'],two:['51%+ increased Spirit','Allies deal 75%+ increased damage','Minions have 41%+ increased life']},
    {name:'Shield',who:'defensive builds',need:'Weak demand, so be picky.',alone:[],two:['Life 160+','92%+ increased armour, evasion or energy shield','25%+ increased block chance','+1% or more to a maximum resistance']},
    {name:'Focus',who:'casters',need:'Weak demand, so be picky.',alone:[],two:['+1 to all spell levels','20%+ more spell damage','Cast speed 22%+','Spell critical hit chance 54%+']},
    {name:'Quiver',who:'bow builds',need:'Weak demand, so be picky.',alone:[],two:['Attack speed 14%+',added,'Critical hit chance for attacks 30%+']}
  ];
  const list=(title,lines)=>lines.length?'<h3>'+title+'</h3><ul>'+lines.map(x=>'<li>'+safe(x)+'</li>').join('')+'</ul>':'';
  const card=i=>'<section class="card sellItem"><h2>'+safe(i.name)+'</h2><small>For '+safe(i.who)+'</small>'+(i.need?'<p class="need">'+safe(i.need)+'</p>':'')+
    list('List it with any one of these',i.alone)+list(i.alone.length?'Or with two of these':'List it with two of these',i.two)+'</section>';
  const html=()=>'<div class="labTitle"><h2>What sells</h2><span class="mode">Yellow items from maps</span></div>'+
    '<section class="card sellRule"><ol><li><b>Find the item type below.</b> Ignore every stat that isn’t on its card.</li>'+
    '<li><b>It matches:</b> list it at Ange for 1 exalted. If it beats the card easily, ask 3, then 1 next session.</li>'+
    '<li><b>It doesn’t match:</b> sell it to a vendor if you need gold. Otherwise disenchant it.</li></ol>'+
    '<p>Looks like a Divine or more? Ask the coach first. Uniques and jewels aren’t covered here.</p></section>'+
    '<div class="sellGrid">'+items.map(card).join('')+'</div>'+
    '<p class="limits">The numbers are strong rolls for drops from item level 65 to 75, from Path of Building 0.26.0’s game data. Which stats buyers pay for is the coach’s judgement, not sales data. Tell the coach what sells and what sits.</p>';
  function show(){const box=document.getElementById('sells');if(!box.children.length)box.innerHTML=html()}
  return {items,html,show};
})();
if(typeof module!=='undefined')module.exports=Sells;
