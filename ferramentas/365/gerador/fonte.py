# Extrai da Figtree só as letras usadas: contornos de Regular 400, Bold 700 e Italic 400. 500 e 600 são instâncias exatas entre os dois primeiros.
import json,io
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
D='/home/claude/animal-do-dia/fontes/figtree/'
B=json.load(open('../paths.json'))['B']
FIX='Pessoa: 1,70 m Mão: 18 cm Dedo: 1,6 cm ONDE VIVE '
NV=json.load(open('/home/claude/lista365/novos.json'))
rom=''.join(sorted(set(FIX+''.join(b[1]+b[3]+b[4]+b[8]+b[9] for b in B)+''.join(a['nome']+a['fato']+a['onde']+a['dim']+a['what'] for a in NV)+"'/;()yYWÂÊÔÓÚü")-{' '}));ita=''.join(sorted(set(''.join(b[2] for b in B)+''.join(a['lat'] for a in NV))-{' '}))
def inst(f,w):
    t=TTFont(D+f);return instancer.instantiateVariableFont(t,{'wght':w},overlap=instancer.OverlapMode.KEEP_AND_DONT_SET_FLAGS)
def contours(t,g):
    G=t['glyf'][g];o=[];
    if G.numberOfContours<=0:return []
    c,e,fl=G.getCoordinates(t['glyf']);a=0
    for z in e:o.append([(c[i][0],c[i][1],fl[i]&1) for i in range(a,z+1)]);a=z+1
    return o
Q=4
def glyphs(fonts,chars):
    """peças únicas; letra acentuada = letra + acento deslocado"""
    parts={};table={}
    for ch in chars:
        g=fonts[0].getBestCmap()[ord(ch)];L=[]
        G=[f['glyf'][g] for f in fonts]
        if G[0].isComposite():
            for i,c in enumerate(G[0].components):
                n=c.glyphName;comp=[x.components[i] for x in G];assert not hasattr(c,'transform') or c.transform==[[1,0],[0,1]],ch
                L.append((n,[(round(x.x/Q),round(x.y/Q)) for x in comp]))
        else:L.append((g,[(0,0)]*len(fonts)))
        for n,_ in L:
            if n not in parts:
                cs=[contours(f,n) for f in fonts];assert not fonts[0]['glyf'][n].isComposite(),n
                parts[n]=[[[(round(p[0]/Q),round(p[1]/Q),p[2]) for p in c] for c in x] for x in cs]
        table[ch]=([round(f['hmtx'][g][0]/Q) for f in fonts],L)
    return parts,table
R,Bo,I=inst('Figtree[wght].ttf',400),inst('Figtree[wght].ttf',700),inst('Figtree-Italic[wght].ttf',400)
ax=lambda w:{400:.16668701171875,500:.28668212890625+0,600:.42999267578125,700:.5999755859375}.get(w)
if __name__=='__main__':
    p,t=glyphs([R,Bo],rom);pi,ti=glyphs([I],ita)
    print(len(rom),len(p),sum(len(c) for v in p.values() for c in v[0]),len(ita),len(pi),sum(len(c) for v in pi.values() for c in v[0]));print([c for c in t if len(t[c][1])>1])
    # conferência: 500 e 600 por interpolação batem com as instâncias oficiais
    n=lambda w:{400:1/6,500:1/3,600:.5,700:2/3}[w]
    import numpy as np
    av=TTFont(D+'Figtree[wght].ttf')['avar'].segments['wght'];nn=lambda w:np.interp((w-300)/600,sorted(av),[av[k] for k in sorted(av)])
    T={w:float((nn(w)-nn(400))/(nn(700)-nn(400))) for w in(500,600)};print(T)
    for w in(500,600):
        X=inst('Figtree[wght].ttf',w);m=0
        for ch in rom:
            g=X.getBestCmap()[ord(ch)]
            a,b,c=[X_['glyf'][g].getCoordinates(X_['glyf'])[0] for X_ in(R,Bo,X)]
            m=max(m,max(abs(a[i][j]+(b[i][j]-a[i][j])*T[w]-c[i][j]) for i in range(len(a)) for j in(0,1)))
        print(w,'maior diferença em unidades de 1000 por corpo:',round(m,2))
    # kerning que de fato aparece nos textos
    import uharfbuzz as hb
