from base import *
import numpy as np,cv2
from pymatting import estimate_alpha_cf,estimate_foreground_ml
def _poly(shape,polys,ox,oy):
    m=np.zeros(shape,np.uint8)
    for p in polys: cv2.fillPoly(m,[np.round((np.array(p,float)-[ox,oy])*8).astype(np.int32)],255,cv2.LINE_AA,3)
    return m
_c={}
def img(b,o):
    if (b,o) not in _c:_c[b,o]=np.asarray(src(b,o))
    return _c[b,o]
def cut(b,o,polys,mode='leaf',band=4,pad=14,cut_y=None,thr=None,sig=7,soft=4):
    """recorte com alfa, dos próprios pixels. polys em coordenadas da imagem. devolve (x,y,RGBA float)"""
    A=img(b,o);H,W=A.shape[:2];a=np.concatenate([np.array(p,float) for p in polys])
    x0=int(max(0,a[:,0].min()-pad));y0=int(max(0,a[:,1].min()-pad));x1=int(min(W,a[:,0].max()+pad+1));y1=int(min(H,a[:,1].max()+pad+1))
    I=A[y0:y1,x0:x1].astype(np.float64)/255;m=_poly(I.shape[:2],polys,x0,y0)
    if mode=='leaf':
        k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*band+1,)*2)
        # bordas da imagem não contam como contorno
        big=cv2.copyMakeBorder(m,20,20,20,20,cv2.BORDER_REPLICATE);fgm=cv2.erode(big,k)[20:-20,20:-20];bgm=cv2.dilate(big,k)[20:-20,20:-20]
        t=np.full(m.shape,.5);t[fgm>250]=1;t[bgm<5]=0
    else:
        # vegetação fina: separa por verde/brilho em relação à vizinhança, só dentro da região traçada
        if mode=='fern': v=(I[...,1]*2-I[...,0]-I[...,2]*.9)+.35*(I.mean(2)-cv2.GaussianBlur(I.mean(2),(0,0),14))
        elif mode=='rg': v=I[...,0]-I[...,1]
        elif mode=='dark': v=-I.mean(2)
        elif mode=='warm': v=I[...,0]-I[...,2]
        else: v=I[...,0]*.6+I[...,1]*.4;v=v-cv2.GaussianBlur(v,(0,0),sig)
        lo,hi=thr;s=np.clip((v-lo)/(hi-lo),0,1)*(m/255.)
        if mode=='grass':
            soft=np.clip(cv2.GaussianBlur(m,(0,0),soft)/255.*(1 if soft<6 else 1.5)-(0 if soft<6 else .45),0,1)*(m>0);al=np.clip(s,0,1)*soft
            al=cv2.GaussianBlur(al,(0,0),.5);return x0,y0,np.dstack([I,al])
        t=np.full(m.shape,.5);t[s>.95]=1;t[cv2.dilate((s>.15).astype(np.uint8),np.ones((5,5)))==0]=0;t[m<5]=0
    al=estimate_alpha_cf(I,t,laplacian_kwargs=dict(epsilon=1e-6));al=np.clip((al-.06)/.88,0,1)
    if mode=='leaf': al=np.maximum(al,cv2.GaussianBlur(cv2.erode(big,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)))[20:-20,20:-20],(0,0),.8)/255.*.97)
    if mode in('fern','rg','warm','dark'): al*=np.clip(cv2.GaussianBlur(m,(0,0),1.2)/255.*1.4,0,1)
    F=np.clip(estimate_foreground_ml(I,al),0,1);return x0,y0,np.dstack([F,al])
