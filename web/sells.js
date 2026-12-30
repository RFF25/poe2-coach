'use strict';
// Which spare yellows are worth listing, and what runes, alloys and other Runeshape rewards sell for. The yellow numbers live only here; coach/selling.md has the routine around them.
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
  // Runes, alloys and other Runeshape rewards, in exalted each. A third value of 1 means it hardly trades (under 500 exalted a day).
  // One day's averages from poe.ninja, so replace the whole list and the date together. RF sells all of these and uses none.
  const priced={date:'2026-12-30',chaos:24,divine:350,list:[
    // Alloys and Verisium
    ['Celestial Alloy',290], ['Transcendent Alloy',91], ['Warding Starlit Ore',72], ['Sovereign Alloy',63], ['The Runebinder\'s Alloy',62],
    ['The Runefather\'s Alloy',47], ['Olroth\'s Crest of the Sun',34], ['Prismatic Alloy',22], ['Liquid Verisium',21], ['Runic Alloy',20],
    ['Protective Alloy',17], ['Mystic Alloy',17], ['Adaptive Alloy',11], ['Expansive Alloy',7.6], ['Cyclonic Alloy',7.6], ['Swift Alloy',5.5],
    ['Revered Starlit Ore',4.2,1], ['Veridical Starlit Ore',4.2,1], ['Venerable Starlit Ore',2.4,1], ['Uhtred\'s Crest of the Chalice',2.2],
    ['Exceptional Verisium',1.8], ['Vorana\'s Crest of the Scythe',0.38,1], ['Medved\'s Crest of the Circle',0.26,1], ['Verisium',0.023],
    // Runes
    ['Aldur\'s Legacy',89000], ['Emergent Protection',6000], ['Emergent Vigour',5300], ['Emergent Possibility',2700],
    ['Greater Rune of Alacrity',1600], ['Perfect Stone Rune',990], ['Perfect Charging Rune',940], ['Perfect Inspiration Rune',820],
    ['Perfect Iron Rune',720], ['Perfect Ward Rune',700], ['Perfect Body Rune',640], ['Perfect Mind Rune',640], ['Perfect Storm Rune',630],
    ['Perfect Robust Rune',630], ['Perfect Adept Rune',620], ['Perfect Rebirth Rune',620], ['Perfect Resolve Rune',620], ['Perfect Desert Rune',610],
    ['Perfect Glacial Rune',610], ['Astrid\'s Creativity',540], ['Greater Rune of Leadership',430], ['Lesser Charging Rune',350,1],
    ['Cadigan\'s Epiphany',240], ['Serle\'s Triumph',230], ['Masterwork Rune',200], ['Kolr\'s Hunt',170], ['Uhtred\'s Sidereus',170],
    ['Katla\'s Gloom',150], ['Charging Rune',120,1], ['Warding Rune of Desperation',88,1], ['Rune of Renown',79], ['Greater Rune of Nobility',75],
    ['Rune of Foundations',74], ['Vorana\'s Carnage',69], ['Greater Rune of Tithing',68], ['Hedgewitch Assandra\'s Rune of Wisdom',53],
    ['Farrul\'s Rune of the Chase',51], ['Medved\'s Tending',41], ['Ancient Rune of Detonation',28,1], ['Iron Rune',27],
    ['Ancient Rune of the Titan',24,1], ['Warding Rune of Salvaging',24,1], ['Countess Seske\'s Rune of Archery',23], ['Rune of Liberation',21],
    ['Rune of Reach',19], ['Rune of the Hunt',19], ['Saqawal\'s Rune of the Sky',16], ['Craiceann\'s Rune of Warding',15], ['Lesser Body Rune',15],
    ['Betrayal of Aldur',12], ['Fenumus\' Rune of Agony',12], ['Warding Rune of Obsession',12,1], ['Lesser Robust Rune',12], ['Body Rune',11],
    ['Courtesan Mannan\'s Rune of Cruelty',11], ['Rune of Vital Flame',11,1], ['Warding Rune of Nourishment',11,1], ['Warding Rune of Heart',9.7],
    ['Thrud\'s Might',9.4,1], ['Rune of the Blossom',9], ['Lesser Iron Rune',9], ['Farrul\'s Rune of the Hunt',8.9],
    ['Ancient Rune of Witchcraft',8.8], ['Saqawal\'s Rune of Erosion',8.8], ['The Greatwolf\'s Rune of Willpower',8.8], ['Rune of Accumulation',8.8],
    ['Warding Rune of Armature',7.7,1], ['Emergent Instinct',7.5,1], ['Warding Rune of Annihilation',7.5,1], ['Robust Rune',7.1],
    ['Warding Rune of Disintegration',6.4,1], ['Rune of Vitality',6.3,1], ['Passion of Aldur',6.1,1], ['Ancient Rune of Prowess',5.8,1],
    ['Warding Rune of Reinforcement',5.8], ['Desert Rune',5.8,1], ['Fenumus\' Rune of Draining',5.7], ['Greater Robust Rune',5.7],
    ['Lesser Adept Rune',5.7,1], ['Fenumus\' Rune of Spinning',5.6], ['Resolve Rune',5.4,1], ['Breath of Aldur',5.3,1], ['Storm Rune',5.1],
    ['Glacial Rune',4.9], ['Ancient Rune of Shattering',4.8,1], ['Adept Rune',4.7,1], ['Lesser Glacial Rune',4.6],
    ['Saqawal\'s Rune of Memory',4.6,1], ['The Greatwolf\'s Rune of Claws',4.5], ['Warding Rune of Bodyguards',4.2,1], ['Greater Ward Rune',4.1,1],
    ['Ancient Rune of Splinters',4,1], ['Lesser Ward Rune',4,1], ['Greater Body Rune',3.9], ['Lesser Resolve Rune',3.8,1],
    ['Thane Grannell\'s Rune of Mastery',3.8,1], ['Warding Rune of Glancing',3.8,1], ['Ancient Rune of Retaliation',3.6,1],
    ['Ancient Rune of the Horde',3.4,1], ['Ward Rune',3.2,1], ['Greater Iron Rune',3.2], ['Rebirth Rune',3.2,1],
    ['Thane Girt\'s Rune of Wildness',3,1], ['Ancient Rune of Mechanism',2.7,1], ['Rune of the Prism',2.7,1], ['Warding Rune of Equinox',2.4,1],
    ['Ancient Rune of Discovery',2,1], ['Ancient Rune of Extraction',2,1], ['Lesser Storm Rune',2], ['Ire of Aldur',1.9,1], ['Mind Rune',1.9,1],
    ['Thane Myrk\'s Rune of Summer',1.9,1], ['Inspiration Rune',1.8,1], ['Rune of Consistency',1.8,1], ['Thane Leld\'s Rune of Spring',1.7,1],
    ['Greater Charging Rune',1.7,1], ['Ancient Rune of Dueling',1.6,1], ['Lesser Rebirth Rune',1.6,1], ['Farrul\'s Rune of Grace',1.6,1],
    ['Lady Hestra\'s Rune of Winter',1.6,1], ['Rune of Culmination',1.5,1], ['Craiceann\'s Rune of Recovery',1.3,1], ['Greater Adept Rune',1.3,1],
    ['Ancient Rune of Decay',1.2,1], ['Lesser Desert Rune',1.2,1], ['Greater Resolve Rune',1.1,1], ['Ancient Rune of Animosity',1,1],
    ['Ancient Rune of Blades',1,1], ['Warding Rune of Hollowing',1,1], ['Warding Rune of Stability',1,1], ['Warding Rune of Protection',0.96,1],
    ['Warding Rune of Symbiosis',0.92,1], ['Warding Rune of Courage',0.91,1], ['Rune of Confrontation',0.89,1], ['Greater Storm Rune',0.83],
    ['Greater Rebirth Rune',0.82,1], ['Lesser Inspiration Rune',0.75,1], ['Greater Mind Rune',0.66,1], ['Greater Desert Rune',0.61],
    ['Greater Glacial Rune',0.59], ['Stone Rune',0.58,1], ['Ancient Rune of Control',0.5,1], ['Lesser Stone Rune',0.37,1],
    ['Lesser Mind Rune',0.25,1], ['Greater Inspiration Rune',0.23,1], ['Greater Stone Rune',0.18,1],
    // Flux and logbooks
    ['Perfect Flux',12000], ['Void Flux',48], ['Blazing Flux',31], ['Chilling Flux',31], ['Crackling Flux',25], ['Thaumaturgic Flux (Level 20)',16],
    ['Expedition Logbook',16], ['Thaumaturgic Flux (Level 13)',3.6,1], ['Thaumaturgic Flux (Level 15)',3.2,1], ['Thaumaturgic Flux (Level 19)',2,1],
    ['Thaumaturgic Flux (Level 17)',1.8,1], ['Thaumaturgic Flux (Level 18)',0.93,1], ['Thaumaturgic Flux (Level 16)',0.83,1],
    // Orbs and other currency
    ['Mirror of Kalandra',1300000], ['Hinekora\'s Lock',270000], ['Fracturing Orb',1300], ['Perfect Chaos Orb',1300], ['Orb of Extraction',950],
    ['Perfect Exalted Orb',920], ['Vaal Catalysing Infuser',800], ['Architect\'s Orb',740], ['Vaal Cultivation Orb',490],
    ['Vaal Blacksmith\'s Infuser',370], ['Divine Orb',350], ['Core Destabiliser',340], ['Orb of Annulment',160], ['Crystallised Corruption',160],
    ['Kamasa\'s Orb of Sacrifice',120], ['Perfect Jeweller\'s Orb',100], ['Cryptic Key',73], ['Greater Chaos Orb',73],
    ['Perfect Orb of Augmentation',59], ['Ancient Infuser',57], ['Vaal Armourer\'s Infuser',52], ['Kopec\'s Orb of Sacrifice',35], ['Chaos Orb',24],
    ['Perfect Regal Orb',19], ['Perfect Orb of Transmutation',14], ['Yaomac\'s Orb of Sacrifice',11], ['Orb of Chance',7.9],
    ['Yugul\'s Orb of Sacrifice',4.6,1], ['Gemcutter\'s Prism',4], ['Vaal Orb',4], ['Greater Exalted Orb',3.7], ['Glassblower\'s Bauble',2.6],
    ['Greater Regal Orb',2.1], ['Vaal Arcanist\'s Infuser',2], ['Arcanist\'s Etcher',1.9], ['Armourer\'s Scrap',1.9], ['Greater Jeweller\'s Orb',1.7],
    ['Blacksmith\'s Whetstone',1.6], ['Artificer\'s Orb',1.1], ['Orb of Alchemy',1], ['Regal Orb',0.74], ['Greater Orb of Augmentation',0.36],
    ['Orb of Augmentation',0.28], ['Orb of Transmutation',0.26], ['Vaal Siphoner',0.21,1], ['Greater Orb of Transmutation',0.19],
    ['Lesser Jeweller\'s Orb',0.035,1], ['Scroll of Wisdom',0.017]
  ]};
  const list=(title,lines)=>lines.length?'<h3>'+title+'</h3><ul>'+lines.map(x=>'<li>'+safe(x)+'</li>').join('')+'</ul>':'';
  const card=i=>'<section class="card sellItem"><h2>'+safe(i.name)+'</h2><small>For '+safe(i.who)+'</small>'+(i.need?'<p class="need">'+safe(i.need)+'</p>':'')+
    list('List it with any one of these',i.alone)+list(i.alone.length?'Or with two of these':'List it with two of these',i.two)+'</section>';
  const num=v=>v>=100?Math.round(v).toLocaleString('en-US'):String(+v.toPrecision(2));
  const also=v=>v>=priced.divine?num(v/priced.divine)+' Divine':v>=priced.chaos?num(v/priced.chaos)+' Chaos':'';
  const bands=[['Worth 100 or more',100],['Worth 20 to 99',20],['Worth 5 to 19',5],['Under 5: only if nothing better is offered',0]];
  // "3x regal" finds Regal Orbs and prices three of them.
  function rows(query){
    const m=/^\s*(?:(\d+)\s*x\s+)?(.*?)\s*$/i.exec(String(query||'').replaceAll('’',"'")),count=Number(m[1])||1,words=m[2].toLowerCase().split(/\s+/).filter(Boolean);
    return priced.list.filter(([name])=>words.every(w=>name.toLowerCase().includes(w)))
      .map(([name,each,thin])=>({name:(count>1?count+'x ':'')+name,value:each*count,thin:!!thin})).sort((a,b)=>b.value-a.value);
  }
  function runeList(query){
    const found=rows(query);
    if(!found.length)return '<p class="need">Nothing by that name. Check it on the Currency Exchange, or ask the coach.</p>';
    return bands.map(([title,min],i)=>{
      const part=found.filter(r=>r.value>=min&&(!i||r.value<bands[i-1][1]));
      return part.length?'<section class="card runeBand"><h2>'+title+'</h2><ul>'+part.map(r=>'<li><span>'+safe(r.name)+(r.thin?' <small>hardly trades</small>':'')+'</span><b>'+num(r.value)+'</b><small>'+also(r.value)+'</small></li>').join('')+'</ul></section>':'';
    }).join('');
  }
  function runes(now=Date.now()){
    const days=Math.floor((now-Date.parse(priced.date))/864e5);
    return '<section class="card sellRule"><ol><li><b>Choosing a Runeshape reward?</b> Take the highest number.</li>'+
      '<li><b>Selling:</b> check the top line of Available Trades on the Currency Exchange first. Ask for Chaos when it’s worth 1 Chaos or more; it costs less gold.</li></ol>'+
      '<label for="runeFind">Find a reward. For a stack, type it as “3x regal”.</label><input id="runeFind" type="search" autocomplete="off" placeholder="Rune, alloy, flux or orb"></section>'+
      (days>7?'<p class="need">These prices are '+days+' days old. Ask the coach to refresh them.</p>':'')+
      '<div id="runeList">'+runeList('')+'</div>'+
      '<p class="limits">Exalted Orbs each: poe.ninja’s daily averages from '+priced.date+', when 1 Chaos was about '+priced.chaos+' and 1 Divine about '+priced.divine+'. “Hardly trades” means the price is a guess and it may not sell.</p>';
  }
  const html=()=>'<div class="labTitle"><h2>What sells</h2><div class="sellPick"><button id="sellYellows" aria-pressed="true">Yellow items</button><button id="sellRunes" aria-pressed="false">Runes and alloys</button></div></div>'+
    '<div id="yellowPart">'+yellows()+'</div><div id="runePart" hidden>'+runes()+'</div>';
  const yellows=()=>
    '<section class="card sellRule"><ol><li><b>Find the item type below.</b> Ignore every stat that isn’t on its card.</li>'+
    '<li><b>It matches:</b> list it at Ange for 1 exalted. If it beats the card easily, ask 3, then 1 next session.</li>'+
    '<li><b>It doesn’t match:</b> sell it to a vendor if you need gold. Otherwise disenchant it.</li></ol>'+
    '<p>Looks like a Divine or more? Ask the coach first. Uniques and jewels aren’t covered here.</p></section>'+
    '<div class="sellGrid">'+items.map(card).join('')+'</div>'+
    '<p class="limits">The numbers are strong rolls for drops from item level 65 to 75, from Path of Building 0.26.0’s game data. Which stats buyers pay for is the coach’s judgement, not sales data. Tell the coach what sells and what sits.</p>';
  function show(){const box=document.getElementById('sells');if(!box.children.length){box.innerHTML=html();wire()}}
  function wire(){
    const $=id=>document.getElementById(id);
    const pick=on=>{$('runePart').hidden=!on;$('yellowPart').hidden=on;$('sellRunes').setAttribute('aria-pressed',String(on));$('sellYellows').setAttribute('aria-pressed',String(!on))};
    $('sellRunes').onclick=()=>pick(true);
    $('sellYellows').onclick=()=>pick(false);
    $('runeFind').oninput=e=>{$('runeList').innerHTML=runeList(e.target.value)};
  }
  return {items,priced,rows,runeList,runes,html,show};
})();
if(typeof module!=='undefined')module.exports=Sells;
