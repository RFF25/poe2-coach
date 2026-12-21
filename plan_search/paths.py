import json
exec(open('/home/user/full/graph.py').read())
A=json.load(open('/home/user/full/assembled.json'))
L={0:'Global',1:'Set I (bosses)',2:'Set II (packs)',3:'Set III (crossbow)'}
for m in A['milestones']:
    print(f"\n### {m['id']}: {m['label']}\n")
    for s in (0,1,2,3):
        ps=[p for p in A['passives'] if p['milestone']==m['id'] and p['set']==s]
        if not ps: continue
        groups=[]
        for p in ps:
            if groups and groups[-1][0]==p['pick']: groups[-1][1].append(p['node'])
            else: groups.append((p['pick'],[p['node']]))
        items=[]
        for pick,nodes in groups:
            v=N[pick]; nm_=f"**{v['name']}** ({pick})" if v['kind'] in 'NKJ' else f"{v['name']} ({pick})"
            if pick not in nodes: items.append(f"toward {nm_}: " + ' → '.join(str(n) for n in nodes))
            elif len(nodes)>1: items.append(f"{nm_} via " + ' → '.join(str(n) for n in nodes[:-1]))
            else: items.append(nm_)
        print(f"- **{L[s]}** ({len(ps)} nodes): " + '; '.join(items))
