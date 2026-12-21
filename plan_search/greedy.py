import sys,json,time,collections,heapq
sys.path.insert(0,'/home/user/full')
exec(open('/home/user/full/graph.py').read())
import ev
ev.load('/home/user/full/base.xml')
state_in, track, budget, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
maxcost=int(sys.argv[5]) if len(sys.argv)>5 else 10
tree={int(k):v for k,v in json.load(open(state_in)).items()}
DUELIST=50986
# metrics: (group,set). boss=SS(1)+BB(10) in set 1, clear=CS(9) in set 2
DEF = track==10
if DEF: track=0
if track==0: metrics=((1,1),(10,1),(9,2))
elif track==1: metrics=((1,1),(10,1))
elif track==2: metrics=((9,2),)
def score(res,base):
    d={r['g']:r for r in res}; b={r['g']:r for r in base}
    rel=lambda g,k:(d[g][k]/b[g][k]-1) if b[g][k] else 0
    boss = 0.8*rel(1,'dps')+0.2*rel(10,'dps') if 1 in d else 0
    clear = rel(9,'hit') if 9 in d else 0
    ehp = rel(metrics[0][0],'ehp')
    life = rel(metrics[0][0],'life')
    if DEF: return ehp
    if track==0: return 0.45*boss+0.30*clear+0.25*ehp
    if track==1: return boss+0.15*ehp
    if track==2: return clear+0.15*ehp
def ok(n,m):  # node usable as path for mode m
    return n in tree and (tree[n]==0 or tree[n]==m)
def paths():
    start=[n for n in tree if ok(n,track) and n in N and not N[n]['asc']]+[DUELIST]
    dist={n:0 for n in start}; par={}
    q=collections.deque(start)
    while q:
        u=q.popleft()
        if dist[u]>=maxcost: continue
        for v in G[u]:
            if v in dist or N[v]['start']: continue
            if v in tree: continue   # allocated in another mode: blocked
            dist[v]=dist[u]+1; par[v]=u; q.append(v)
    def path(n):
        p=[]
        while dist.get(n,0)>0: p.append(n); n=par[n]
        return p[::-1]
    return dist,path
base=ev.evaluate(tree,metrics)
spent=0; log=[]
stale={}
while spent<budget:
    dist,path=paths()
    cands=[n for n,k in dist.items() if 0<k<=min(maxcost,budget-spent) and N[n]['kind'] in 'NK']
    # also allow 1-2 point small-node grabs
    cands+=[n for n,k in dist.items() if 0<k<=1 and N[n]['kind']=='s' and n not in cands]
    def gain(n):
        t=dict(tree)
        for p in path(n): t[p]=track
        r=ev.evaluate(t,metrics); return score(r,base)
    # lazy: compute stale ratio upper bound, refresh best few
    heap=[]
    for n in cands:
        if n not in stale: stale[n]=gain(n)
        heapq.heappush(heap,(-stale[n]/dist[n],n))
    best=None
    for _ in range(12):
        if not heap: break
        r,n=heapq.heappop(heap)
        g=gain(n); stale[n]=g
        ratio=g/dist[n]
        if heap and ratio < -heap[0][0]-1e-9:
            heapq.heappush(heap,(-ratio,n)); continue
        best=(n,g); break
    if best is None and heap:
        r,n=heapq.heappop(heap); best=(n,stale[n])
    if not best or best[1]<=0.0005:
        print('stop: no positive gain',flush=True); break
    n,g=best; p=path(n)
    for x in p: tree[x]=track
    spent+=len(p)
    base=ev.evaluate(tree,metrics)
    for k in list(stale):  # gains are relative to new base; invalidate those near
        stale[k]=stale[k]  # keep as upper bound
    stale.pop(n,None)
    rec=dict(pick=n,name=N[n]['name'],cost=len(p),gain=round(g*100,2),path=p,spent=spent)
    log.append(rec); print(json.dumps(rec),flush=True)
    json.dump({'tree':tree,'log':log},open(out,'w'))
print('done',spent,flush=True)
