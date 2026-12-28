import json
from cod import Enc
from fonte import *
import uharfbuzz as hb
S=json.load(open('sil.json'));e=Enc();ks=[k for k in S if 'pts' in S[k]]
def poly(P,t):
    # começa no ponto do maior passo, para o fecho não custar nada; diferença de um ponto ao outro
    x=y=0
    for a,b in P:e.num(t,a-x);e.num(t+1,b-y);x,y=a,b
for k in ks:e.num(0,len(S[k]['pts'])-90);poly(S[k]['pts'],1)
n1=len(e.o)
# título: as letras da Fraunces, comando a comando (0 fim, 1 M, 2 l, 3 q, 4 z)
import re
SRC=open('/home/claude/animal-do-dia/widget/widget.js').read() if 0 else __import__('os').popen('git -C /home/claude/animal-do-dia show checkpoint-pre-proposta-b:widget/widget.js').read()
c_=lambda ch:ord(ch)-35-(ord(ch)-35>57)
for ch in 'animldo':
    adv,g=re.search(r'"%s":\[(\d+),"([^"]+)"\]'%ch,SRC).groups();e.num(16,int(adv)-100);i=0
    while i<len(g):
        k=g[i];i+=1;e.num(17,' Mlqz'.index(k))
        if k=='M':
            for z in(0,2):e.num(18,c_(g[i+z])*91+c_(g[i+z+1])-99)
            i+=4
        elif k in 'lq':
            for z in range(2 if k=='l' else 4):e.num(19+(2 if k=='q' else 0)+z,c_(g[i])-45);i+=1
    e.num(17,0)
def pecas(parts,two):
    for v in parts.values():
        e.num(3,len(v[0]))
        x=y=u=w=0
        for ci,c in enumerate(v[0]):
            e.num(4,len(c)-12);pf=1
            for i,(a,b,on) in enumerate(c):
                e.bit((5,pf),on);pf=on;e.num(6,a-x);e.num(7,b-y);x,y=a,b
                if two:A,B_,_=v[1][ci][i];e.num(8,(A-a)-u);e.num(9,(B_-b)-w);u,w=A-a,B_-b
def tab(table,parts,two):
    ix={n:i for i,n in enumerate(parts)}
    for ch,(adv,L) in table.items():
        e.num(10,adv[0]-140)
        if two:e.num(11,adv[1]-adv[0])
        e.num(12,len(L)-1)
        for j,(n,off) in enumerate(L):
            e.num(13 if j==0 else 15,ix[n]);
            if j:
                e.num(14,off[0][0]);e.num(14,off[0][1])
                if two:e.num(14,off[1][0]-off[0][0]);e.num(14,off[1][1]-off[0][1])
p,t=glyphs([R,Bo],rom);pi,ti=glyphs([I],ita)
pecas(p,1);tab(t,p,1);n2=len(e.o);pecas(pi,0);tab(ti,pi,0);n3=len(e.o)
# primeiro plano: para cada bioma de 1 a 11, vertical e horizontal
G=json.load(open('g.json'))
for b in ['1','2','3','4','5','6','7','8','9','10','3B']:
    for o in 'vh':
        e.num(25,len(G[b+o]))
        for g in G[b+o]:
            for i,v in enumerate(g):e.num(26+i,v)
blob=e.done();print('silhuetas',n1,'romana',n2-n1,'itálica',n3-n2,'bytes; texto final',len(blob))
# entrelaçamento de pares que aparecem nos textos
def kern(font,txts,w):
    f=io.BytesIO();font.save(f);face=hb.Face(f.getvalue());F=hb.Font(face);cm={v:k for k,v in font.getBestCmap().items()};go=font.getGlyphOrder();K={}
    prs={a+b for t_ in txts for a,b in zip(t_,t_[1:]) if ' ' not in a+b}
    for pr in prs:
        b=hb.Buffer();b.add_str(pr);b.guess_segment_properties();hb.shape(F,b,{'kern':True,'liga':False});x=b.glyph_positions[0].x_advance-font['hmtx'][font.getBestCmap()[ord(pr[0])]][0]
        if len(b.glyph_positions)==2 and abs(x)>=10:K[pr]=x
    return K
B=json.load(open('../paths.json'))['B']
kr=kern(R,[b[3] for b in B]+[b[4] for b in B]+[FIX]+[b[8]+' '+b[9] for b in B],400);kb=kern(Bo,[b[1] for b in B]+[b[8]+' '+b[9] for b in B],700);ki=kern(I,[b[2] for b in B],400)
print(len(kr),len(kb),len(ki));print(sorted(kr.items(),key=lambda q:q[1])[:40]);print(sorted(kb.items(),key=lambda q:q[1])[:30]);print(sorted(ki.items(),key=lambda q:q[1])[:20])
json.dump(dict(blob=blob,ks=ks,sil={k:[S[k]['cm'],S[k]['w'],S[k]['h'],S[k].get('path')] for k in S},rom=rom,ita=ita,np=len(p),npi=len(pi),kr=kr,kb=kb,ki=ki),open('blob.json','w'))
