# Imagem de camadas da proposta B: a cópia desfocada do cenário (200x300 ou 300x200) e, na faixa livre, os elementos inteiros com sombra de contato.
from cut3 import *
from spec3 import S3
from spec import PT
import rectpack,json,os,random,sys
ALL=['1','2','3','4','5','6','7','8','9','10','3B']
SZ=dict(v=None,h=(374,204))
def build(b,o):
    key=b+o;sp=S3.get(key,dict(luz=(-4,5),cuts=[]));P,k,M=panels(o,SZ[o]);A=img(b,o);H,W=A.shape[:2];B=A.astype(np.float32).copy();out=[]
    allm=np.zeros((H,W),np.uint8)
    for c in sp['cuts']:
        F=element(b,o,c);r=check(F,M,c,P,k);assert r[0] and not r[1],(key,c[0],r[:2]);g=M['photo' if c[7] else 'panel'];al=F[...,3]
        allm=np.maximum(allm,((al>.08)&(cv2.dilate(M['panel'],np.ones((41,41),np.uint8))>0)).astype(np.uint8)*255*(1-c[7]))
        # recorte até 34 pontos além do vidro; fora dele o cenário nítido já é o mesmo desenho
        nr=cv2.GaussianBlur((cv2.dilate(g,np.ones((69,69),np.uint8))>0).astype(np.float32),(0,0),3);al=al*nr
        dx,dy=sp['luz'];z=c[6];s=cv2.warpAffine(al,np.float32([[1,0,dx*z],[0,1,dy*z]]),(W,H));s=cv2.GaussianBlur(s,(0,0),1.3*z/.4167)*c[5]*1.25;s*=cv2.GaussianBlur(g,(0,0),1.2)/255.
        oa=al+s*(1-al);rgb=F[...,:3]*(al/np.maximum(oa,1e-6))[...,None];ys,xs=np.where(oa>.012);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
        out.append((int(x0),int(y0),np.dstack([rgb,oa])[y0:y1,x0:x1],c,r))
    # o cenário atrás do recorte é refeito antes do desfoque: sem silhueta borrada duplicada
    if allm.any():
        m=cv2.dilate(allm,np.ones((7,7),np.uint8));z=.5;sm=cv2.inpaint(cv2.resize(A,None,fx=z,fy=z,interpolation=3),(cv2.resize(m,None,fx=z,fy=z,interpolation=1)>0).astype(np.uint8),5,cv2.INPAINT_TELEA);sm=cv2.resize(sm,(W,H),interpolation=1).astype(np.float32);q=cv2.GaussianBlur(m,(0,0),2)[...,None]/255.;B=B*(1-q)+sm*q
    # algumas partículas atrás do vidro
    t=PT[b];col=np.array([int(t[0][i:i+2],16) for i in(1,3,5)],np.float32);R=random.Random(b+o+'3');x0,y0,x1,y1=P['panel']
    for i in range(5):
        m=np.zeros((H,W),np.float32);cv2.circle(m,(R.randint(x0+20,x1-20),R.randint(y0+15,y1-15)),round(R.uniform(1.6,3)/k),1,-1,cv2.LINE_AA);B=B*(1-m[...,None]*(q:=R.uniform(.28,.45)))+col*m[...,None]*q
    bw,bh=(200,300) if o=='v' else (300,200)
    # desfoque total igual ao da versão refinada (4,87 pontos): desconta o que a redução e a ampliação já desfocam
    B=cv2.GaussianBlur(B,(0,0),4.14);B=cv2.resize(B,(bw,bh),interpolation=cv2.INTER_AREA)
    T=np.zeros((600,600,4),np.uint8);T[:bh,:bw,:3]=np.clip(B,0,255);T[:bh,:bw,3]=255
    for bins,org in (([(600-bw-3,bh),(600,600-bh-3)],[(bw+3,0),(0,bh+3)]),([(600-bw-3,600),(bw,600-bh-3)],[(bw+3,0),(0,bh+3)])):
        pk=rectpack.newPacker(rotation=False,mode=rectpack.PackingMode.Offline,bin_algo=rectpack.PackingBin.BFF)
        for i,bn in enumerate(bins):pk.add_bin(*bn,bid=i)
        for i,c in enumerate(out):pk.add_rect(c[2].shape[1]+3,c[2].shape[0]+3,i)
        pk.pack()
        if sum(len(ab) for ab in pk)==len(out):break
    RR={r.rid:(ab.bid,r.x,r.y,r.width,r.height,0) for ab in pk for r in ab};assert len(RR)==len(out),('não coube',key,[c[2].shape for c in out]);G=[];f=bw/W
    for i,(x,y,c,sc,r) in enumerate(out):
        bi,px,py,w,h,_=RR[i];px+=org[bi][0];py+=org[bi][1];w-=3;h-=3;u8=np.clip(c*255+.5,0,255).astype(np.uint8)
        u=cv2.warpAffine(B,np.float32([[f,0,x*f],[0,f,y*f]]),(w,h),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)*.95+13;z=u8[...,3]==0;u8[z,:3]=np.clip(u,0,255)[z];T[py:py+h,px:px+w]=u8
        G.append([x,y,w,h,int(px),int(py),sc[4][0],sc[4][1],sc[7]]);print(key,'·',sc[0],'· avança %.0f dp · dentro %.0f x %.0f dp'%r[2:])
    return T,G
if __name__=='__main__':
    D=sys.argv[1];os.makedirs(D,exist_ok=True);J={}
    for b in ALL:
        for o in 'vh':
            T,G=build(b,o);n='bioma-'+('03b' if b=='3B' else b.zfill(2))+'-'+o+'.png';Image.fromarray(T,'RGBA').save(f'{D}/{n}');J[b+o]=G
    json.dump(J,open('w6/g.json','w'));print(sum(os.path.getsize(f'{D}/{f}') for f in os.listdir(D))//1024,'KB no total')
