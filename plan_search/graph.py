import re,collections
T=open('/home/user/pob/src/TreeData/1_0/tree.lua').read()
blocks=re.findall(r'\n\t\t\[\d+\]=\{\n((?:(?!\n\t\t\},).)*?\n\t\t\tskill=(\d+),(?:(?!\n\t\t\},).)*)',T,re.S)
N={}
for b,s in blocks:
    nid=int(s)
    name=re.search(r'\bname="([^"]*)"',b)
    head=b.split('options=')[0] if 'options=' in b else b
    stats=re.findall(r'\[\d+\]="((?:[^"\\]|\\.)*)"',head.split('stats=')[1].split('\n\t\t\t}')[0]) if 'stats=' in head else []
    duel=None
    if 'options=' in b and 'Duelist=' in b:
        db=b.split('Duelist=')[1]
        dn=re.search(r'\bname="([^"]*)"',db); ds=re.findall(r'\[\d+\]="((?:[^"\\]|\\.)*)"',db.split('stats=')[1].split('\n\t\t\t\t}')[0]) if 'stats=' in db else []
        duel=(dn.group(1) if dn else None, ds)
    conns=[int(x) for x in re.findall(r'\bid=(\d+)', b.split('connections=')[1].split('\n\t\t\t}')[0])] if 'connections=' in b else []
    sid=re.search(r'\bstringId="([^"]*)"',b)
    N[nid]=dict(name=(duel[0] if duel and duel[0] else name.group(1) if name else '?'),stats=[x.replace('\\n',' ; ') for x in (duel[1] if duel and duel[1] else stats)],
        conns=conns, asc='ascendancyName' in b, start='classesStart' in b, img='isOnlyImage=true' in b,
        kind='K' if 'isKeystone=true' in b else 'N' if 'isNotable=true' in b else 'J' if 'isJewelSocket=true' in b else 's',
        sid=sid.group(1) if sid else None, attr='isAttribute=true' in b)
G=collections.defaultdict(set)
for k,v in N.items():
    if v['asc'] or v['img']: continue
    for c in v['conns']:
        if c in N and not N[c]['asc'] and not N[c]['img']:
            G[k].add(c); G[c].add(k)
def nm(n): return f"{n} {N[n]['name']}"
