"""Make RF's own Path of Building build: the live save plus planned tree sets, node notes and a Notes tab.

Usage: python plan_build.py <save.xml> <out.xml> [tree.lua]
tree.lua defaults to .advisor/pob/src/TreeData/1_0/tree.lua (PoB-PoE2 v0.26.0).
"""
import os, re, sys, copy, collections, xml.etree.ElementTree as ET
TREE=sys.argv[3] if len(sys.argv)>3 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'.advisor','pob','src','TreeData','1_0','tree.lua')
import re, xml.etree.ElementTree as ET, collections
T=open(TREE,encoding='utf-8').read().replace('\r\n','\n')
N={}
for m in re.finditer(r'\n\t\t\[(\d+)\]=\{\n(.*?)\n\t\t\},', T, re.S):
    blk=m.group(2); nid=int(m.group(1))
    name=re.search(r'\bname="([^"]*)"',blk)
    if not name: continue
    stats=re.findall(r'\[\d+\]="((?:[^"\\]|\\.)*)"',blk.split('stats=')[1].split('\n\t\t\t}')[0]) if 'stats=' in blk else []
    conns=[int(x) for x in re.findall(r'\bid=(\d+)', blk.split('connections=')[1].split('\n\t\t\t}')[0])] if 'connections=' in blk else []
    asc='ascendancyName' in blk
    kind='K' if 'isKeystone=true' in blk else 'N' if 'isNotable=true' in blk else 'J' if 'isJewelSocket=true' in blk else 's'
    N[nid]=dict(name=name.group(1),stats=[s.replace('\\n',' ; ') for s in stats],conns=conns,asc=asc,kind=kind,start='classesStart' in blk, mastery='isMastery' in blk)
G=collections.defaultdict(set)
for k,v in N.items():
    for c in v['conns']:
        if c in N and not v['asc'] and not N[c]['asc']:
            G[k].add(c);G[c].add(k)

IMG={int(m.group(1)) for m in re.finditer(r'\n\t\t\[(\d+)\]=\{\n(?:(?!\n\t\t\}).)*?isOnlyImage=true', T, re.S)}
for n in IMG:
    for v in list(G.get(n,())): G[v].discard(n)
    G.pop(n,None)
src=sys.argv[1]; out=sys.argv[2]

def use_class_names(cls):
    """Switchable nodes carry per-class names and stats; the top-level name is the Mercenary one."""
    for m in re.finditer(r'\n\t\t\[(\d+)\]=\{\n(.*?)\n\t\t\},', T, re.S):
        b=m.group(2)
        if 'isSwitchable=true' not in b: continue
        o=re.search(r'\n\t\t\t\t'+cls+r'=\{(.*?)\n\t\t\t\t\}', b, re.S)
        n=int(m.group(1))
        if o and n in N:
            nm_=re.search(r'\bname="([^"]*)"', o.group(1))
            if nm_: N[n]['name']=nm_.group(1)
            N[n]['stats']=[x.replace('\\n',' ; ') for x in re.findall(r'\[\d+\]="((?:[^"\\]|\\.)*)"', o.group(1).split('stats=')[1])] if 'stats=' in o.group(1) else N[n]['stats']
tree=ET.parse(src); root=tree.getroot()
spec=root.find('.//Spec')
def ids(s): return {int(x) for x in s.split(',') if x}
alloc=ids(spec.get('nodes'))
mode={n:0 for n in alloc}
for k in (1,2,3):
    e=spec.find(f'WeaponSet{k}')
    if e is not None:
        for n in ids(e.get('nodes')): mode[n]=k
level=int(root.find('Build').get('level'))
use_class_names(root.find('Build').get('className') or 'Duelist')

