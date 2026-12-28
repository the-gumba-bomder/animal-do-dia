from cut import *
from cut import _poly
from geo3 import *
import warnings;warnings.filterwarnings('ignore')
import heapq
def route(C,a,b):
    H,W=C.shape;D=np.full(C.shape,1e18);P={};D[a]=0;q=[(0,a)]
    while q:
        d,u=heapq.heappop(q)
        if u==b:break
        if d>D[u]:continue
        for dy in(-1,0,1):
            for dx in(-1,0,1):
                if dy or dx:
                    v=(u[0]+dy,u[1]+dx)
                    if 0<=v[0]<H and 0<=v[1]<W:
                        n=d+(C[u]+C[v])*.5*(1.414 if dx and dy else 1)
                        if n<D[v]:D[v]=n;P[v]=u;heapq.heappush(q,(n,v))
    o=[b]
    while o[-1]!=a:o.append(P[o[-1]])
    return o[::-1]
def stems(b,o,lines,w=2.2,pad=16,sm=7,plume=None):
    """cada haste segue o próprio risco claro do desenho, da ponta à base, sem interrupção"""
    A=img(b,o);H,W=A.shape[:2];a=np.concatenate([np.array(p,float) for p in lines]);x0=int(max(0,a[:,0].min()-pad));y0=int(max(0,a[:,1].min()-pad));x1=int(min(W,a[:,0].max()+pad));y1=int(min(H,a[:,1].max()+pad))
    I=A[y0:y1,x0:x1].astype(np.float32)/255;L=I@np.float32([.5,.4,.1]);R=cv2.GaussianBlur(L,(0,0),1)-cv2.GaussianBlur(L,(0,0),5);C=np.exp(-R*22)+.12
    cl=np.zeros(L.shape,np.float32);pl=np.zeros(L.shape,np.float32)
    for ln in lines:
        band=np.full(L.shape,30,np.float32);m=np.zeros(L.shape,np.uint8);cv2.polylines(m,[np.int32(np.array(ln)-[x0,y0])],False,255,13);c=np.where(m>0,C,C+30)
        pt=[(min(max(int(p[1]-y0),0),L.shape[0]-1),min(max(int(p[0]-x0),0),L.shape[1]-1)) for p in ln];path=[]
        # só a ponta, a base e um ponto a cada três prendem o caminho; o resto é o risco que decide
        k=[0]+list(range(2,len(pt)-1,3))+[len(pt)-1]
        for i,j in zip(k,k[1:]):path+=route(c,pt[i],pt[j])
        p=np.array(path,np.float32);r_=int(3*sm);g=cv2.getGaussianKernel(2*r_+1,sm).ravel();q=np.stack([np.convolve(np.pad(p[:,i],r_,'reflect',reflect_type='odd'),g,'valid') for i in(0,1)],1)
        n=len(q)
        for i in range(n-1):
            t=min(1,i/18);e=np.zeros_like(cl);
            ya,xa=q[i];yb,xb=q[i+1];r=w*(.55+.45*t);yy0,yy1,xx0,xx1=int(max(0,ya-6)),int(ya+7),int(max(0,xa-6)),int(xa+7);YY,XX=np.mgrid[yy0:min(yy1,L.shape[0]),xx0:min(xx1,L.shape[1])];d=np.hypot(YY-ya,XX-xa);cl[yy0:yy1,xx0:xx1]=np.maximum(cl[yy0:yy1,xx0:xx1],np.clip(r+.5-d,0,1))
        if plume:  # a espiga é mais larga que a haste: entram os fios claros em volta dela
            m=np.zeros(L.shape,np.uint8);cv2.polylines(m,[np.int32(q[:plume[0],::-1])],False,255,int(2*plume[1]));pl=np.maximum(pl,cv2.GaussianBlur(m,(0,0),1.2)/255.)
    ridge=np.clip((R+.02)/.07,0,1);core=cv2.erode(cl,np.ones((3,3)));al=np.maximum(cl*np.maximum(ridge,.62),pl*np.clip((R-.004)/.05,0,1));al=cv2.GaussianBlur(al,(0,0),.45)
    return x0,y0,np.dstack([I.astype(np.float64),np.clip(al,0,1)])
def tufo(b,o,polys,base,lo=.0,hi=.05,sg=5):
    """touceira: todos os fios claros do próprio desenho que chegam até a base; fio que não chega é descartado"""
    A=img(b,o);H,W=A.shape[:2];I=A.astype(np.float32)/255;L=I@np.float32([.55,.4,.05]);R=cv2.GaussianBlur(L,(0,0),.8)-cv2.GaussianBlur(L,(0,0),sg);m=np.zeros((H,W),np.uint8)
    for p in polys:cv2.fillPoly(m,[np.int32(p)],255,cv2.LINE_AA)
    al=np.clip((R-lo)/(hi-lo),0,1)*(cv2.GaussianBlur(m,(0,0),1.2)/255.)
    q=(al>.3).astype(np.uint8);_,lab,st,_=cv2.connectedComponentsWithStats(q,connectivity=8);ids=set(np.unique(lab[base[1]:, base[0]:base[2]]))-{0};keep=np.isin(lab,list(ids)).astype(np.float32);al*=np.clip(cv2.GaussianBlur(cv2.dilate(keep,np.ones((3,3))),(0,0),.7)*1.3,0,1)
    return 0,0,np.dstack([I.astype(np.float64),al])
