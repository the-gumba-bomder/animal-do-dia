from cut import *
from spec import S,PT
import random,sys
def rng(seed):
    s=seed
    while True:
        s=(s*1103+12345)%65537;yield s/65537
def parts(b,o,W,H):
    """mesma conta do widget: x,y,r em dp, opacidade, nitidez"""
    col,n,r0,r1,a,t=PT[b];g=rng((int(b) if b!='3B' else 11)*97+(7 if o=='h' else 3));L=[]
    for _ in range(5): next(g)
    for i in range(n):
        x,y,q,z=next(g),next(g),next(g),next(g);L.append((x*W,H*(.2+.78*y),r0+(r1-r0)*q*q,.10+(a-.10)*z,i%3))
    return L
def bake(b,o):
    sp=S[b,o];P,k=tosrc(o);A=img(b,o);H,W=A.shape[:2]
    gl=np.zeros((H,W),np.uint8)
    for n in('scale','sheet'):
        x0,y0,x1,y1=P[n];r=int(16/k);q=np.zeros_like(gl);cv2.rectangle(q,(x0+r,y0),(x1-r,y1),255,-1);cv2.rectangle(q,(x0,y0+r),(x1,y1-r),255,-1)
        for cx in(x0+r,x1-r):
            for cy in(y0+r,y1-r):cv2.circle(q,(cx,cy),r,255,-1)
        gl=np.maximum(gl,q)
    out=[]
    for mode,polys,kw,sh in sp['cuts']:
        x,y,c=cut(b,o,polys,mode,**kw);h,w=c.shape[:2];al=c[...,3]
        dx,dy=sp['luz'];s=cv2.warpAffine(al,np.float32([[1,0,dx],[0,1,dy]]),(w,h));s=cv2.GaussianBlur(s,(0,0),1.6/k)*sh*1.25
        s*=cv2.GaussianBlur(gl[y:y+h,x:x+w],(0,0),1.5)/255.
        oa=al+s*(1-al);rgb=c[...,:3]*(al/np.maximum(oa,1e-6))[...,None]
        ys,xs=np.where(oa>.012);p0,p1,q0,q1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
        ay,ax=np.where(al*(gl[y:y+h,x:x+w]>0)>.3)
        out.append((x+p0,y+q0,np.dstack([rgb,oa])[q0:q1,p0:p1],(al*(gl[y:y+h,x:x+w]>0)>.3).sum()/ (gl>0).sum()))
    return out,gl
def atlas(b,o):
    cs,gl=bake(b,o);A=img(b,o);v=o=='v'
    # partículas atrás do vidro: antes do desfoque
    B=A.astype(np.float32).copy();col=np.array([int(PT[b][0][i:i+2],16) for i in(1,3,5)],np.float32);R=random.Random(b+o);k=tosrc(o)[1]
    for _ in range(9):
        m=np.zeros(B.shape[:2],np.float32);cv2.circle(m,(R.randrange(A.shape[1]),int(A.shape[0]*R.uniform(.3,.97))),max(1,round(R.uniform(1,2.4)/k)),1,-1,cv2.LINE_AA);m=cv2.GaussianBlur(m,(0,0),1.2)*R.uniform(.25,.5);B=B*(1-m[...,None])+col*m[...,None]
    s=(15.6 if v else 26.6)*.4
    B=cv2.GaussianBlur(B,(0,0),s);bw,bh=(400,600) if v else (600,400)
    B=cv2.resize(B,(bw,bh),interpolation=cv2.INTER_AREA)
    T=np.zeros((600,600,4),np.uint8);T[:bh,:bw,:3]=np.clip(B,0,255);T[:bh,:bw,3]=255
    # recortes na faixa livre, 200 px, com 3 px de folga
    G=[];mw,mh=(197,600) if v else (600,197);X=Y=0;row=0
    for i in sorted(range(len(cs)),key=lambda i:-cs[i][2].shape[1 if not v else 0]):
        x,y,c,f=cs[i];h,w=c.shape[:2]
        if v:
            if X+w>mw: X=0;Y+=row+3;row=0
            assert w<=mw and Y+h<=mh,('não cabe',b,o,i,w,h,Y);px,py=X+403,Y;X+=w+3;row=max(row,h)
        else:
            if X+w>mw: X=0;Y+=row+3;row=0
            assert h<=mh-Y,('não cabe',b,o,i,w,h);px,py=X,Y+403;X+=w+3;row=max(row,h)
        T[py:py+h,px:px+w]=np.clip(c*255+.5,0,255).astype(np.uint8);G.append([int(x),int(y),w,h,px,py])
    # onde é transparente, a cor por baixo é a do próprio vidro: sem transparência, o recorte some em vez de virar um bloco preto
    f=bw/A.shape[1]
    for x,y,w,h,px,py in G:
        c=T[py:py+h,px:px+w];u=cv2.warpAffine(np.asarray(B,np.float32),np.float32([[f,0,x*f],[0,f,y*f]]),(w,h),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)*.95+13;z=c[...,3]==0;c[z,:3]=np.clip(u,0,255)[z]
    return T,G,sum(c[3] for c in cs)
if __name__=='__main__':
    import json;os_=__import__('os');os_.makedirs('at',exist_ok=True);J={}
    for b,o in (S if len(sys.argv)<2 else [tuple(a.split(':')) for a in sys.argv[1:]]):
        T,G,f=atlas(b,o);Image.fromarray(T,'RGBA').save(f'at/{b}{o}.png');J=json.load(open('at/g.json')) if os_.path.exists('at/g.json') else {};J[b+o]=G;json.dump(J,open('at/g.json','w'))
        print(b,o,os_.path.getsize(f'at/{b}{o}.png')//1024,'KB cobre',f'{f*100:.1f}%',G)
