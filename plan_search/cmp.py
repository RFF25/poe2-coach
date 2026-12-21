import sys,json; sys.path.insert(0,'/home/user/full'); import ev
ev.load('/home/user/full/base.xml')
s0={int(k):v for k,v in json.load(open('/home/user/full/s0.json')).items()}
T={int(k):v for k,v in json.load(open('/home/user/full/target.json'))['tree'].items()}
a=ev.evaluate(s0); b=ev.evaluate(T)
for x,y in zip(a,b): print(x['g'], 'dps %.0f -> %.0f (%+.1f%%)'%(x['dps'],y['dps'],(y['dps']/x['dps']-1)*100), 'hit %.0f -> %.0f (%+.1f%%)'%(x['hit'],y['hit'],(y['hit']/x['hit']-1)*100), 'life',x['life'],y['life'],'ehp',x['ehp'],y['ehp'],'armour',x['armour'],y['armour'],'eva',x['evasion'],y['evasion'],'str',x['str'],y['str'],'dex',x['dex'],y['dex'],'int',x['int'],y['int'])
