# Silhuetas: parte do contorno completo, guarda os pontos que mais importam e a curva passa por todos eles.
import json,numpy as np,cv2,sys,re
sys.path.insert(0,'..')
J=json.load(open('../paths.json'));S=J['S']
def raw(d):return [tuple(map(float,q.split(' '))) for q in d[1:-1].split('L')]
def dedupe(P):return [p for i,p in enumerate(P) if p!=P[(i+1)%len(P)]]
def slim(P,n):
    P=list(P);ar=lambda i:abs((P[i][0]-P[i-1][0])*(P[(i+1)%len(P)][1]-P[i-1][1])-(P[(i+1)%len(P)][0]-P[i-1][0])*(P[i][1]-P[i-1][1]))/2
    A=[ar(i) for i in range(len(P))]
    while len(P)>n:
        k=min(range(len(P)),key=A.__getitem__);P.pop(k);A.pop(k);m=len(P)
        for j in(k-1,k):A[j%m]=ar(j%m)
    return P
def curve(P,cs=.5):
    n=len(P);P=np.array(P,float);pr=np.roll(P,1,0);nx=np.roll(P,-1,0);p=P-pr;q=nx-P;lp=np.hypot(*p.T)[:,None]+1e-9;lq=np.hypot(*q.T)[:,None]+1e-9;c=(p*q).sum(1)[:,None]/lp/lq
    t=p/lp*lq+q/lq*lp;t/=np.hypot(*t.T)[:,None]+1e-9;t[c[:,0]<cs]=0;a=np.minimum(lq,2*lp)/3;b=np.minimum(lp,2*lq)/3;return P,P+t*a,nx-np.roll(t*b,-1,0),nx
def flat(P,m=8):
    a,b,c,d=curve(P);u=np.linspace(0,1,m,endpoint=False)[None,:,None];a,b,c,d=[z[:,None] for z in(a,b,c,d)];return ((1-u)**3*a+3*(1-u)**2*u*b+3*(1-u)*u*u*c+u**3*d).reshape(-1,2)
def ras(Q,z=3):
    m=np.zeros((1560,1560),np.uint8);cv2.fillPoly(m,[np.round((np.array(Q)*z+30)*8).astype(np.int32)],1,cv2.LINE_8,3);return m
def iou(a,b):return (a&b).sum()/(a|b).sum()
def smooth(P,sg=5,N=500):
    P=np.array(P,float);Q=np.vstack([P,P[:1]]);s=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];t=np.linspace(0,s[-1],N,endpoint=False);X=np.c_[np.interp(t,s,Q[:,0]),np.interp(t,s,Q[:,1])]
    g=np.exp(-.5*(np.arange(-20,21)/sg)**2);g/=g.sum();Y=np.c_[[np.convolve(np.r_[X[-20:,i],X[:,i],X[:20,i]],g,'valid') for i in(0,1)]].T;Y-=Y.min(0);Y*=(P[:,0].max()-P[:,0].min())/Y[:,0].max();return Y
if __name__=='__main__':
    out={};tot=0;rep=[]
    for k,a in S.items():
        if not a['raw']:out[k]=dict(cm=a['cm'],w=a['w'],h=a['h'],path=a['old']);continue
        R=dedupe(raw(a['raw']))
        if k=='sucuri':R=[tuple(map(float,p)) for p in smooth(R,6)];a['h']=int(np.ceil(max(p[1] for p in R)))
        m=ras(R);best=None
        full=iou(m,ras(flat(R)))
        for n in((68,) if k=='sucuri' else (56,64,72,80,92,105,120,135,150,170,190)):
            P=slim(R,n) if len(R)>n else R;v=iou(m,ras(flat(P)));best=(v,len(P),P) if best is None or v>best[0]+.002 else best
            if v>=min(.969,full-.009) or len(P)==len(R):break
        v,n,P=best;old=iou(m,ras([tuple(map(float,q.split(' '))) for q in a['old'][1:-1].split('L')]));rep.append((round(v,3),round(old,3),n,len(R),k));tot+=n;out[k]=dict(cm=a['cm'],w=a['w'],h=a['h'],pts=[[int(round(x)),int(round(y))] for x,y in P])
    json.dump(out,open('sil.json','w'));rep.sort();print(tot,'pontos');print(rep[:14]);print('menor',rep[0],'mediana',rep[len(rep)//2])