def route(mode,target,m):
    """Shortest path from the allocated tree to target, through nodes set m may use."""
    if target in mode: return []
    ok=lambda n: n in mode and (mode[n]==0 or mode[n]==m)
    start=[n for n in mode if ok(n) and n in N and not N[n]['asc']]
    par={n:None for n in start}; q=collections.deque(start)
    while q:
        u=q.popleft()
        if u==target: break
        for v in G[u]:
            if v in par or N[v]['start'] or N[v]['asc']: continue
            if v in mode and not ok(v): continue
            par[v]=u; q.append(v)
    if target not in par: return None
    p=[]; n=target
    while n not in mode: p.append(n); n=par[n]
    return p[::-1]

def apply(mode,steps,notes):
    mode=dict(mode); added=[]
    for m,target,note in steps:
        if target<0:                      # refund
            t=-target; mode.pop(t,None); notes[t]=None; added.append(('refund',m,t)); continue
        r=route(mode,target,m)
        if r is None:
            print(f'skipped: no route to {N[target]["name"]} ({target}) for {S[m]}', file=sys.stderr); continue
        for n in r:
            mode[n]=m; added.append(('take',m,n))
        if note: notes[target]=note
    return mode,added

S={0:'global',1:'set I',2:'set II',3:'set III'}
NEXT=[  # (set, node, note)
 (1,-20827,None),(1,-29558,None),
 (1,19796,'Set I. +12% attack damage vs Bleeding. Finishes the bleeding-enemy line: about +3% boss damage (sim, boss bleeding).'),
 (1,42354,'Set I. Quick Sand: +20% physical. With 23702, 57196 and 3660 the line is about +9.6% boss damage (sim). Ignore the Sand Disk line.'),
 (2,29402,'Set II. Three "Electrocute Buildup"/Lightning nodes that all give +12% lightning damage. Scales both the Charged Slash spin (75% lightning) and its projectiles (100%).'),
 (3,29514,'Set III TEST. Cluster Bombs: +1 grenade per volley. Place Mortar Cannon from set III, count grenades, swap to set I, count again. Same count = set III passives stick to the totem.'),
 (3,20827,'Set III (defence trial). Parry and Intimidate bound to set III. Parried is consumed by the first Bloodied Blade hit, so these were worth 0% in set I (sim).'),
 (3,11037,'Set III (defence trial). Combatant: +15% Parried magnitude and duration (its 20% damage needs a shield). With Block and Parry Debuff Magnitude (57039), live while you parry from set III.'),
 (3,14865,'Set III (defence trial). Grandstanding: Intimidate 12% instead of 10% (about +1.8% while up), bigger warcry area.'),
 (3,44836,'Set III (defence trial). Effortless Grace: 20% stun threshold while you wait to parry.'),
]
TARGET=[
 (1,25619,'Set I. Sand in the Eyes: +9% attack speed. Its drawback only matters if you Blind (never use Flash Grenade with it).'),
 (2,55060,'Set II. Projectile line to Shrapnel: pierce and extra chains for Charged Slash projectiles.'),
 (0,31189,'Global. Unexpected Finesse: +20% attack damage (sim about +11% for 5 points).'),
 (0,23227,'Global. Initiative: Ready Stance skills gain 5% as extra physical, +10% area (sim about +11% for 6 points).'),
 (0,19442,'Global. Prolonged Assault: +16% attack damage, +16% skill duration, buffs expire slower.'),
 (3,934,'Set III (defence trial). Natural Immunity: stun threshold from Strength.'),
 (3,58714,'Set III, only if the Cluster Bombs test passed. Grenadier: +1 grenade cooldown use. Repeating Explosives is out of reach: its path runs through 55802, a set I node.'),
]
notes={}
nxt,addN=apply(mode,NEXT,notes)
tgt,addT=apply(nxt,TARGET,notes)

def mkspec(title,m,nts):
    s=copy.deepcopy(spec)
    s.set('title',title)
    for c in list(s):
        if c.tag.startswith('WeaponSet') or c.tag=='Notes': s.remove(c)
    s.set('nodes',','.join(str(n) for n in sorted(m)))
    for k in (1,2,3):
        e=ET.SubElement(s,f'WeaponSet{k}'); e.set('nodes',','.join(str(n) for n,v in sorted(m.items()) if v==k))
    if nts:
        ne=ET.SubElement(s,'Notes')
        for n,t in sorted(nts.items()):
            if t and n in m:
                x=ET.SubElement(ne,'Note'); x.set('nodeId',str(n)); x.text=t
    return s

