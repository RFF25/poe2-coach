import re,json
T=open('/home/user/pob/src/Data/Gems.lua').read()
G={}
for m in re.finditer(r'\n\t\["([^"]+)"\] = \{(.*?)\n\t\},',T,re.S):
    b=m.group(2)
    name=re.search(r'\bname = "([^"]*)"',b)
    if not name: continue
    d=dict(gemId=re.search(r"gameId = \"([^\"]*)\"",b).group(1) if "gameId" in b else m.group(1),name=name.group(1),
        variantId=re.search(r'variantId = "([^"]*)"',b).group(1),
        skillId=re.search(r'grantedEffectId = "([^"]*)"',b).group(1),
        support='support = true' in b,
        family=(re.search(r'gemFamily = "([^"]*)"',b) or re.search(r'name = "([^"]*)"',b)).group(1),
        tier=int((re.search(r'Tier = (\d+)',b) or re.search(r'(0)',b)).group(1)),
        req=tuple(int(x) for x in re.search(r'reqStr = (\d+), reqDex = (\d+), reqInt = (\d+)',b.replace('\n','').replace('\t','').replace(',',', ').replace(',  ',', ')).groups()) if re.search(r'reqStr = (\d+)',b) else (0,0,0),
        tags=re.search(r'tagString = "([^"]*)"',b).group(1) if 'tagString' in b else '')
    G[d['name']]=d
json.dump(G,open('/home/user/full/gems.json','w'))
print(len(G), G['Heft'])
