from base import *
from atlas import parts
from spec import PT
import numpy as np,cv2,json,sys,importlib,types
RF='/usr/share/fonts/truetype/google-fonts/ofl/roboto/Roboto[wdth,wght].ttf'
def font(z,w):
    f=ImageFont.truetype(RF,z);f.set_variation_by_axes([100,w] if f.get_variation_axes()[0]['name'] in(b'Width','Width') else [w,100]);return f
D=2.625
def over(a,rgb,al): a[:]=a*(1-al[...,None])+np.asarray(rgb,np.float32)*al[...,None]
def place(im,x,y,w,h,W,H):
    """desenha im (h,w,c) na caixa em dp"""
    M=np.float32([[w*D/im.shape[1],0,x*D+.5*(w*D/im.shape[1]-1)],[0,h*D/im.shape[0],y*D+.5*(h*D/im.shape[0]-1)]]);return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
def rr(P,W,H,grow=0):
    x,y,w,h=P;m=Image.new('L',(W,H));ImageDraw.Draw(m).rounded_rectangle([x*D,y*D,(x+w)*D,(y+h)*D],16*D,fill=255);return np.asarray(m,np.float32)/255
def fits(G,P,k,ox,oy):
    """regra do widget: quais recortes entram neste tamanho"""
    ok=[]
    for c in G:
        x,y,w,h=ox+c[0]*k,oy+c[1]*k,c[2]*k,c[3]*k;ok.append(True)
    return ok
def sim(b,o,W,H,name='Onça-pintada',fg=True,pt=True,old=False,text=True):
    P,k,ox,oy=geo(W,H);w,h=round(W*D),round(H*D);S=src(b,o);a=cv2.resize(np.asarray(S,np.float32),None,fx=k*D,fy=k*D,interpolation=cv2.INTER_AREA if k*D<1 else 1)
    X,Y=round(-ox*D),round(-oy*D);a=a[Y:Y+h,X:X+w].copy();h,w=a.shape[:2]
    T=np.asarray(Image.open(f'at/{b}{o}.png'),np.float32);G=json.load(open('at/g.json'))[b+o];lying=o=='h'
    bl=T[:400,:600,:3] if lying else T[:600,:400,:3]
    if old:
        bl=np.asarray(S.filter(__import__('PIL.ImageFilter',fromlist=['x']).GaussianBlur(26.6 if lying else 15.6)).resize((600,400) if lying else (400,600)),np.float32)
    BL=place(bl,ox,oy,S.width*k,S.height*k,w,h)
    ph=rr(P['photo'],w,h);over(a,(60,62,60),ph)
    pa=parts(b,o,W,H);col=[int(PT[b][0][i:i+2],16) for i in(1,3,5)]
    def dust(dst,mask):
        for x,y,r,al,z in pa:
            yy,xx=np.mgrid[0:h,0:w] if 0 else np.ogrid[0:h,0:w];d=np.sqrt((xx-x*D)**2+(yy-y*D)**2)/(r*D*(1.7 if z==0 else 1.15));core=(0,.25,.6)[z];m=np.clip((1-d)/(1-core),0,1)*al*mask;over(dst,col,m.astype(np.float32))
    if pt: dust(a,1-ph)
    for n in('scale','sheet'):
        m=rr(P[n],w,h);x,y,pw,phh=P[n];sd=cv2.GaussianBlur(np.roll(m,int(3*D),0),(0,0),5*D)*.2*(1-m);over(a,(0,0,0),sd)
        g=BL.copy();t=np.clip((np.arange(h)/D-y)/phh,0,1);wa=np.interp(t,[0,.4,1],[.1,.05,.05]);g=g*(1-wa[:,None,None])+255*wa[:,None,None]
        if pt: dust(g,m)
        over(a,g,m);im=Image.new('L',(w,h));ImageDraw.Draw(im).rounded_rectangle([x*D,y*D,(x+pw)*D,(y+phh)*D],16*D,outline=255,width=round(D));e=np.asarray(im,np.float32)/255*np.interp(t,[0,.2,.85,1],[.22,.12,.07,.12])[:,None];over(a,(255,255,255),e.astype(np.float32))
        if fg:
            for q,c in enumerate(G):
                sp=T[c[5]:c[5]+c[3],c[4]:c[4]+c[2]].copy();sp[...,:3]*=sp[...,3:]/255;L=place(sp,ox+c[0]*k,oy+c[1]*k,c[2]*k,c[3]*k,w,h);al=L[...,3:]/255
                if n=='scale':al=al*(1-0);
                # cada painel desenha os recortes que o tocam; fora do vidro cobrem a sombra
                a[:]=a*(1-al)+L[...,:3] if n=='sheet' else a
    if fg: pass
    i=Image.fromarray(np.clip(a,0,255).astype(np.uint8))
    if text:
        T2=[]
        x,y,pw,phh=P['sheet']
        if not lying: T2=[(name,x+14,y+10,24,700),('Panthera onca',x+14,y+42,13,400),('Mata mamíferos mordendo através do crânio, entre',x+14,y+62,15,400),('as orelhas, e a mordida fura até casco de tartaruga.',x+14,y+82,15,400),('Onde vive',x+14,y+112,13,400),('Do México ao norte da Argentina',x+14,y+130,13,600)];x,y,pw,phh=P['scale'];T2+=[('Pessoa: 1,70 m',x+8,y+phh-22,13,400),('70 cm até o ombro',x+pw-118,y+phh-22,13,600)]
        else: T2=[(name,x+12,y+8,17,700),('Panthera onca',x+12,y+30,13,400),('Mata mamíferos',x+12,y+50,13,400),('mordendo através do',x+12,y+67,13,400),('crânio, entre as orelhas, e',x+12,y+84,13,400),('a mordida fura até casco',x+12,y+101,13,400)];x,y,pw,phh=P['scale'];T2+=[('70 cm',x+pw-52,y+phh/2-8,13,600)]
        s=Image.new('L',i.size);d=ImageDraw.Draw(s);d2=ImageDraw.Draw(i)
        for t,X,Y,z,wg in T2:d.text((X*D,Y*D+D),t,font=font(round(z*D),wg),fill=217)
        s=Image.fromarray(cv2.GaussianBlur(np.asarray(s),(0,0),2*D/1.2));i.paste((0,0,0),mask=s);s=None
        for t,X,Y,z,wg in T2:d2.text((X*D,Y*D),t,font=font(round(z*D),wg),fill=(244,235,221))
    return i
if __name__=='__main__':
    sim('2','v',373,640,old=True,fg=False,pt=False).save('s0.png')
    A=[sim('2','v',373,640),sim('3','v',373,640)];S=Image.new('RGB',(980*2,1680),'#777')
    for i,x in enumerate(A):S.paste(x,(i*980,0))
    S.save('s1.png');S.crop((0,780,1960,1680)).save('s1b.png')
    A=[sim('2','h',374,204),sim('3','h',374,204)];S=Image.new('RGB',(984*2,540),'#777')
    for i,x in enumerate(A):S.paste(x,(i*984,0))
    S.save('s2.png')
