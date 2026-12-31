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
  const priced={date:'2026-12-30',chaos:24,divine:350,groups:{
    'Runes':[
      ['Aldur\'s Legacy',89000], ['Emergent Protection',6000], ['Emergent Vigour',5300], ['Emergent Possibility',2700],
      ['Greater Rune of Alacrity',1600], ['Perfect Stone Rune',990], ['Perfect Charging Rune',940], ['Perfect Inspiration Rune',820],
      ['Perfect Iron Rune',720], ['Perfect Ward Rune',700], ['Perfect Body Rune',640], ['Perfect Mind Rune',640], ['Perfect Storm Rune',630],
      ['Perfect Robust Rune',630], ['Perfect Adept Rune',620], ['Perfect Rebirth Rune',620], ['Perfect Resolve Rune',620],
      ['Perfect Desert Rune',610], ['Perfect Glacial Rune',610], ['Astrid\'s Creativity',540], ['Greater Rune of Leadership',430],
      ['Lesser Charging Rune',350,1], ['Cadigan\'s Epiphany',240], ['Serle\'s Triumph',230], ['Masterwork Rune',200], ['Kolr\'s Hunt',170],
      ['Uhtred\'s Sidereus',170], ['Katla\'s Gloom',150], ['Charging Rune',120,1], ['Warding Rune of Desperation',88,1], ['Rune of Renown',79],
      ['Greater Rune of Nobility',75], ['Rune of Foundations',74], ['Vorana\'s Carnage',69], ['Greater Rune of Tithing',68],
      ['Hedgewitch Assandra\'s Rune of Wisdom',53], ['Farrul\'s Rune of the Chase',51], ['Medved\'s Tending',41], ['Ancient Rune of Detonation',28,1],
      ['Iron Rune',27], ['Ancient Rune of the Titan',24,1], ['Warding Rune of Salvaging',24,1], ['Countess Seske\'s Rune of Archery',23],
      ['Rune of Liberation',21], ['Rune of Reach',19], ['Rune of the Hunt',19], ['Saqawal\'s Rune of the Sky',16],
      ['Craiceann\'s Rune of Warding',15], ['Lesser Body Rune',15], ['Betrayal of Aldur',12], ['Fenumus\' Rune of Agony',12],
      ['Warding Rune of Obsession',12,1], ['Lesser Robust Rune',12], ['Body Rune',11], ['Courtesan Mannan\'s Rune of Cruelty',11],
      ['Rune of Vital Flame',11,1], ['Warding Rune of Nourishment',11,1], ['Warding Rune of Heart',9.7], ['Thrud\'s Might',9.4,1],
      ['Rune of the Blossom',9], ['Lesser Iron Rune',9], ['Farrul\'s Rune of the Hunt',8.9], ['Ancient Rune of Witchcraft',8.8],
      ['Saqawal\'s Rune of Erosion',8.8], ['The Greatwolf\'s Rune of Willpower',8.8], ['Rune of Accumulation',8.8],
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
      ['Lesser Mind Rune',0.25,1], ['Greater Inspiration Rune',0.23,1], ['Greater Stone Rune',0.18,1]
    ],
    'Alloys':[
      ['Celestial Alloy',290], ['Transcendent Alloy',91], ['Warding Starlit Ore',72], ['Sovereign Alloy',63], ['The Runebinder\'s Alloy',62],
      ['The Runefather\'s Alloy',47], ['Olroth\'s Crest of the Sun',34], ['Prismatic Alloy',22], ['Liquid Verisium',21], ['Runic Alloy',20],
      ['Protective Alloy',17], ['Mystic Alloy',17], ['Adaptive Alloy',11], ['Expansive Alloy',7.6], ['Cyclonic Alloy',7.6], ['Swift Alloy',5.5],
      ['Revered Starlit Ore',4.2,1], ['Veridical Starlit Ore',4.2,1], ['Venerable Starlit Ore',2.4,1], ['Uhtred\'s Crest of the Chalice',2.2],
      ['Exceptional Verisium',1.8], ['Vorana\'s Crest of the Scythe',0.38,1], ['Medved\'s Crest of the Circle',0.26,1], ['Verisium',0.023]
    ],
    'Flux':[
      ['Perfect Flux',12000], ['Void Flux',48], ['Blazing Flux',31], ['Chilling Flux',31], ['Crackling Flux',25], ['Thaumaturgic Flux (Level 20)',16],
      ['Expedition Logbook',16], ['Thaumaturgic Flux (Level 13)',3.6,1], ['Thaumaturgic Flux (Level 15)',3.2,1], ['Thaumaturgic Flux (Level 19)',2,1],
      ['Thaumaturgic Flux (Level 17)',1.8,1], ['Thaumaturgic Flux (Level 18)',0.93,1], ['Thaumaturgic Flux (Level 16)',0.83,1]
    ],
    'Essences':[
      ['Essence of Horror',430], ['Bloodbound Essence',320], ['Essence of Hysteria',220], ['Essence of the Sanguar',75,1], ['Essence of Opulence',68],
      ['Essence of the Breach',51], ['Perfect Essence of Battle',38], ['Perfect Essence of Haste',35], ['Essence of Insanity',33],
      ['Perfect Essence of Opulence',31], ['Essence of Abrasion',29], ['Perfect Essence of Command',24], ['Greater Essence of Opulence',22],
      ['Lesser Essence of Ruin',22,1], ['Lesser Essence of Opulence',16,1], ['Essence of Haste',16,1], ['Lesser Essence of Abrasion',15],
      ['Essence of the Abyss',14], ['Essence of Delirium',10], ['Greater Essence of Haste',10], ['Essence of Seeking',9.9,1],
      ['Perfect Essence of Enhancement',9.6], ['Essence of the Body',8.9], ['Essence of Command',8.4,1], ['Lesser Essence of Alacrity',8.3,1],
      ['Lesser Essence of Haste',8.3,1], ['Lesser Essence of Grounding',7.2,1], ['Perfect Essence of Grounding',5.4],
      ['Perfect Essence of Electricity',5.2], ['Lesser Essence of Electricity',5.1,1], ['Perfect Essence of Abrasion',4.8],
      ['Perfect Essence of Ice',4.8], ['Essence of Ruin',4.5,1], ['Perfect Essence of Flames',4.5], ['Perfect Essence of the Mind',4.5],
      ['Greater Essence of Ruin',4.3], ['Lesser Essence of Command',4.1,1], ['Perfect Essence of the Infinite',3.9],
      ['Essence of the Infinite',3.6,1], ['Essence of Insulation',3.5,1], ['Lesser Essence of Seeking',3.5,1], ['Essence of Enhancement',3.2,1],
      ['Essence of Thawing',2.7,1], ['Lesser Essence of Ice',2.1,1], ['Lesser Essence of the Body',1.9,1], ['Lesser Essence of Thawing',1.8,1],
      ['Essence of Electricity',1.7,1], ['Lesser Essence of Sorcery',1.7,1], ['Perfect Essence of Seeking',1.7,1], ['Essence of Flames',1.6,1],
      ['Greater Essence of Command',1.6], ['Essence of Ice',1.6,1], ['Greater Essence of Abrasion',1.5], ['Perfect Essence of Sorcery',1.4,1],
      ['Essence of Sorcery',1.3,1], ['Essence of Grounding',1.3,1], ['Greater Essence of Seeking',1.3], ['Perfect Essence of Alacrity',1.2,1],
      ['Perfect Essence of Ruin',1.2,1], ['Essence of Alacrity',1.1,1], ['Essence of Battle',1,1], ['Lesser Essence of Battle',1,1],
      ['Perfect Essence of Thawing',0.99,1], ['Greater Essence of Grounding',0.97], ['Essence of the Mind',0.97,1],
      ['Greater Essence of Insulation',0.96], ['Lesser Essence of Flames',0.92,1], ['Lesser Essence of Insulation',0.89,1],
      ['Greater Essence of Thawing',0.88], ['Perfect Essence of the Body',0.8,1], ['Lesser Essence of the Infinite',0.8,1],
      ['Lesser Essence of Enhancement',0.74,1], ['Greater Essence of Enhancement',0.58,1], ['Greater Essence of Electricity',0.41,1],
      ['Perfect Essence of Insulation',0.4,1], ['Greater Essence of Sorcery',0.38,1], ['Lesser Essence of the Mind',0.37,1],
      ['Greater Essence of the Infinite',0.37,1], ['Greater Essence of the Body',0.35,1], ['Greater Essence of Alacrity',0.22,1],
      ['Greater Essence of Flames',0.18,1], ['Greater Essence of Ice',0.17,1], ['Greater Essence of the Mind',0.082,1],
      ['Greater Essence of Battle',0.063,1]
    ],
    'Uncut gems':[
      ['Uncut Skill Gem (Level 20)',1200], ['Uncut Spirit Gem (Level 20)',1200], ['Uncut Spirit Gem (Level 8)',420],
      ['Uncut Spirit Gem (Level 9)',140], ['Uncut Spirit Gem (Level 16)',120], ['Uncut Spirit Gem (Level 15)',94], ['Uncut Spirit Gem (Level 14)',73],
      ['Uncut Spirit Gem (Level 4)',63], ['Uncut Spirit Gem (Level 19)',57], ['Uncut Spirit Gem (Level 18)',13], ['Uncut Spirit Gem (Level 11)',13],
      ['Uncut Spirit Gem (Level 7)',12], ['Uncut Skill Gem (Level 7)',11], ['Uncut Skill Gem (Level 1)',11], ['Uncut Spirit Gem (Level 17)',11],
      ['Uncut Skill Gem (Level 19)',10], ['Uncut Spirit Gem (Level 5)',8.4], ['Uncut Spirit Gem (Level 13)',6.6], ['Uncut Spirit Gem (Level 10)',6.2],
      ['Uncut Support Gem (Level 5)',5.8], ['Uncut Skill Gem (Level 8)',5.1], ['Uncut Spirit Gem (Level 12)',4.6], ['Uncut Skill Gem (Level 5)',4.3],
      ['Uncut Support Gem (Level 4)',4], ['Uncut Support Gem (Level 3)',3.8], ['Uncut Spirit Gem (Level 6)',3.7], ['Uncut Skill Gem (Level 11)',2.6],
      ['Uncut Skill Gem (Level 2)',1.8,1], ['Uncut Skill Gem (Level 3)',1.4,1], ['Uncut Skill Gem (Level 16)',1.2],
      ['Uncut Skill Gem (Level 4)',1.1,1], ['Uncut Skill Gem (Level 9)',0.88,1], ['Uncut Skill Gem (Level 10)',0.78,1],
      ['Uncut Skill Gem (Level 6)',0.74,1], ['Uncut Support Gem (Level 2)',0.74,1], ['Uncut Skill Gem (Level 15)',0.55,1],
      ['Uncut Skill Gem (Level 14)',0.41,1], ['Uncut Skill Gem (Level 13)',0.4,1], ['Uncut Skill Gem (Level 12)',0.36,1],
      ['Uncut Support Gem (Level 1)',0.21,1], ['Uncut Skill Gem (Level 17)',0.18,1], ['Uncut Skill Gem (Level 18)',0.11]
    ],
    'Orbs':[
      ['Mirror of Kalandra',1300000], ['Hinekora\'s Lock',270000], ['Fracturing Orb',1300], ['Perfect Chaos Orb',1300], ['Orb of Extraction',950],
      ['Perfect Exalted Orb',920], ['Vaal Catalysing Infuser',800], ['Architect\'s Orb',740], ['Vaal Cultivation Orb',490],
      ['Vaal Blacksmith\'s Infuser',370], ['Divine Orb',350], ['Core Destabiliser',340], ['Orb of Annulment',160], ['Crystallised Corruption',160],
      ['Kamasa\'s Orb of Sacrifice',120], ['Perfect Jeweller\'s Orb',100], ['Cryptic Key',73], ['Greater Chaos Orb',73],
      ['Perfect Orb of Augmentation',59], ['Ancient Infuser',57], ['Vaal Armourer\'s Infuser',52], ['Kopec\'s Orb of Sacrifice',35], ['Chaos Orb',24],
      ['Perfect Regal Orb',19], ['Perfect Orb of Transmutation',14], ['Yaomac\'s Orb of Sacrifice',11], ['Orb of Chance',7.9],
      ['Yugul\'s Orb of Sacrifice',4.6,1], ['Gemcutter\'s Prism',4], ['Vaal Orb',4], ['Greater Exalted Orb',3.7], ['Glassblower\'s Bauble',2.6],
      ['Greater Regal Orb',2.1], ['Vaal Arcanist\'s Infuser',2], ['Arcanist\'s Etcher',1.9], ['Armourer\'s Scrap',1.9],
      ['Greater Jeweller\'s Orb',1.7], ['Blacksmith\'s Whetstone',1.6], ['Artificer\'s Orb',1.1], ['Orb of Alchemy',1], ['Regal Orb',0.74],
      ['Greater Orb of Augmentation',0.36], ['Orb of Augmentation',0.28], ['Orb of Transmutation',0.26], ['Vaal Siphoner',0.21,1],
      ['Greater Orb of Transmutation',0.19], ['Lesser Jeweller\'s Orb',0.035,1], ['Scroll of Wisdom',0.017]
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
  const list=(title,lines)=>lines.length?'<h3>'+title+'</h3><ul>'+lines.map(x=>'<li>'+safe(x)+'</li>').join('')+'</ul>':'';
  const card=i=>'<section class="card sellItem"><h2>'+safe(i.name)+'</h2><small>For '+safe(i.who)+'</small>'+(i.need?'<p class="need">'+safe(i.need)+'</p>':'')+
    list('List it with any one of these',i.alone)+list(i.alone.length?'Or with two of these':'List it with two of these',i.two)+'</section>';
  const num=v=>v>=100?Math.round(v).toLocaleString('en-US'):String(+v.toPrecision(2));
  const also=v=>v>=priced.divine?num(v/priced.divine)+' Divine':v>=priced.chaos?num(v/priced.chaos)+' Chaos':'';
  const bands=[['Worth 100 or more',100],['Worth 20 to 99',20],['Worth 5 to 19',5],['Under 5: only if nothing better is offered',0]];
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
    if(!found.length)return '<p class="need">Not on the list, so don’t sell it as it is: disenchant it, or keep it for the anvil.</p>';
    return bands.slice(0,3).map(([title,min],i)=>{
      const part=found.filter(u=>u.each>=min&&(!i||u.each<bands[i-1][1]));
      const also=u=>u.each>=uniques.divine?num(u.each/uniques.divine)+' Divine':'';
      return part.length?'<section class="card runeBand"><h2>'+title+'</h2><ul>'+part.map(u=>'<li><span>'+safe(u.name)+' <small>'+safe(u.base)+'</small></span><b>'+num(u.each)+'</b><small>'+also(u)+'</small></li>').join('')+'</ul></section>':'';
    }).join('');
  }
  function uniquePart(now=Date.now()){
    const days=Math.floor((now-Date.parse(uniques.date))/864e5);
    return '<section class="card sellRule"><ol><li><b>On the list:</b> Shift+Alt+click it in town and price it against what similar rolls ask.</li>'+
      '<li><b>Not on the list:</b> disenchant it, or keep it for the anvil.</li></ol>'+
      '<label for="uniqueFind">Find a unique by name or base.</label><input id="uniqueFind" type="search" autocomplete="off" placeholder="Name or base"></section>'+
      (days>7?'<p class="need">These prices are '+days+' days old. Ask the coach to refresh them.</p>':'')+
      '<div id="uniqueList">'+uniqueList('')+'</div>'+
      '<p class="limits">Exalted Orbs, from poe.ninja’s asking prices on '+uniques.date+', when 1 Divine was about '+uniques.divine+'. Only uniques asking '+uniques.least+' or more as they drop. One price covers every roll, so a poor roll sells for less and a top roll for more. Anything worth a Divine or more: ask the coach before listing.</p>';
  }
  function runes(now=Date.now()){
    const days=Math.floor((now-Date.parse(priced.date))/864e5);
    return '<section class="card sellRule"><ol><li><b>Choosing a Runeshape reward?</b> Take the highest number.</li>'+
      '<li><b>Selling:</b> check the top line of Available Trades on the Currency Exchange first. Ask for Chaos when it’s worth 1 Chaos or more; it costs less gold. Tablets and Waystones go in your Merchant’s Tab instead.</li></ol>'+
      '<label for="runeFind">Find an item. For a stack, type it as “3x regal”.</label><input id="runeFind" type="search" autocomplete="off" placeholder="Rune, essence, gem, orb or tablet"><div class="sellPick" id="runeKinds">'+
        ['All',...Object.keys(priced.groups)].map((k,i)=>'<button data-kind="'+(i?k:'')+'" aria-pressed="'+!i+'">'+k+'</button>').join('')+'</div></section>'+
      (days>7?'<p class="need">These prices are '+days+' days old. Ask the coach to refresh them.</p>':'')+
      '<div id="runeList">'+runeList('')+'</div>'+
      '<p class="limits">Exalted Orbs each: poe.ninja’s daily averages from '+priced.date+', when 1 Chaos was about '+priced.chaos+' and 1 Divine about '+priced.divine+'. “Hardly trades” means the price is a guess and it may not sell. Tablets and Waystones are asking prices, so expect a little less.</p>';
  }
  const html=()=>'<div class="labTitle"><h2>What sells</h2><div class="sellPick"><button id="sellYellows" aria-pressed="true">Yellow items</button><button id="sellRunes" aria-pressed="false">Runes, gems and more</button><button id="sellUniques" aria-pressed="false">Uniques</button></div></div>'+
    '<div id="yellowPart">'+yellows()+'</div><div id="runePart" hidden>'+runes()+'</div><div id="uniquePart" hidden>'+uniquePart()+'</div>';
  const yellows=()=>
    '<section class="card sellRule"><ol><li><b>Find the item type below.</b> Ignore every stat that isn’t on its card.</li>'+
    '<li><b>It matches:</b> list it at Ange for 1 exalted. If it beats the card easily, ask 3, then 1 next session.</li>'+
    '<li><b>It doesn’t match:</b> sell it to a vendor if you need gold. Otherwise disenchant it.</li></ol>'+
    '<p>Looks like a Divine or more? Ask the coach first. Uniques have their own list; rare jewels aren’t covered.</p></section>'+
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