def panels(o,sz=None):
    P,k=tosrc3(o,sz);W,H=(1024,1536) if o=='v' else (1536,1024);r=int(16/k);M={}
    for n,(x0,y0,x1,y1) in P.items():
        q=np.zeros((H,W),np.uint8);cv2.rectangle(q,(x0+r,y0),(x1-r,y1),255,-1);cv2.rectangle(q,(x0,y0+r),(x1,y1-r),255,-1)
        for cx in(x0+r,x1-r):
            for cy in(y0+r,y1-r):cv2.circle(q,(cx,cy),r,255,-1)
        M[n]=q
    return P,k,M
def element(b,o,c):
    n,mode,tr,kw,root,sh,z,ph=c;kw=dict(kw);rim=kw.pop('rim',0)
    x,y,E=stems(b,o,tr,**kw) if mode=='stems' else tufo(b,o,tr,**kw) if mode=='tufo' else cut(b,o,tr,mode,**kw)
    H,W=img(b,o).shape[:2];h,w=E.shape[:2];F=np.zeros((H,W,4),np.float32);F[y:y+h,x:x+w]=E
    if mode not in('stems','tufo'):
        # nada além de 1 ponto do traçado: tira a penugem do fundo escuro
        lim=_poly((H,W),tr,0,0);lim=cv2.GaussianBlur(cv2.dilate(lim,np.ones((3,3),np.uint8)),(0,0),.9)/255.;F[...,3]*=np.clip(lim*1.25-.1,0,1)
        if rim:  # a geada clara em volta dos ramos
            e=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*rim+1,)*2);d=cv2.GaussianBlur(cv2.dilate((F[...,3]>.45).astype(np.float32),e),(0,0),.9);n_=F[...,3]<d;F[...,3]=np.maximum(F[...,3],d);F[...,:3][n_]=img(b,o)[n_]/255.
    if mode not in('stems','tufo'):  # só o que está ligado ao corpo do elemento; migalhas soltas saem
        q=(F[...,3]>.25).astype(np.uint8);q=cv2.dilate(q,np.ones((5,5),np.uint8));cnt,lab,st,_=cv2.connectedComponentsWithStats(q)
        if cnt>1:
            big=st[1:,4].max();keep=np.isin(lab,[i for i in range(1,cnt) if st[i,4]>.12*big]);F[...,3]*=cv2.GaussianBlur(keep.astype(np.float32),(0,0),1)
    return F
def check(F,M,c,P,k):
    """continuidade: cada pedaço que está dentro do painel sai pela borda dele; a raiz fica fora"""
    m=M['photo' if c[7] else 'panel']>0;rx,ry=c[4];ok=not m[min(ry,m.shape[0]-1),min(rx,m.shape[1]-1)];q=((F[...,3]>.35)&m).astype(np.uint8);cnt,lab,st,_=cv2.connectedComponentsWithStats(cv2.dilate(q,np.ones((3,3),np.uint8)));edge=cv2.dilate((~m).astype(np.uint8),np.ones((9,9),np.uint8))>0;loose=[int(st[i,4]) for i in range(1,cnt) if not (edge&(lab==i)).any()]
    x0,y0,x1,y1=P['photo' if c[7] else 'panel'];Y,X=np.where(q);dep=np.minimum(np.minimum(X-x0,x1-X),np.minimum(Y-y0,y1-Y)).max()*k if len(X) else 0
    return ok,loose,dep,(X.max()-X.min())*k if len(X) else 0,(Y.max()-Y.min())*k if len(X) else 0
if __name__=='__main__':
    import sys
    from spec3 import S3
    for key in (sys.argv[1:] or S3):
        b,o=key[:-1],key[-1];sz=(374,204) if o=='h' else None;P,k,M=panels(o,sz);A=img(b,o).astype(np.float32);bl=cv2.GaussianBlur(A,(0,0),4.87);g=M['panel'][...,None]/255.;V=A*(1-g)+(bl*.95+13)*g;V[M['photo']>0]=(120,120,120);I=np.zeros_like(A);I[:]=(214,40,150)
        for c in S3[key]['cuts']:
            F=element(b,o,c);print(key,c[0],'raiz fora %s, soltos %s, avança %.0f dp, %.0f x %.0f dp dentro'%check(F,M,c,P,k));a=F[...,3:];V=V*(1-a)+F[...,:3]*255*a;I=I*(1-a)+F[...,:3]*255*a
        Image.fromarray(np.hstack([V,I]).clip(0,255).astype(np.uint8)).save(f'e-{key}.png')
