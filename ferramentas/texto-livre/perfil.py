# Para cada recorte: em 8 faixas de altura, até onde ele avança (x mínimo se entra pela direita, máximo se entra pela esquerda)
import json,numpy as np
from PIL import Image
P=json.load(open('perto.json')); F='/home/claude/animal-do-dia/fundos/camadas-b/bioma-'; NOVO={1:'01b',10:'10b',11:'03bb'}
P[9][0][0]=[42,1090,76,240,203,0,26,1328,0]
out=[]
for b in range(11):
    L=[]
    for o in (0,1):
        W=1536 if o else 1024
        n=('03b' if b==10 else f'{b+1:02d}')+('-h' if o else '-v')
        if not o and b+1 in NOVO:n=NOVO[b+1]+'-v'
        T=np.asarray(Image.open(F+n+'.png').convert('RGBA'))[...,3]; E=[]
        for x,y,w,h,px,py,rx,ry,ph in P[b][o]:
            A=T[py:py+h,px:px+w]>45; left=x+w/2<W*.25; r=[]
            for i in range(8):
                q=A[h*i//8:max(h*i//8+1,h*(i+1)//8)]; c=np.where(q.any(0))[0]
                r.append(-1 if not len(c) else int(x+c[-1]+1 if left else x+c[0]))
            E.append(r); print(b+1,'vh'[o],'E' if left else 'D',[x,y,w,h],r)
        L.append(E)
    out.append(L)
json.dump(out,open('perfil.json','w'),separators=(',',':')); print(len(open('perfil.json').read()))
