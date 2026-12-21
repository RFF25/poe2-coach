import json,collections
exec(open('/home/user/full/graph.py').read())
d=json.load(open('/home/user/full/target.json')); T={int(k):v for k,v in d['tree'].items()}; order=d['order']
s0={int(k):v for k,v in json.load(open('/home/user/full/s0.json')).items()}
DEFW=1.0
glob=[];q1=[];q2=[];q3=[]
for tag,m,r in order:
    cost=len(r['path']) or 1
    g=r.get('gain')
    if tag=='dmg': ratio=g/cost
    elif tag=='def': ratio=g*DEFW/cost
    elif tag=='jewel': ratio=1.3
    if m==0: glob.append(dict(tag=tag,rec=r,ratio=ratio,cost=cost))
    else:
        for p in r['path']:
            item=dict(node=p,pick=r['pick'],ratio=(g or 0)/cost)
            {1:q1,2:q2,3:q3}[m].append(item)
# reorder global picks: best ratio among those connected to the tree so far
cur={n for n,v in s0.items() if v==0}|{50986}
pending=glob[:]; glob=[]
while pending:
    ok=[g for g in pending if any(nb in cur for nb in G[g['rec']['path'][0]])]
    best=max(ok,key=lambda g:g['ratio'])
    glob.append(best); pending.remove(best); cur|=set(best['rec']['path'])
# merge, connectivity-aware for both global picks and set queues
seq=[]; pts=0
curG={n for n,v in s0.items() if v==0}|{50986}
curS={1:{n for n,v in s0.items() if v==1},2:{n for n,v in s0.items() if v==2}}
Q={1:q1[:],2:q2[:]}
def conn(n,extra): return any(nb in curG or nb in extra for nb in G[n])
def head(s):
    for it in Q[s]:
        if conn(it['node'],curS[s]): return it
    return None
while glob or Q[1] or Q[2]:
    gok=[g for g in glob if any(nb in curG for nb in G[g['rec']['path'][0]])]
    gbest=max(gok,key=lambda g:g['ratio']) if gok else None
    h1,h2=head(1),head(2)
    sr=(0.45*(h1['ratio'] if h1 else 0)+0.30*(h2['ratio'] if h2 else 0)) if (h1 or h2) else -1
    gr=gbest['ratio'] if gbest else -1
    if gbest and gr>=sr:
        pts+=gbest['cost']; seq.append(('g',gbest,pts)); glob.remove(gbest); curG|=set(gbest['rec']['path'])
    elif h1 or h2:
        pts+=1; seq.append(('s',(h1,h2),pts))
        for s_,h in ((1,h1),(2,h2)):
            if h: Q[s_].remove(h); curS[s_].add(h['node'])
    else:
        raise SystemExit('stuck: '+str([g['rec']['name'] for g in glob])+str([i['node'] for i in Q[1]+Q[2]]))
MS=[(13,'M1','next 13 points, about level 55'),(29,'M2','about level 65'),(39,'M3','about level 75'),(54,'M4','about level 90')]
def ms(p):
    for lim,i_,lab in MS:
        if p<=lim: return i_
    return 'M4'
passives=[]
def note_for(n,extra=''):
    v=N[n]
    if v['kind'] in 'NKJ': return (v['name']+': '+' ; '.join(v['stats'])).strip()[:300]+extra
    return ''
for kind,x,p in seq:
    if kind=='g':
        r=x['rec']
        for n in r['path']:
            passives.append(dict(node=n,set=0,milestone=ms(p),note=note_for(n) if n==r['pick'] else '',pick=r['pick']))
    else:
        for it,s in ((x[0],1),(x[1],2)):
            if it:
                n=it['node']; passives.append(dict(node=n,set=s,milestone=ms(p),note=note_for(n) if n==it['pick'] else '',pick=it['pick']))
# set III: free; first 3 picks M1, rest M2
for j,it in enumerate(q3):
    passives.append(dict(node=it['node'],set=3,milestone='M1' if j<6 else 'M2',note=note_for(it['node']) if it['node']==it['pick'] else '',pick=it['pick']))
# sanity
assert len({p['node'] for p in passives})==len(passives)
print(pts, collections.Counter((p['set'],p['milestone']) for p in passives))
json.dump(dict(passives=passives,milestones=[dict(id=i_,points=lim,label=lab) for lim,i_,lab in MS],now=s0),open('/home/user/full/assembled.json','w'))
for kind,x,p in seq:
    if kind=='g': print(p, ms(p),'G',x['rec']['name'],x['cost'],round(x['ratio'],2))
    else: print(p, ms(p),'S',N[x[0]['node']]['name'] if x[0] else '-','|',N[x[1]['node']]['name'] if x[1] else '-')
