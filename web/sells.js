'use strict';
// Which spare yellows are worth listing, which uniques sell as they are, and what runes, alloys, essences, uncut gems, orbs, white tablets and low Waystones sell for. The yellow numbers live only here; coach/selling.md has the routine around them.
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
  // Everything that sells on the Currency Exchange, plus white tablets and Waystones, in exalted each. A third value of 1 means it hardly trades (under 500 exalted a day).
  // One day's averages from poe.ninja, so replace the whole list and the date together. RF sells runes, alloys and essences rather than using them.
  const priced={date:'2026-12-30',chaos:20,divine:320,small:5,groups:{
    'Runes':[
      ['Aldur\'s Legacy',100000], ['Emergent Vigour',4800], ['Emergent Protection',4400], ['Emergent Possibility',2900],
      ['Greater Rune of Alacrity',1600], ['Perfect Charging Rune',840], ['Perfect Ward Rune',840], ['Perfect Adept Rune',830],
      ['Perfect Inspiration Rune',820], ['Perfect Rebirth Rune',810], ['Perfect Resolve Rune',810], ['Perfect Stone Rune',790],
      ['Perfect Desert Rune',780], ['Perfect Mind Rune',740], ['Perfect Storm Rune',740], ['Perfect Robust Rune',710],
      ['Perfect Body Rune',650], ['Perfect Glacial Rune',640], ['Perfect Iron Rune',630], ['Astrid\'s Creativity',510],
      ['Greater Rune of Leadership',350], ['Serle\'s Triumph',260], ['Cadigan\'s Epiphany',220], ['Uhtred\'s Sidereus',200],
      ['Masterwork Rune',190], ['Kolr\'s Hunt',190], ['Katla\'s Gloom',140], ['Vorana\'s Carnage',78], ['Rune of Renown',74],
      ['Farrul\'s Rune of the Chase',74], ['Greater Rune of Nobility',71], ['Rune of Foundations',71], ['Greater Rune of Tithing',59],
      ['Hedgewitch Assandra\'s Rune of Wisdom',45], ['Medved\'s Tending',33], ['Iron Rune',27], ['Countess Seske\'s Rune of Archery',21],
      ['Lesser Charging Rune',20,1], ['Charging Rune',20,1], ['Rune of Liberation',20], ['Thrud\'s Might',19,1],
      ['Saqawal\'s Rune of the Sky',19], ['Rune of the Hunt',19], ['Body Rune',17], ['The Greatwolf\'s Rune of Willpower',17],
      ['Craiceann\'s Rune of Warding',16], ['Rune of Reach',15], ['Lesser Robust Rune',15], ['Lesser Body Rune',14],
      ['Betrayal of Aldur',14], ['Courtesan Mannan\'s Rune of Cruelty',13], ['Fenumus\' Rune of Agony',13], ['Rune of the Blossom',11],
      ['Warding Rune of Heart',11], ['Farrul\'s Rune of the Hunt',10], ['Rune of Accumulation',10], ['Ancient Rune of Witchcraft',10],
      ['Saqawal\'s Rune of Erosion',9.9], ['Passion of Aldur',8.9], ['Fenumus\' Rune of Spinning',8.8], ['Emergent Instinct',8.8,1],
      ['Lesser Iron Rune',8.7], ['Robust Rune',8.7], ['Ancient Rune of Retaliation',7.8,1], ['Warding Rune of Bodyguards',7,1],
      ['Fenumus\' Rune of Draining',6.9], ['Ancient Rune of Splinters',6.9,1], ['Warding Rune of Annihilation',6.7,1],
      ['Breath of Aldur',6.5,1], ['Warding Rune of Armature',6.3,1], ['The Greatwolf\'s Rune of Claws',6.3],
      ['Warding Rune of Equinox',6.2,1], ['Greater Ward Rune',6.1,1], ['Ward Rune',5.8,1], ['Rune of Vitality',5.8,1], ['Storm Rune',5.7],
      ['Warding Rune of Courage',5.5,1], ['Inspiration Rune',5.5,1], ['Lesser Ward Rune',5.4,1], ['Resolve Rune',5.4,1],
      ['Warding Rune of Disintegration',5.1,1], ['Adept Rune',5.1,1], ['Desert Rune',5,1], ['Thane Grannell\'s Rune of Mastery',4.9],
      ['Warding Rune of Reinforcement',4.9], ['Lesser Adept Rune',4.9,1], ['Lesser Resolve Rune',4.9,1], ['Rune of the Prism',4.9,1],
      ['Rebirth Rune',4.5,1], ['Glacial Rune',4.4], ['Saqawal\'s Rune of Memory',4.2,1], ['Greater Robust Rune',4.2],
      ['Lesser Glacial Rune',4], ['Greater Iron Rune',3.9], ['Rune of Consistency',3.9,1], ['Ancient Rune of Shattering',3.9,1],
      ['Ancient Rune of Extraction',3.4,1], ['Ancient Rune of Discovery',3.4,1], ['Ancient Rune of the Horde',3.3,1],
      ['Thane Girt\'s Rune of Wildness',3.3,1], ['Greater Body Rune',3.1], ['Warding Rune of Nourishment',3,1], ['Ire of Aldur',3,1],
      ['Rune of Culmination',2.9,1], ['Warding Rune of Stability',2.9,1], ['Ancient Rune of Mechanism',2.8,1],
      ['Greater Charging Rune',2.7,1], ['Warding Rune of Glancing',2.4,1], ['Lesser Desert Rune',2,1], ['Lesser Storm Rune',2],
      ['Lady Hestra\'s Rune of Winter',2,1], ['Ancient Rune of Blades',1.9,1], ['Ancient Rune of the Titan',1.8,1],
      ['Farrul\'s Rune of Grace',1.7,1], ['Ancient Rune of Dueling',1.5,1], ['Craiceann\'s Rune of Recovery',1.4,1],
      ['Thane Leld\'s Rune of Spring',1.4,1], ['Thane Myrk\'s Rune of Summer',1.2,1], ['Lesser Rebirth Rune',1.1,1],
      ['Warding Rune of Salvaging',1.1,1], ['Ancient Rune of Detonation',1,1], ['Lesser Inspiration Rune',1,1],
      ['Warding Rune of Obsession',1,1], ['Rune of Confrontation',1,1], ['Greater Adept Rune',0.97,1], ['Warding Rune of Hollowing',0.93,1],
      ['Warding Rune of Protection',0.91,1], ['Greater Resolve Rune',0.9,1], ['Ancient Rune of Animosity',0.87,1],
      ['Warding Rune of Symbiosis',0.87,1], ['Rune of Vital Flame',0.75,1], ['Mind Rune',0.75,1], ['Ancient Rune of Decay',0.74,1],
      ['Stone Rune',0.73,1], ['Warding Rune of Desperation',0.67,1], ['Greater Storm Rune',0.59], ['Ancient Rune of Control',0.5,1],
      ['Lesser Stone Rune',0.5,1], ['Greater Desert Rune',0.47], ['Greater Glacial Rune',0.47], ['Greater Rebirth Rune',0.45,1],
      ['Ancient Rune of Prowess',0.4,1], ['Greater Mind Rune',0.33,1], ['Lesser Mind Rune',0.19,1], ['Greater Inspiration Rune',0.15,1],
      ['Greater Stone Rune',0.061,1]
    ],
    'Alloys':[
      ['Celestial Alloy',280], ['Transcendent Alloy',120], ['Warding Starlit Ore',62], ['Sovereign Alloy',54],
      ['The Runebinder\'s Alloy',52], ['The Runefather\'s Alloy',46], ['Protective Alloy',31], ['Adaptive Alloy',27],
      ['Olroth\'s Crest of the Sun',25], ['Prismatic Alloy',21], ['Runic Alloy',19], ['Liquid Verisium',19], ['Mystic Alloy',13],
      ['Swift Alloy',9], ['Cyclonic Alloy',8], ['Expansive Alloy',7.5], ['Revered Starlit Ore',6.1,1],
      ['Uhtred\'s Crest of the Chalice',3.3], ['Veridical Starlit Ore',1.8,1], ['Exceptional Verisium',1.6], ['Venerable Starlit Ore',1.3,1],
      ['Vorana\'s Crest of the Scythe',0.54,1], ['Medved\'s Crest of the Circle',0.24,1], ['Verisium',0.021]
    ],
    'Flux':[
      ['Perfect Flux',12000], ['Void Flux',36], ['Chilling Flux',26], ['Blazing Flux',26], ['Crackling Flux',23],
      ['Thaumaturgic Flux (Level 20)',15,1], ['Expedition Logbook',13], ['Thaumaturgic Flux (Level 15)',5.9,1],
      ['Thaumaturgic Flux (Level 19)',3.8,1], ['Thaumaturgic Flux (Level 13)',3.6,1], ['Thaumaturgic Flux (Level 17)',2,1],
      ['Thaumaturgic Flux (Level 18)',1,1], ['Thaumaturgic Flux (Level 16)',0.88,1]
    ],
    'Essences':[
      ['Essence of Horror',380], ['Bloodbound Essence',240], ['Essence of Hysteria',190], ['Essence of the Infinite',170],
      ['Essence of Opulence',55], ['Essence of the Sanguar',49,1], ['Essence of the Breach',44], ['Essence of Insanity',42],
      ['Lesser Essence of Alacrity',41,1], ['Perfect Essence of Haste',36], ['Perfect Essence of Battle',36], ['Essence of Abrasion',27],
      ['Greater Essence of Opulence',24], ['Essence of Delirium',19], ['Essence of Battle',18,1], ['Lesser Essence of Abrasion',16],
      ['Essence of Ice',16,1], ['Lesser Essence of Haste',14,1], ['Perfect Essence of Opulence',13], ['Essence of the Abyss',11],
      ['Lesser Essence of Opulence',11,1], ['Perfect Essence of Command',10], ['Essence of Flames',10,1], ['Greater Essence of Haste',9.9],
      ['Essence of Haste',8.6,1], ['Perfect Essence of Enhancement',8.5], ['Lesser Essence of the Infinite',8.3,1],
      ['Essence of the Body',8.1], ['Perfect Essence of Grounding',7.7], ['Lesser Essence of Ruin',7.4,1],
      ['Perfect Essence of the Infinite',5.9], ['Essence of Command',5.7,1], ['Lesser Essence of Grounding',5.2,1],
      ['Greater Essence of Ruin',4.9], ['Perfect Essence of Abrasion',4.4], ['Essence of Enhancement',4.1,1], ['Essence of Ruin',3.9,1],
      ['Perfect Essence of Flames',3.8], ['Perfect Essence of Ice',3.7], ['Perfect Essence of Electricity',3.3],
      ['Perfect Essence of the Mind',3.2], ['Lesser Essence of Command',3.1,1], ['Essence of Seeking',2.8,1], ['Essence of Thawing',2.5,1],
      ['Essence of Sorcery',2.4,1], ['Lesser Essence of the Body',2.4,1], ['Lesser Essence of Electricity',2.3,1],
      ['Essence of Insulation',2.3,1], ['Essence of Grounding',2.2,1], ['Perfect Essence of Seeking',2.1,1], ['Perfect Essence of Ruin',2,1],
      ['Lesser Essence of Sorcery',1.9,1], ['Essence of Alacrity',1.7,1], ['Essence of Electricity',1.7,1],
      ['Greater Essence of Abrasion',1.7], ['Greater Essence of Seeking',1.4,1], ['Lesser Essence of Enhancement',1.4,1],
      ['Greater Essence of Insulation',1.3], ['Lesser Essence of Thawing',1.3,1], ['Greater Essence of Command',1.1,1],
      ['Greater Essence of Grounding',1.1], ['Perfect Essence of Alacrity',1.1,1], ['Lesser Essence of Seeking',1,1],
      ['Lesser Essence of Battle',1,1], ['Perfect Essence of Sorcery',0.98,1], ['Greater Essence of Thawing',0.95],
      ['Essence of the Mind',0.94,1], ['Perfect Essence of Insulation',0.9,1], ['Lesser Essence of Ice',0.87,1],
      ['Perfect Essence of Thawing',0.87,1], ['Lesser Essence of Flames',0.85,1], ['Greater Essence of the Infinite',0.82,1],
      ['Greater Essence of Enhancement',0.79], ['Perfect Essence of the Body',0.77,1], ['Greater Essence of Sorcery',0.59,1],
      ['Greater Essence of Electricity',0.55,1], ['Lesser Essence of Insulation',0.54,1], ['Lesser Essence of the Mind',0.45,1],
      ['Greater Essence of the Body',0.32,1], ['Greater Essence of Ice',0.25,1], ['Greater Essence of Alacrity',0.22,1],
      ['Greater Essence of Flames',0.19,1], ['Greater Essence of Battle',0.16,1], ['Greater Essence of the Mind',0.11,1]
    ],
    'Uncut gems':[
      ['Uncut Spirit Gem (Level 20)',1400], ['Uncut Skill Gem (Level 20)',1200], ['Uncut Spirit Gem (Level 8)',380],
      ['Uncut Spirit Gem (Level 9)',100], ['Uncut Spirit Gem (Level 16)',78], ['Uncut Spirit Gem (Level 14)',72],
      ['Uncut Spirit Gem (Level 15)',71], ['Uncut Spirit Gem (Level 19)',59], ['Uncut Spirit Gem (Level 4)',33],
      ['Uncut Skill Gem (Level 19)',14], ['Uncut Skill Gem (Level 1)',14], ['Uncut Spirit Gem (Level 11)',13],
      ['Uncut Spirit Gem (Level 7)',11], ['Uncut Skill Gem (Level 7)',10], ['Uncut Spirit Gem (Level 18)',9.6],
      ['Uncut Spirit Gem (Level 5)',9.4], ['Uncut Spirit Gem (Level 17)',9.2], ['Uncut Support Gem (Level 5)',6.2],
      ['Uncut Spirit Gem (Level 13)',6.2], ['Uncut Skill Gem (Level 5)',5.3], ['Uncut Spirit Gem (Level 10)',5],
      ['Uncut Support Gem (Level 4)',4.5], ['Uncut Skill Gem (Level 11)',4.3], ['Uncut Spirit Gem (Level 12)',4.2],
      ['Uncut Spirit Gem (Level 6)',4.1,1], ['Uncut Support Gem (Level 3)',4], ['Uncut Skill Gem (Level 8)',3.6],
      ['Uncut Skill Gem (Level 2)',1.9,1], ['Uncut Skill Gem (Level 4)',1.7,1], ['Uncut Skill Gem (Level 3)',1.4,1],
      ['Uncut Skill Gem (Level 16)',1.3], ['Uncut Skill Gem (Level 13)',0.9], ['Uncut Skill Gem (Level 9)',0.9,1],
      ['Uncut Support Gem (Level 2)',0.88,1], ['Uncut Skill Gem (Level 10)',0.87,1], ['Uncut Skill Gem (Level 6)',0.75,1],
      ['Uncut Skill Gem (Level 14)',0.64,1], ['Uncut Skill Gem (Level 12)',0.61,1], ['Uncut Skill Gem (Level 15)',0.58,1],
      ['Uncut Support Gem (Level 1)',0.24,1], ['Uncut Skill Gem (Level 17)',0.2,1], ['Uncut Skill Gem (Level 18)',0.13,1]
    ],
    'Orbs':[
      ['Mirror of Kalandra',1200000], ['Hinekora\'s Lock',250000], ['Fracturing Orb',1200], ['Perfect Chaos Orb',1100],
      ['Orb of Extraction',960], ['Perfect Exalted Orb',880], ['Architect\'s Orb',750], ['Vaal Catalysing Infuser',740],
      ['Vaal Cultivation Orb',430], ['Vaal Blacksmith\'s Infuser',350], ['Core Destabiliser',350], ['Divine Orb',320],
      ['Crystallised Corruption',150], ['Orb of Annulment',140], ['Kamasa\'s Orb of Sacrifice',110], ['Perfect Jeweller\'s Orb',95],
      ['Perfect Orb of Augmentation',72], ['Cryptic Key',70], ['Greater Chaos Orb',59], ['Ancient Infuser',48],
      ['Vaal Armourer\'s Infuser',48], ['Kopec\'s Orb of Sacrifice',35], ['Chaos Orb',20], ['Perfect Regal Orb',17],
      ['Perfect Orb of Transmutation',14], ['Yaomac\'s Orb of Sacrifice',10,1], ['Orb of Chance',9.8], ['Greater Exalted Orb',4],
      ['Yugul\'s Orb of Sacrifice',3.9,1], ['Vaal Orb',3.7], ['Gemcutter\'s Prism',3.6], ['Glassblower\'s Bauble',2.6],
      ['Greater Regal Orb',2.3], ['Armourer\'s Scrap',2], ['Greater Jeweller\'s Orb',1.9], ['Vaal Siphoner',1.7,1],
      ['Arcanist\'s Etcher',1.6], ['Blacksmith\'s Whetstone',1.6], ['Orb of Alchemy',1.4], ['Artificer\'s Orb',0.98], ['Regal Orb',0.71],
      ['Vaal Arcanist\'s Infuser',0.54,1], ['Greater Orb of Augmentation',0.33], ['Orb of Transmutation',0.24], ['Orb of Augmentation',0.23],
      ['Greater Orb of Transmutation',0.2], ['Lesser Jeweller\'s Orb',0.055,1], ['Scroll of Wisdom',0.0087]
    ],
    // These two sell from the Merchant's Tab, so they are asking prices, not trades: poe.ninja for tablets, poe2way.com for Waystones (item level under 75).
    'Tablets':[
      ['White Abyss Tablet',100], ['White Ritual Tablet',100], ['White Irradiated Tablet',48], ['White Breach Tablet',38],
      ['White Delirium Tablet',34], ['White Expedition Tablet',34], ['White Temple Tablet',17]
    ],
    'Waystones':[
      ['White Waystone (Tier 1)',11], ['White Waystone (Tier 2)',10], ['White Waystone (Tier 3)',10], ['White Waystone (Tier 4)',8],
      ['White Waystone (Tier 5)',9]
    ]
  }};
  priced.list=Object.entries(priced.groups).flatMap(([kind,rows])=>rows.map(([name,each,thin])=>({kind,name,each,thin:!!thin})));
  // Uniques that sell as they are: poe.ninja asking price of 5 exalted or more, upgraded (Runeforged, Runemastered) versions left out.
  // Name, base, exalted. Replace the whole list and the date together.
  const uniques={date:'2026-12-30',least:5,divine:350,list:[
      ['Temporalis','Silk Robe',2389629], ['The Last Flame','Incense Relic',1398400], ['Voices','Sapphire',257655], ['Mageblood','Utility Belt',208560],
      ['Runeseeker\'s Call','Runic Fork',124855], ['Headhunter','Heavy Belt',103585], ['Rite of Passage','Golden Charm',69065], ['The Gnashing Sash','Wide Belt',61803],
      ['Kalandra\'s Touch','Ring',23407], ['The Master\'s Reach','Tethering Bands',14824], ['Grand Spectrum','Ruby',14648], ['Pale Sovereign\'s Demand','Diamond',13634],
      ['The Fallen Formation','Lamellar Mail',12319], ['Grand Spectrum','Sapphire',8740], ['Safrin\'s Resolve','Ring',6952], ['Bursting Decay','Unset Ring',3128],
      ['The Grand Project','Irradiated Tablet',2535], ['The Vertex','Tribal Mask',2531], ['Grand Spectrum','Emerald',2440], ['The Wanderer','Leather Vest',2194],
      ['Twisted Empyrean','Aberrant Sledge',2171], ['Heroic Tragedy','Timeless Jewel',2098], ['Morior Invictus','Grand Regalia',1853], ['Makoto','Cursed Blade',1810],
      ['Sandstorm Visage','Chain Tiara',1482], ['Anoint in Blood','Irradiated Tablet',1398], ['Against the Darkness','Time-Lost Diamond',1391], ['Hateforge','Moulded Mitts',1112],
      ['The Desperate Alliance','Vase Relic',1049], ['Visions of Paradise','Irradiated Tablet',1000], ['Agnar','Vampiric Longsword',966], ['The Taming','Prismatic Ring',911],
      ['Svalinn','Crucible Tower Shield',815], ['Death Articulated','Ornate Gauntlets',741], ['Belmund\'s Bane','Winged Dagger',724], ['Undying Hate','Timeless Jewel',699],
      ['Benevolence','Commander Sword',590], ['The Hallowed Monarch','Lavish Crown',563], ['Unforeseen Consequences','Abyss Tablet',538], ['Cradle of Blood','Anemic Flask',515],
      ['Lavianga\'s Spirits','Gargantuan Mana Flask',463], ['Astramentis','Stellar Amulet',417], ['Pragmatism','Maji Platemail',385], ['Rathpith Globe','Sacred Focus',362],
      ['Controlled Metamorphosis','Diamond',350], ['The Adorned','Diamond',350], ['Eshtera\'s Path','Ring',348], ['For Utopia','Stone Charm',346],
      ['The Fall of the Axe','Silver Charm',346], ['Sine Aequo','Grand Manchettes',339], ['Seven-League Step','Featherweight Boots',337], ['Kaom\'s Heart','Conqueror Plate',292],
      ['Original Sin','Amethyst Ring',260], ['Zaida\'s Longevity','Ring',260], ['Megalomaniac','Diamond',244], ['Guiding Palm of the Eye','Shrine Sceptre',241],
      ['Guiding Palm of the Heart','Shrine Sceptre',241], ['Guiding Palm of the Mind','Shrine Sceptre',215], ['Sacred Flame','Shrine Sceptre',188], ['Uhtred\'s Chalice','Transcendent Mana Flask',180],
      ['Loreweave','Ornate Ringmail',179], ['Brutus\' Lead Sprinkler','Morning Star',161], ['The Hammer of Faith','Giant Maul',161], ['Tabula Rasa','Garment',136],
      ['Sable Edge','Covetous Blade',134], ['Berek\'s Grip','Two-Stone Ring',130], ['Irongrasp','Knight Armour',130], ['Flesh Crucible','Diamond',122],
      ['Alpha\'s Howl','Plumed Cap',113], ['Cadiro\'s Gambit','Primed Quiver',113], ['Greymake','Brimmed Helm',113], ['Prism Guardian','Intricate Crest Shield',113],
      ['The Bringer of Rain','Decorated Helm',113], ['Crown of Eyes','Vermeil Circlet',107], ['Defiance of Destiny','Jade Amulet',104], ['Dream Fragments','Sapphire Ring',104],
      ['Sunsplinter','Array Buckler',91], ['Constricting Command','Viper Cap',80], ['Doomfletch','Composite Bow',80], ['Blackflame','Amethyst Ring',78],
      ['Freedom of Faith','Ritual Tablet',73], ['Heart of the Well','Diamond',73], ['Andvarius','Gold Ring',67], ['Fireflower','Solar Amulet',60],
      ['Greentusk','Sanctuary Sword',54], ['Marohi Erqi','Totemic Greatclub',54], ['Periphery','Heartwood Shortbow',54], ['The Flame of Hope','Tribal Bow',54],
      ['Byrnabas','Wide Belt',52], ['Coward\'s Legacy','Mail Belt',52], ['Hinekora\'s Will','Stellar Amulet',52], ['Xoph\'s Blood','Amber Amulet',52],
      ['Yoke of Suffering','Bloodstone Amulet',52], ['Melting Maelstrom','Ultimate Mana Flask',51], ['Nascent Hope','Thawing Charm',51], ['Leopold\'s Applause','Embroidered Gloves',50],
      ['Chernobog\'s Pillar','Blacksteel Tower Shield',45], ['Hand of Wisdom and Action','Spiral Wraps',45], ['Horror\'s Flight','Engraved Bracers',45], ['Maligaro\'s Virtuosity','Fine Bracers',45],
      ['Skin of the Loyal','Garment',45], ['Thrillsteel','Spired Greathelm',45], ['Treefingers','Riveted Mitts',45], ['Cloak of Flame','Silk Robe',43],
      ['Trampletoe','Trimmed Greaves',36], ['Berek\'s Pass','Two-Stone Ring',35], ['Fury of the King','Ashbark Talisman',35], ['Mjölner','Torment Club',35],
      ['Ryslatha\'s Coil','Ornate Belt',30], ['Winter\'s Bite','Glass Shank',29], ['Saitha\'s Spear','Barbed Spear',27], ['Sylvan\'s Effigy','Stoic Sceptre',27],
      ['The Searing Touch','Pyrophyte Staff',27], ['Berek\'s Respite','Two-Stone Ring',26], ['Olroth\'s Resolve','Ultimate Life Flask',26], ['Solerai\'s Radiance','Plate Belt',26],
      ['Strugglescream','Stellar Amulet',26], ['Snakepit','Pearl Ring',25], ['Collapsing Horizon','Aeonic Quarterstaff',24], ['Abyssus','Goliath Greathelm',23],
      ['Aegis Aurora','Deified Crest Shield',23], ['Bones of Ullr','Lattice Sandals',23], ['Cornathaum','Heavy Crown',23], ['Goldrim','Felt Cap',23],
      ['Hyrri\'s Ire','Adorned Coat',23], ['Mind of the Council','Death Mask',23], ['Nightfall','Glacial Fortress',23], ['Plaguefinger','Gauze Wraps',23],
      ['Pledge of Absolution','Burnished Gauntlets',23], ['Saffell\'s Frame','Emblem Crest Shield',23], ['Oro\'s Sacrifice','Twilight Longsword',20], ['Redemption','Trarthan Cannon',20],
      ['Season of the Hunt','Overseer Tablet',20], ['Splinter of Lorrata','Hardwood Spear',20], ['The Ordained','Grand Spear',20], ['The Raven\'s Flock','Perching Staff',20],
      ['Zerphi\'s Serape','Reckoner Jacket',20], ['Surefooted Sigil','Jade Amulet',19], ['From Nothing','Diamond',18], ['Zalatl\'s Ire','Condemned Talisman',18],
      ['Windripper','Greatbow',16], ['Duality','Warding Quarterstaff',15], ['Immaculate Adherence','Solar Amulet',15], ['Opportunity','Ultimate Life Flask',15],
      ['Atziri\'s Contempt','Pronged Spear',14], ['The Whispering Ice','Permafrost Staff',14], ['Atziri\'s Acuity','Moulded Mitts',13], ['Blood Price','Fierce Greathelm',12],
      ['Liminal Coil','Twisted Wand',12], ['Forsaken Bangle','Amethyst Charm',11], ['Adonia\'s Ego','Siphoning Wand',10], ['Ashcaller','Searing Wand',10],
      ['Asphyxia\'s Wrath','Broadhead Quiver',10], ['Crown of the Victor','Iron Crown',10], ['Decree of Acuity','Ancient Visor',10], ['Facebreaker','Stocky Mitts',10],
      ['Myris Uxor','Covert Hood',10], ['Penance','Conscripted Instrument',10], ['Perfidy','Knight Armour',10], ['Candlemaker','Sombre Gloves',9],
      ['Essentia Sanguis','Furtive Wraps',9], ['The Sands of Time','Chronal Sceptre',9], ['Ab Aeterno','Grand Cuisses',8], ['Blackbraid','Fur Plate',8],
      ['The Black Cat','Grounding Charm',7], ['Redblade Banner','Heraldric Tower Shield',6], ['The Pandemonius','Lapis Amulet',6], ['Trenchtimbre','Spiked Club',6],
      ['Elevore','Hunter Hood',5], ['Ironbound','Warden Bow',5], ['Reverie','Shaman Mantle',5], ['Sands of Silk','Shrouded Vest',5],
      ['Shattered Moon','Frigid Wand',5], ['Snakebite','Spined Bracers',5], ['The Last Lament','Desolate Crossbow',5], ['The Lethal Draw','Sacral Quiver',5],
      ['The Watcher in the Dark','Rotwood Oar',5], ['Voltaxic Rift','Fanatic Bow',5], ['Windscream','Feathered Sandals',5]
    ].map(([name,base,each])=>({name,base,each}))};
  // Cheap as they drop, but asking 35 exalted or more once upgraded at the Verisium Anvil (poe.ninja, 2026-12-29 and 30).
  uniques.keep=[['Thunderstep','Studded Boots'],['Widowhail','Crude Bow'],['Double Vision','Dyad Crossbow'],['Jarngreipr','Ringmail Gauntlets'],['Doedre\'s Tenure','Stitched Gloves'],['Enfolding Dawn','Pilgrim Vestments']];
  const list=(title,lines)=>lines.length?'<h3>'+title+'</h3><ul>'+lines.map(x=>'<li>'+safe(x)+'</li>').join('')+'</ul>':'';
  const card=i=>'<section class="card sellItem"><h2>'+safe(i.name)+'</h2><small>For '+safe(i.who)+'</small>'+(i.need?'<p class="need">'+safe(i.need)+'</p>':'')+
    list('List it with any one of these',i.alone)+list(i.alone.length?'Or with two of these':'List it with two of these',i.two)+'</section>';
  const num=v=>v>=100?Math.round(v).toLocaleString('en-US'):String(+v.toPrecision(2));
  const also=v=>v>=priced.divine?num(v/priced.divine)+' Divine':v>=priced.chaos?num(v/priced.chaos)+' Chaos':'';
  const bands=[['Worth 100 or more',100],['Worth 20 to 99',20],['Worth 5 to 19',5],['Under 5: let it pile up',0]];
  // "3x regal" finds Regal Orbs and prices three of them.
  function rows(query,kind){
    const m=/^\s*(?:(\d+)\s*x\s+)?(.*?)\s*$/i.exec(String(query||'').replaceAll('’',"'")),count=Number(m[1])||1,words=m[2].toLowerCase().split(/\s+/).filter(Boolean);
    return priced.list.filter(({kind:k,name})=>(!kind||k===kind)&&words.every(w=>name.toLowerCase().includes(w)))
      .map(({name,each,thin})=>({name:(count>1?count+'x ':'')+name,value:each*count,thin})).sort((a,b)=>b.value-a.value);
  }
  function runeList(query,kind){
    const found=rows(query,kind);
    if(!found.length)return '<p class="need">Nothing by that name. Check it on the Currency Exchange, or ask the coach.</p>';
    return (kind==='Uncut gems'?'<p class="need">Uncut gems can also raise your own skills. Check Next unlock on the Build tab before selling a support gem.</p>':'')+
      (kind==='Tablets'?'<p class="need">Sell white ones white: blue and yellow ones ask less, so run those. These go in your Merchant’s Tab. Check a few of the same tablet and list just under the cheapest.</p>':'')+
      (kind==='Waystones'?'<p class="need">Keep enough to run first. These go in your Merchant’s Tab, and the price is per map.</p>':'')+bands.map(([title,min],i)=>{
      const part=found.filter(r=>r.value>=min&&(!i||r.value<bands[i-1][1]));
      return part.length?'<section class="card runeBand"><h2>'+title+'</h2><ul>'+part.map(r=>'<li><span>'+safe(r.name)+(r.thin?' <small>hardly trades</small>':'')+'</span><b>'+num(r.value)+'</b><small>'+also(r.value)+'</small></li>').join('')+'</ul></section>':'';
    }).join('');
  }
  function uniqueList(query){
    const words=String(query||'').replaceAll('’',"'").toLowerCase().split(/\s+/).filter(Boolean);
    const found=uniques.list.filter(u=>words.every(w=>(u.name+' '+u.base).toLowerCase().includes(w)));
    if(!found.length)return '<p class="need">Not on the list, so disenchant it.</p>';
    return bands.slice(0,3).map(([title,min],i)=>{
      const part=found.filter(u=>u.each>=min&&(!i||u.each<bands[i-1][1]));
      const also=u=>u.each>=uniques.divine?num(u.each/uniques.divine)+' Divine':'';
      return part.length?'<section class="card runeBand"><h2>'+title+'</h2><ul>'+part.map(u=>'<li><span>'+safe(u.name)+' <small>'+safe(u.base)+'</small></span><b>'+num(u.each)+'</b><small>'+also(u)+'</small></li>').join('')+'</ul></section>':'';
    }).join('');
  }
  function uniquePart(now=Date.now()){
    const days=Math.floor((now-Date.parse(uniques.date))/864e5);
    return '<section class="card sellRule"><ol><li><b>'+priced.chaos+' exalted or more:</b> list it a little under the price shown.</li>'+
      '<li><b>A Divine or more:</b> ask the coach first, because the roll matters.</li>'+
      '<li><b>Less than that, or not on the list:</b> disenchant it. Listing it isn’t worth the time.</li>'+
      '<li><b>Keep for the anvil:</b> '+uniques.keep.map(k=>safe(k[0])).join(', ')+'.</li></ol>'+
      '<label for="uniqueFind">Find a unique by name or base.</label><input id="uniqueFind" type="search" autocomplete="off" placeholder="Name or base"></section>'+
      (days>7?'<p class="need">These prices are '+days+' days old. Ask the coach to refresh them.</p>':'')+
      '<div id="uniqueList">'+uniqueList('')+'</div>'+
      '<p class="limits">Exalted Orbs, from poe.ninja’s asking prices on '+uniques.date+', when 1 Divine was about '+uniques.divine+'. Only uniques asking '+uniques.least+' or more as they drop. One price covers every roll, so a poor roll sells for less and a top roll for more.</p>';
  }
  function runes(now=Date.now()){
    const days=Math.floor((now-Date.parse(priced.date))/864e5);
    return '<section class="card sellRule"><ol><li><b>Choosing a Runeshape reward?</b> Take the highest number.</li>'+
      '<li><b>Selling:</b> check the top line of Available Trades on the Currency Exchange first. Tablets and Waystones go in your Merchant’s Tab instead.</li></ol>'+
      '<h3>Chaos or Exalted?</h3><ul>'+
        '<li><b>'+priced.chaos+' exalted or more</b> (1 Chaos): ask for Chaos. It costs less gold.</li>'+
        '<li><b>A few of the same item</b> that reach '+priced.chaos+' together: sell them together for Chaos.</li>'+
        '<li><b>'+priced.small+' to '+(priced.chaos-1)+' exalted:</b> ask for Exalted.</li>'+
        '<li><b>Under '+priced.small+':</b> let it pile up until the stack is worth selling.</li>'+
        '<li><b>Once a week:</b> keep enough Exalted for your next gear upgrade and swap the rest to Chaos.</li></ul>'+
      '<label for="runeFind">Find an item. For a stack, type it as “3x regal”.</label><input id="runeFind" type="search" autocomplete="off" placeholder="Rune, essence, gem, orb or tablet"><div class="sellPick" id="runeKinds">'+
        ['All',...Object.keys(priced.groups)].map((k,i)=>'<button data-kind="'+(i?k:'')+'" aria-pressed="'+!i+'">'+k+'</button>').join('')+'</div></section>'+
      (days>7?'<p class="need">These prices are '+days+' days old. Ask the coach to refresh them.</p>':'')+
      '<div id="runeList">'+runeList('')+'</div>'+
      '<p class="limits">Exalted Orbs each: poe.ninja’s daily averages from '+priced.date+', when 1 Chaos was about '+priced.chaos+' and 1 Divine about '+priced.divine+'. “Hardly trades” means the price is a guess and it may not sell. Tablets and Waystones are asking prices, so expect a little less.</p>';
  }
  const html=()=>'<div class="labTitle"><h2>What sells</h2><div class="sellPick"><button id="sellYellows" aria-pressed="true">Yellow items</button><button id="sellRunes" aria-pressed="false">Runes, gems and more</button><button id="sellUniques" aria-pressed="false">Uniques</button></div></div>'+
    '<div id="yellowPart">'+yellows()+'</div><div id="runePart" hidden>'+runes()+'</div><div id="uniquePart" hidden>'+uniquePart()+'</div>';
  const yellows=()=>
    '<section class="card sellRule"><ol><li><b>Short on time?</b> Use the quick check on the Play tab instead. It’s enough.</li>'+
    '<li><b>This is the full version,</b> for a yellow with teal text that you want a second look at. Disenchant the rest unread.</li>'+
    '<li><b>It matches its card:</b> list it for 3 exalted. It doesn’t: disenchant it.</li></ol>'+
    '<p>Looks like a Divine or more? Ask the coach first. Rare jewels aren’t covered.</p></section>'+
    '<div class="sellGrid">'+items.map(card).join('')+'</div>'+
    '<p class="limits">The numbers are strong rolls for drops from item level 65 to 75, from Path of Building 0.26.0’s game data. Which stats buyers pay for is the coach’s judgement, not sales data. Tell the coach what sells and what sits.</p>';
  function show(){const box=document.getElementById('sells');if(!box.children.length){box.innerHTML=html();wire()}}
  function wire(){
    const $=id=>document.getElementById(id);
    const pick=chosen=>{for(const part of ['yellow','rune','unique']){
      $(part+'Part').hidden=part!==chosen;
      $('sell'+part[0].toUpperCase()+part.slice(1)+'s').setAttribute('aria-pressed',String(part===chosen));
    }};
    for(const part of ['yellow','rune','unique'])$('sell'+part[0].toUpperCase()+part.slice(1)+'s').onclick=()=>pick(part);
    $('uniqueFind').oninput=()=>{$('uniqueList').innerHTML=uniqueList($('uniqueFind').value)};
    let kind='';
    const draw=()=>{$('runeList').innerHTML=runeList($('runeFind').value,kind)};
    $('runeFind').oninput=draw;
    $('runeKinds').onclick=e=>{
      const button=e.target.closest('button');
      if(!button)return;
      kind=button.dataset.kind;
      for(const b of $('runeKinds').children)b.setAttribute('aria-pressed',String(b===button));
      draw();
    };
  }
  return {items,priced,rows,runeList,runes,uniques,uniqueList,uniquePart,html,show};
})();
if(typeof module!=='undefined')module.exports=Sells;
