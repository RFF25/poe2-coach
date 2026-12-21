import sys,json; sys.path.insert(0,'/home/user/full'); import gev
gi,ws,mode,k=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],int(sys.argv[4])
start=json.loads(sys.argv[5]) if len(sys.argv)>5 else []
gev.load('/home/user/full/base.xml')
G=gev.G
bad=('Spell','Minion','Totem','Trap','Curse','Grenade','Ammunition','Channelling','Remnant','Warcry','Mark','Plant','Hazard','Storm','Persistent','Command','Herald','Shapeshift','Lineage','Banner')
EXC={'Hourglass','Ambrosia I','Ambrosia II','Concoct I','Concoct II','Lifetap','Delayed Gratification','Overabundance I','Overabundance II','Perfection','Deliberation','Gorge','Hit and Run','Opening Move'}
cands=[n for n,d in G.items() if d['support'] and d['tier']>=1 and not any(b in d['tags'] for b in bad) and n not in EXC]
def score(m):
    if mode=='use': return m['dps']/m['aps'] if m['aps'] else 0
    if mode=='hit': return m['hit']
    if mode=='blend': return (m['dps']*(m['dps']/m['aps']))**0.5 if m['aps'] else 0
    return m['dps']
chosen=list(start)
gev.setgems(gi,chosen); base=score(gev.measure(gi,ws)); print('base',chosen,round(base),flush=True)
while len(chosen)<k:
    fams={G[c]['family'] for c in chosen}
    res=[]
    for c in cands:
        if c in chosen or G[c]['family'] in fams: continue
        gev.setgems(gi,chosen+[c]); m=gev.measure(gi,ws); res.append((score(m),c,m))
    res.sort(reverse=True)
    print('round',len(chosen)+1,[(c,round((s/base-1)*100,1)) for s,c,m in res[:8]],flush=True)
    s,c,m=res[0]; chosen.append(c); base=s
print('final',chosen,json.dumps(m),flush=True)
