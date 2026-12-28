import json,glob,re
T={}
for f in glob.glob('/tmp/claude-tool-results/*/mcp-remote-devices-Claude_Browser__browser_batch-*.txt'):
    for b in json.load(open(f)):
        t=b['text']; m=re.search(r'URL: (\S+)',t)
        if m and '[get_page_text]' in t[:40] or m and t.lstrip().startswith(('Title','[get')):
            T[m.group(1).split('/wiki/')[-1][:60]]=t
json.dump(T,open('txt.json','w'))
print({k:len(v) for k,v in T.items()})
for k,v in T.items():
    if 'langlinks' in v:
        for m in re.finditer(r'"title":"([^"]+)"(?:,"langlinks":\[\{"lang":"pt","title":"([^"]+)")?',v):
            pass
        j=re.search(r'\{"(?:batchcomplete|continue)".*\}\}',v)
        try:
            d=json.loads(j.group(0)); print('; '.join(p['title']+' = '+(p.get('langlinks',[{}])[0].get('title') or '-') for p in d['query']['pages']))
        except Exception as e: print(e,v[:300])
