import sys,json; sys.path.insert(0,'/home/user/full'); import ev
ev.load('/home/user/full/base.xml')
A=json.load(open('/home/user/full/assembled.json'))
cur={int(k):v for k,v in A['now'].items()}
base=ev.evaluate(cur); b={r['g']:r for r in base}
print('now', {g:(round(r['dps']),round(r['hit']),r['ehp'],r['life']) for g,r in b.items()})
out={}
for m in A['milestones']:
    for p in A['passives']:
        if p['milestone']==m['id']: cur[p['node']]=p['set']
    r={x['g']:x for x in ev.evaluate(cur)}
    out[m['id']]=dict(boss_ss=round((r[1]['dps']/b[1]['dps']-1)*100,1), boss_bb=round((r[10]['dps']/b[10]['dps']-1)*100,1), clear_cs=round((r[9]['hit']/b[9]['hit']-1)*100,1), ehp=round((r[1]['ehp']/b[1]['ehp']-1)*100,1), life=r[1]['life'], str=r[1]['str'],dex=r[1]['dex'],int=r[1]['int'])
    print(m['id'],out[m['id']],flush=True)
json.dump(out,open('/home/user/full/mscmp.json','w'))
