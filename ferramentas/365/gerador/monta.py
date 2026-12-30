import json,re,random,urllib.parse as U,collections,os
exec(open('le.py').read());C=json.load(open('C.json'));F=json.load(open('F.json'));S=json.load(open('sil.json'))
rows={}
for i in range(1,5):
    for l in open(f'fatos{i}.txt'):p=l.rstrip('\n').split('|');rows[int(p[0])]=p
FIX={0:'A fêmea tem um filhote a cada sete ou oito anos, um dos maiores intervalos entre os mamíferos. Ele aprende tudo com ela.',
23:'Come sobretudo folhas, brotos e frutos. Toda noite, cada adulto monta um ninho novo. Só o gorila-oriental é um primata maior.',
51:'É mais parente do gato que do cachorro. As fêmeas costumam mandar no clã e são maiores que os machos.',
63:'Não é preta por fora: o nome vem do interior escuro da boca. É das cobras mais rápidas, e o veneno paralisa os músculos.',
119:'O leite chega a 40% de gordura. O filhote branco mama por uns 12 dias, triplica de peso, e a mãe vai embora.',
160:'Tem até 75 pelos por poro, contra um a três dos nossos. Toma banho de poeira, porque a água custa a secar.',
161:'É um dos canídeos mais raros do mundo, com cerca de 500 vivos. Lambe o néctar de flores e pode até levar pólen no focinho.',
167:'É uma das duas espécies de beija-flor-gigante, as maiores do mundo. Bate as asas só umas 15 vezes por segundo.',
178:'Em pé, é a mais alta das aves que voam na América do Sul. O papo vermelho incha e fica mais vivo quando ele se agita.',
122:'Pode viver mais de 200 anos, recorde entre os mamíferos. Pontas de arpão antigas, achadas nela, ajudaram a provar isso.'}
inf={a['lat']:a for a in L};inf['Isistius brasiliensis']=dict(bioma='10',nome='Tubarão-charuto',lat='',grupo='Tubarões e raias',filo='Cordados')
FO=open('fotos.txt').read();dim=dict((int(a),(int(b),int(c))) for a,b,c in re.findall(r'(\d+):(\d+)x(\d+)',FO.split('@@')[0]));com={}
for x in FO.split('@@')[1].split(' ## '):
    p=x.strip().split('|')
    if len(p)>4:com[int(p[0])]=(int(p[1]),int(p[2]),p[4],p[5],p[-1].split('?')[0].replace('U:','').replace('https://upload.wikimedia.org/wikipedia/commons/',''))
for i,w,h,li,au,u in((199,1228,366,'Public domain','Krüger','e/e2/Acipenser_sturio.jpg'),(220,2200,1192,'Public domain','Gervais et Boulart','3/30/Exocoetus_volitans.jpg'),(225,560,237,'Public domain','NOAA','1/18/Thresher_shark.jpg'),(250,2329,1863,'CC BY-SA 4.0','Rosser1954','6/67/Queen_Conch_%28Aliger_gigas%29._The_Glencairn_Aisle%2C_Kilmaurs%2C_East_Ayrshire.jpg'),(64,988,848,'CC BY-SA 3.0','HCA','4/4d/Ball_python_lucy.JPG')):com[i]=(w,h,li,au,u)
A=[]
for i,n in enumerate(C):
    r=rows[i];a=inf[n];fato=FIX.get(i,r[2]).replace("d'água",'da água').replace('Não toque!','Não toque.').replace(';',',')
    if i in com:
        w,h,li,au,u=com[i];u=U.unquote(u);foto=('https://upload.wikimedia.org/wikipedia/commons/'+u) if w<=960 else 'https://thumb.wikimedia.org/wikipedia/commons/thumb/'+u+'/960px-'+u.split('/')[-1]
    else:
        assert F[i][0]=='i',(i,F[i]);w,h=dim[i];foto=F[i][1].replace('medium','large');li,au=F[i][2],F[i][3]
    s=S[str(i)] if str(i) in S else S[i]
    A.append(dict(bioma=a['bioma'],nome=a['nome'],lat='Gênero Grimpoteuthis' if n.startswith('Grimpo') else n,fato=fato,onde=r[1].replace("d'água",'da água'),foto=foto,razao=round(w/h,3),sil=s,dim=r[3],what=r[4],filo=a['filo'],grupo=a['grupo'],licenca=li,autor=re.sub(r'\s+',' ',au).replace('&amp;','&')))
print(collections.Counter(a['filo'] for a in A),collections.Counter(a['bioma'] for a in A))
bn=lambda b:11 if b=='3B' else int(b)
old=[b[0] for b in json.load(open('/home/claude/fg/paths.json'))['B']]
def tenta(seed):
    R=random.Random(seed);left=A[:];R.shuffle(left);seq=[];last={};cnt=collections.Counter(a['bioma'] for a in left);prev=old[-1];pg=None;nf=0
    N=len(left);prevf=-9
    for d in range(N):
        rem=N-d;outros=[a for a in left if a['filo']!='Cordados'];quer=len(outros)*1.0/rem;best=None
        for k,a in enumerate(left):
            b=a['bioma']
            if bn(b)==prev or (d==N-1 and bn(b)==old[0]):continue
            z=a['filo']!='Cordados';s=cnt[b]*2.2/rem*N/27+min(d-last.get(b,-15),15)*.45+R.random()*1.2
            s+= (3 if (d-prevf)>=5 else -4) if z else 0
            if a['grupo']==pg:s-=2.5
            if best is None or s>best[0]:best=(s,k)
        if best is None:return None
        a=left.pop(best[1]);seq.append(a);prev=bn(a['bioma']);last[a['bioma']]=d;cnt[a['bioma']]-=1;pg=a['grupo']
        if a['filo']!='Cordados':prevf=d
    return seq
for sd in range(200):
    q=tenta(sd)
    if q:break
gap=[i for i,a in enumerate(q) if a['filo']!='Cordados'];print('semente',sd,'maior intervalo sem os outros filos',max(b-a for a,b in zip([-1]+gap,gap+[295])),'grupo repetido',sum(q[i]['grupo']==q[i+1]['grupo'] for i in range(294)))
t=''.join(a['nome']+a['fato']+a['onde']+a['dim']+a['what'] for a in q);print('letras',sorted(set(t)-set("%,-.0123456789:ABCDEFGHIJKLMNOPQRSTUVXZabcdefghijklmnopqrstuvwxzÀÁÉÍàáâãçéêíóôõú ")),max((len(a['fato']),a['nome']) for a in q),max((len(a['onde']),a['nome']) for a in q))
json.dump(q,open('novos.json','w'),ensure_ascii=False)
print(' · '.join(f"{a['nome']}({a['bioma']})" for a in q[:40]))
