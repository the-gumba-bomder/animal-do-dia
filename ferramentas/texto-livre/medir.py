# mede, animal por animal, se um elemento de primeiro plano toca nas letras do painel
import re,sys,subprocess,io,os
import numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
D=sys.argv[1]
def ras(svg,name):
    p=subprocess.run(['rsvg-convert','-u',name],input=None,capture_output=True) if 0 else None
    fn=f'{D}/_{name}.svg'; open(fn,'w').write(svg); r=subprocess.run(['rsvg-convert','-u',fn],capture_output=True); os.remove(fn)
    return np.asarray(Image.open(io.BytesIO(r.stdout)).convert('RGBA'))[...,3].astype(int)
def um(f):
    s=open(f'{D}/{f}').read(); d=s.index('</defs>'); head,body=s[:d],s[d:]
    ph=re.search(r'<(rect|image)[^>]*(fill="#777"|foto)[^>]*/>',body); 
    a,b=body[:ph.start()],body[ph.end():]
    # sobreposições dentro do painel: imagens das camadas, menos a primeira (o vidro)
    keep=[m.group(0) for m in re.finditer(r'<image[^>]*camadas[^>]*/>',a)][1:]
    O=re.sub(r'<(image|path|rect)\b[^>]*/>',lambda m:m.group(0) if m.group(0) in keep else '',a)
    O+=re.sub(r'<(image|path|rect)\b[^>]*/>','',b)
    T=re.sub(r'<(image|path|rect)\b[^>]*/>','',a)+re.sub(r'<(image|rect)\b[^>]*/>','',b)
    n=f[:-4]; o=ras(head+O,n+'o'); t=ras(head+T,n+'t'); q=(o>70)&(t>110)
    ys,xs=np.where(q); return n,int(q.sum()),(int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())) if len(xs) else None
if __name__=='__main__':
    with ThreadPoolExecutor(8) as ex: R=list(ex.map(um,sorted(f for f in os.listdir(D) if re.fullmatch(r'\d+\.svg',f))))
    import json;L=[]
    import glob
    for f in sorted(glob.glob('/home/claude/animal-do-dia/dados/animais/*.json')): L+=json.load(open(f))
    from collections import Counter,defaultdict
    tot=Counter(x[0] for x in L); g=defaultdict(list)
    for n,c,bx in R:
        if c>12:g[L[int(n)][0]].append((int(n),L[int(n)][1],c,bx))
    for b in range(1,12): print('bioma',b,':',len(g[b]),'de',tot[b],'com toque', g[b][:4])
