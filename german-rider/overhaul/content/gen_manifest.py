import re, json, pathlib
root = pathlib.Path(__file__).parent.parent
def slug(s):
    s = s.lower().replace('ä','ae').replace('ö','oe').replace('ü','ue').replace('ß','ss')
    return re.sub(r'[^a-z0-9]+','-',s).strip('-')
def norm(name): return re.sub(r'\s*/\s*',' / ',name.strip())
places = {}
def add_place(icon, name):
    name = norm(name)
    if name not in places: places[name] = {'icon':icon,'core':[],'niche':[],'wild':[]}
    return places[name]
red = (root/'REDESIGN-135.md').read_text()
for line in red.splitlines():
    m = re.match(r'- (\S+) ([^:]+): (.+)$', line)
    if m and '·' in m.group(3):
        icon, name, topics = m.groups()
        topics = [t.strip() for t in topics.split('·')]
        if len(topics) == 5: add_place(icon, name)['core'] = topics
cat = (root/'PLACE-MODE-CATALOGUE.md').read_text()
for line in cat.splitlines():
    if '🟣' not in line or not line.startswith('- '): continue
    m = re.match(r'- (\S+) (?:\*\*)?([^*:]+?)(?:\*\*)?: (.+)$', line)
    if not m: continue
    icon, name, rest = m.groups()
    parts = [t.strip() for t in rest.split('·')]
    p = add_place(icon, name)
    if len(parts) >= 10:
        p['core'] = parts[:5]
        p['niche'] = [t.replace('🟣','').strip() for t in parts[5:8]]
        p['wild'] = [t.replace('🔴','').strip() for t in parts[8:10]]
    elif len(parts) == 5:
        p['niche'] = [t.replace('🟣','').strip() for t in parts[:3]]
        p['wild'] = [t.replace('🔴','').strip() for t in parts[3:5]]
story = (root/'STORYLINE-AND-MODES.md').read_text()
journey = []; act = None
for line in story.splitlines():
    m = re.match(r'## (Act .+|Finale.*)$', line)
    if m: act = m.group(1)
    m = re.match(r'(\d+)\. (\S+) ([^—]+)— (.+)$', line)
    if m and act:
        n, icon, place, topic = m.groups()
        journey.append({'id':f'J-{int(n):02d}','mode':'journey','n':int(n),'act':act,
                        'place':norm(place),'icon':icon,'topic':topic.strip()})
scenarios = []
for pi, (name, p) in enumerate(places.items()):
    assert len(p['core'])==5 and len(p['niche'])==3 and len(p['wild'])==2, (name, p)
    for kind in ('core','niche','wild'):
        for i, topic in enumerate(p[kind]):
            scenarios.append({'id':f"P-{slug(name)}-{kind[0]}{i+1}",'mode':'place',
                'place':name,'icon':p['icon'],'placeIdx':pi,'kind':kind,'idx':i,'topic':topic})
print('places:',len(places),'place scenarios:',len(scenarios),'journey:',len(journey))
manifest = {'places':[{'name':k,'icon':v['icon']} for k,v in places.items()],
            'placeScenarios':scenarios,'journey':journey}
(root/'content'/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=1))
allitems = journey + scenarios
batches = [allitems[i:i+20] for i in range(0,len(allitems),20)]
for bi, b in enumerate(batches,1):
    (root/'content'/f'batch-{bi:02d}-brief.json').write_text(json.dumps(b,ensure_ascii=False,indent=1))
print('batches:',len(batches),'total:',len(allitems))
