from atlas import *
from spec2 import S2,PT2
import rectpack,json,os
BW,BH=340,510
def parts2(b,W,H):
    col,n,r0,r1,a,t,_=PT2[b];g=rng((11 if b=='3B' else int(b))*97+3);L=[]
    for _ in range(5): next(g)
    for i in range(n):
        x,y,q,z=next(g),next(g),next(g),next(g);top=i%5==0;L.append((x*W if not top else W*(.02+.05*x if y<.5 else .93+.05*x),H*((.12+.34*q) if top else (.455+.525*y)),r0+(r1-r0)*q**1.25,.22+(a-.22)*z,i%3))
    return L
def build(b):
    sp=S2[b];P,k=tosrc('v');A=img(b,'v');H,W=A.shape[:2];P=dict(P);P['photo']=sp['photo'];pc=16/k
    gl=np.zeros((H,W),np.uint8);gp=gl.copy()
    for n in('scale','sheet','photo'):
        x0,y0,x1,y1=P[n];r=int(pc);q=np.zeros_like(gl);cv2.rectangle(q,(x0+r,y0),(x1-r,y1),255,-1);cv2.rectangle(q,(x0,y0+r),(x1,y1-r),255,-1)
        for cx in(x0+r,x1-r):
            for cy in(y0+r,y1-r):cv2.circle(q,(cx,cy),r,255,-1)
        if n=='photo':gp=q
        else:gl=np.maximum(gl,q)
    near=cv2.dilate(np.maximum(gl,gp),np.ones((61,61),np.uint8))>0
    out=[]
    for mode,polys,kw,sh,z,ph in sp['cuts']:
        x,y,c=cut(b,'v',polys,mode,**kw);h,w=c.shape[:2];al=c[...,3]*cv2.GaussianBlur(near[y:y+h,x:x+w].astype(np.float32),(0,0),3)
        dx,dy=sp['luz'];s=cv2.warpAffine(al,np.float32([[1,0,dx*z],[0,1,dy*z]]),(w,h));s=cv2.GaussianBlur(s,(0,0),1.15*z/k)*sh*1.25
        s*=cv2.GaussianBlur((gp if ph else gl)[y:y+h,x:x+w],(0,0),1.5)/255.
        oa=al+s*(1-al);rgb=c[...,:3]*(al/np.maximum(oa,1e-6))[...,None];ys,xs=np.where(oa>.012);p0,p1,q0,q1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
        t=(gp if ph else gl)[y:y+h,x:x+w]>0;m=(al>.35)&t;cx=np.where(m.any(0))[0]
        dep=0
        if m.any():
            X=x+np.where(m)[1];Y=y+np.where(m)[0];B_=[P['photo']] if ph else [P['scale'],P['sheet']]
            dep=max(np.min([X[(X>=a)&(X<=c_)&(Y>=b_)&(Y<=d)]-a if 0 else np.minimum(np.minimum(X-a,c_-X),np.minimum(Y-b_,d-Y)) for a,b_,c_,d in [B0]],axis=0)[(X>=B0[0])&(X<=B0[2])&(Y>=B0[1])&(Y<=B0[3])].max(initial=0) for B0 in B_)
        out.append((x+p0,y+q0,np.dstack([rgb,oa])[q0:q1,p0:p1],ph,dep*k,m.sum()/((gp if ph else gl)>0).sum()))
    B=A.astype(np.float32).copy();col=np.array([int(PT2[b][0][i:i+2],16) for i in(1,3,5)],np.float32);R=random.Random(b+'v2')
    for i in range(PT2[b][6]):
        x0,y0,x1,y1=P['scale'] if i%3==0 else P['sheet'];m=np.zeros(B.shape[:2],np.float32);cv2.circle(m,(R.randint(x0+20,x1-20),R.randint(y0+15,y1-15)),round(R.uniform(1.6,3)/k),1,-1,cv2.LINE_AA);B=B*(1-m[...,None]*(q:=R.uniform(.3,.5)))+col*m[...,None]*q
    B=cv2.GaussianBlur(B,(0,0),15.6*.4*.78);B=cv2.resize(B,(BW,BH),interpolation=cv2.INTER_AREA)
    T=np.zeros((600,600,4),np.uint8);T[:BH,:BW,:3]=np.clip(B,0,255);T[:BH,:BW,3]=255
    pk=rectpack.newPacker(rotation=False,sort_algo=rectpack.SORT_AREA,pack_algo=rectpack.MaxRectsBssf);pk.add_bin(600-BW-3,600)
    for i,c in enumerate(out):pk.add_rect(c[2].shape[1]+3,c[2].shape[0]+3,i)
    pk.pack();RR={r[5]:r for r in pk.rect_list()};G=[]
    assert len(RR)==len(out),('não coube',b,[c[2].shape for c in out],RR.keys())
    f=BW/W
    for i,(x,y,c,ph,d,cv) in enumerate(out):
        _,px,py,w,h,_=RR[i];px+=BW+3;w-=3;h-=3;u8=np.clip(c*255+.5,0,255).astype(np.uint8);u=cv2.warpAffine(B,np.float32([[f,0,x*f],[0,f,y*f]]),(w,h),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)*.95+13;z=u8[...,3]==0;u8[z,:3]=np.clip(u,0,255)[z];T[py:py+h,px:px+w]=u8;G.append([int(x),int(y),w,h,px,py,ph])
        print(b,i,'foto' if ph else 'vidro',f'avança {d:.0f} dp ({d/341*100:.1f}%), cobre {cv*100:.1f}%')
    return T,G
if __name__=='__main__':
    os.makedirs('at2',exist_ok=True);J={}
    for b in S2:T,G=build(b);Image.fromarray(T,'RGBA').save(f'at2/{b}v.png');J[b]=G;print(b,os.path.getsize(f'at2/{b}v.png')//1024,'KB')
    json.dump(J,open('at2/g.json','w'))
