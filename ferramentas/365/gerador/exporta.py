import json,os,re,urllib.parse as U
D='/home/claude/animal-do-dia/';B=json.load(open('../paths.json'))['B'];S=json.load(open('sil.json'));Q=json.load(open('/home/claude/lista365/novos.json'))
print('sem pontos',[k for k in S if 'pts' not in S[k]])
R=[]
for b in B:
    s=S[b[7]];R.append([b[0],b[1],b[2],b[3],b[4],U.unquote(b[5]),round(b[6],3),[s['cm'],s['w'],s['h'],s['pts']],b[8],b[9]])
for a in Q:R.append([11 if a['bioma']=='3B' else int(a['bioma']),a['nome'],a['lat'],a['fato'],a['onde'],a['foto'],a['razao'],a['sil'],a['dim'],a['what']])
assert len(R)==365 and all(R[i][0]!=R[(i+1)%365][0] for i in range(365)) and len({r[1] for r in R})==365 and len({r[2] for r in R})==365,[i for i in range(365) if R[i][0]==R[(i+1)%365][0]]
os.makedirs(D+'dados/animais',exist_ok=True);m=0
for k in range(0,365,12):
    t='[\n'+',\n'.join(json.dumps(r,ensure_ascii=False,separators=(',',':')) for r in R[k:k+12])+'\n]\n';m=max(m,len(t.encode()));open(D+f'dados/animais/{k//12:02d}.json','w').write(t)
print('blocos',(364//12)+1,'maior',m)
J=json.load(open(D+'animais.json'));base=[a for a in J['animais'] if a.get('dia',0)<=70 and not a.get('novo')][:70]
for i,a in enumerate(Q):base.append(dict(id=71+i,bioma=a['bioma'],nome=a['nome'],cientifico=a['lat'],filo=a['filo'],grupo=a['grupo'],onde=a['onde'],fato=a['fato'],tamanho=a['dim']+' '+a['what'],foto=a['foto'],foto_licenca=a['licenca'],foto_autor=a['autor'],novo=True))
J['animais']=base;json.dump(J,open(D+'animais.json','w'),ensure_ascii=False,indent=1);json.dump(R,open('R.json','w'),ensure_ascii=False)
