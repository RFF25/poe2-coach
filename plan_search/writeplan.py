import json
exec(open('/home/user/full/graph.py').read())
G=json.load(open('/home/user/full/gems.json'))
A=json.load(open('/home/user/full/assembled.json'))
gid=lambda n:G[n]['gemId']
passives=[]
for p in A['passives']:
    passives.append(dict(node=p['node'],set=p['set'],milestone=p['milestone'],note=p['note']))
# taken already (now): include them so the file shows the whole tree
now={int(k):v for k,v in A['now'].items()}
taken=[dict(node=n,set=v,milestone=None,note='Taken.') for n,v in sorted(now.items()) if n in N and not N[n]['asc']]
asc=[
 dict(node=62386,note='Start.'),
 dict(node=30726,note='Taken. Formative Years: Pit Fighter (Blood of the Arena).'),
 dict(node=45394,note='Taken.'),
 dict(node=34463,note='Taken. +1 passive point.'),
 dict(node=50042,note='Taken. Manifold Master: third weapon set, a free mastery per set, 6 passive points become weapon set points.'),
 dict(node=13437,set=1,note='Taken. Set I mastery: Conviction (lucky physical hits, Final Strikes twice).'),
 dict(node=32805,set=2,note='Taken. Set II mastery: Ruin (Strikes splash, Glory on kill, warcries empower one more attack).'),
 dict(node=49122,set=3,milestone='M1',note='Set III mastery, free: Pinpoint (20% cooldown recovery). Pick it now if set III has no mastery yet. Unverified: whether the totem keeps it after you swap back.'),
 dict(node=27144,milestone='M1',note='3rd trial, point 1. +15% attack damage.'),
 dict(node=34566,milestone='M1',note='3rd trial, point 2. Traditions of Combat: choose Karui.'),
 dict(node=49874,milestone='M2',note='4th trial, point 1. Karui Artefacts: +200 life, attacks gain physical damage from their life cost, mana flasks grant Guard.'),
 dict(node=42459,milestone='M2',note='4th trial, point 2. +4% attack speed.'),
]
SS='Sword Slash (a weapon skill, so the format cannot list it): Brutality II, Heft, Close Combat II, Chaos Attunement, Culling Strike II, added in that order as sockets open.'
skills=[
 dict(id='Metadata/Items/Gems/SkillGemBloodiedBlade',supports=[gid(x) for x in ['Brutality II','Heft','Close Combat II','Chaos Attunement','Open Wound']],
      note='Unbound. Boss: Charged Slash until Shocked, Intimidate, Parry, Bloodied Blade, Sword Slash; then loop Bloodied Blade into Sword Slash. Supports in socket order: Brutality II, Heft, Close Combat II, Chaos Attunement, Open Wound.\n'+SS),
 dict(id='Metadata/Items/Gem/SkillGemParrySword',supports=[gid('Steadfast I'),gid('Brutality I')],note='Set I. Never set III: Parry needs a sword, and set III holds the crossbow. Supports unchanged (not simmed).'),
 dict(id='Metadata/Items/Gems/SkillGemIntimidate',supports=[gid('Raging Cry'),gid('Tireless')],note='Set I. Before the parry, then on cooldown.'),
 dict(id='Metadata/Items/Gems/SkillGemChargedSlash',supports=[gid(x) for x in ['Elemental Penetration','Lightning Attunement','Elemental Armament II','Elemental Focus','Volt']],
      note='Unbound, clear from set II. Supports in order: Elemental Penetration, Lightning Attunement, Elemental Armament II, Elemental Focus, Volt. Swap Elemental Focus for Chain I if you want reach over damage (hit -34%). Focus stops this skill shocking, which the readied version never does anyway.'),
 dict(id='Metadata/Items/Gems/SkillGemBladeConduit',supports=[gid(x) for x in ['Elemental Penetration','Cooldown Recovery II','Elemental Armament II','Lightning Attunement','Close Combat II']],
      note='Unbound. Pack Shock (Shocked Ground) and boss weave, never between Bloodied Blade and Sword Slash. No Elemental Focus here: this is the Shock source.'),
 dict(id='Metadata/Items/Gems/SkillGemRendingDash',supports=[gid('Brutality II'),gid('Cooldown Recovery I')],note='Unbound. Cull the Hordes is a set I passive, so cull from set I.'),
 dict(id='Metadata/Items/Gem/SkillGemWarBanner',supports=[gid('Magnified Area I') if 'Magnified Area I' in G else gid('Magnified Area II'),gid('Prolonged Duration I')],note='All three sets. Bound to set III alone it builds no Glory.'),
 dict(id='Metadata/Items/Gems/SkillGemHeraldOfThunder',supports=[gid('Elemental Armament I'),gid('Lightning Attunement')],note='Set II.'),
 dict(id='Metadata/Items/Gem/SkillGemHeraldOfBlood',supports=[gid('Magnified Area II'),gid('Lightning Attunement')],note='Sets I and III.'),
 dict(id='Metadata/Items/Gems/SkillGemAscendancyBloodOfTheArena',supports=[gid('Clarity I')],note='All sets. Granted by Pit Fighter.'),
 dict(id='Metadata/Items/Gem/SkillGemExplosiveGrenade',supports=[],note='NOT A SKILL YOU CAST. It goes inside Mortar Cannon (one skill slot, bound to set III, needs the crossbow). Place the totem as you walk into a boss, swap back to swords. Swap in Sulphite Grenade if you find one.'),
]
plan=dict(name='Mithrilborne - Exiles Advisor',author='Exiles Advisor',ascendancy='Duelist1',
  milestones=A['milestones'],passives=taken+passives,ascendancy_nodes=asc,skills=skills,
  pob_notes=open('/home/user/full/pobnotes.txt').read() if __import__('os').path.exists('/home/user/full/pobnotes.txt') else '')
json.dump(plan,open('/home/user/poe2-coach/coach/endgame-plan.json','w'),indent=1,ensure_ascii=False)
print(len(plan['passives']))