def pts(m):
    c=counts(m); return c['global']+max(c['set I'],c['set II'],c['set III'])
def counts(m):
    c=collections.Counter(v for n,v in m.items() if n in N and not N[n]['asc'])
    return {S[k]:c.get(k,0) for k in (0,1,2,3)}

tr=root.find('Tree')
for s in list(tr.findall('Spec')): tr.remove(s)
tr.append(mkspec(f'Now (level {level})',mode,{}))
tr.append(mkspec(f'Next (+{pts(nxt)-pts(mode)} points)',nxt,notes))
tr.append(mkspec(f'Target (+{pts(tgt)-pts(mode)} points)',tgt,notes))
tr.set('activeSpec','2')

# Boss config the coach sims with
cs=root.find('.//ConfigSet')
def setin(name,**kv):
    for i in cs.findall('Input'):
        if i.get('name')==name: cs.remove(i)
    e=ET.SubElement(cs,'Input'); e.set('name',name)
    for k,v in kv.items(): e.set(k,v)
setin('enemyIsBoss',string='Boss'); setin('conditionEnemyBleeding',boolean='true')

def nm(n): return f"{N[n]['name']} ({n})"
def listing(added):
    by=collections.defaultdict(list)
    for kind,m,n in added: by[S[m]].append(('refund ' if kind=='refund' else '')+nm(n))
    return '\n'.join(f'  {k}: '+', '.join(v) for k,v in by.items())
NOTES=f"""Mithrilborne, Master at Arms. Exile's Advisor plan, built from the level {level} save.

IDENTITY: dual-wield lightning swordsman. Bosses: set I. Packs: set II. Set III: support, never damage.

TREE SETS (top of the Tree tab):
 1. Now (level {level}): what the game has.
 2. Next (+{pts(nxt)-pts(mode)} passive points): hover a planned notable to read its note.
{listing(addN)}
 3. Target (+{pts(tgt)-pts(mode)} points, about level {level+pts(tgt)-pts(mode)} before quest points): adds
{listing(addT)}
Points per set: now {counts(mode)}; next {counts(nxt)}; target {counts(tgt)}.
Set points buy one node in every set, so you pay for the biggest set only. The target needs about {max(counts(tgt)['set I'],counts(tgt)['set II'],counts(tgt)['set III'])} weapon set points; check the in-game cap (quest books + Manifold Master's 6).

BOSS ROTATION (set I): Charged Slash until Shocked -> Intimidate -> Parry the swing -> Bloodied Blade (consumes Parried, Blood Stance) -> Sword Slash. Loop: Bloodied Blade into Ready Stance -> Sword Slash; Intimidate on cooldown.
Pre-fight (set III): place Mortar Cannon + Explosive Grenade while walking in. Don't recast it mid-fight (break-even).

BINDINGS: War Banner in all sets (bound to set III it builds no Glory). Rending Dash unbound (Cull the Hordes is set I). Parry and Intimidate: set III if running the defence trial, otherwise set I.

OPEN TESTS:
 - Cluster Bombs: does the totem keep set III passives after a swap? (count grenades)
 - Does the totem keep firing after a swap to set I?
 - Defence trial: does parry timing feel the same with a pre-swap to set III?

LONG TERM: Mortar Cannon + Sulphite Grenade (30% of damage gained as extra lightning while in its blast). Sulphite can't be cut from uncut gems; watch for one.

Config: boss, enemy Bleeding on (Bloodied Blade keeps bosses bleeding).
"""
ne=root.find('Notes')
if ne is None: ne=ET.SubElement(root,'Notes')
ne.text=NOTES
tree.write(out,encoding='utf-8',xml_declaration=True)
print(NOTES.encode('ascii','replace').decode())
