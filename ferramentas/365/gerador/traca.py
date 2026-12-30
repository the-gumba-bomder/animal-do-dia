# Das folhas de silhuetas para contornos: maior mancha, sem buracos, poucos pontos. A curva do widget passa por eles.
import cv2,numpy as np,json,sys,math
sys.path.insert(0,'/home/claude/fg/w6');import os;os.chdir('/home/claude/fg/w6')
from sil6 import slim,dedupe,ras,flat,iou
B='/home/claude/lista365/';C=json.load(open(B+'C.json'));S0=json.load(open('sil.json'))
rows={}
for i in range(1,5):
    for l in open(B+f'fatos{i}.txt'):p=l.rstrip('\n').split('|');rows[int(p[0])]=p
k=1527/1920;top=None;out={};rep=[]
def proprio(n):
    if n=='rim':return [(math.cos(t)*(1-.0*t)*250+250+(-90*math.exp(-((t-math.pi/2+math.pi*2)%(math.pi*2)-0)**2*6) if 0 else 0),0) for t in ()] or [(250+250*math.cos(t),190+190*math.sin(t)-170*math.exp(-((t-math.pi/2)/.32)**2)) for t in np.linspace(0,2*math.pi,61)[:-1]]
    if n=='bolha':return [(170+170*math.sin(t)*(1-.25*math.cos(t)) ,250-250*math.cos(t)) for t in np.linspace(0,2*math.pi,41)[:-1]]
    if n=='nove':
        P=[]
        for j in range(9):
            a=2*math.pi*j/9-math.pi/2;w=math.pi/9
            for da,r in((-w,58),(-.10,120),(-.045,215),(0,250),(.045,215),(.10,120)):P.append((250+r*math.cos(a+da),250+r*math.sin(a+da)))
        return P
    if n=='cordao':
        t=np.linspace(0,1,34);x=500*t;y=40+26*np.sin(t*9)*(.4+.6*t);w=3.2+1.2*np.sin(t*60)
        return list(zip(x,y-w))+list(zip(x[::-1],(y+w)[::-1]))
def pts(m):
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8));c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);c=max(c,key=cv2.contourArea)[:,0,:].astype(float)
    x0,y0=c.min(0);x1,y1=c.max(0);f=500/max(x1-x0,y1-y0);P=(c-[x0,y0])*f
    n=len(P);g=np.exp(-.5*(np.arange(-6,7)/2.2)**2);g/=g.sum();Q=np.c_[[np.convolve(np.r_[P[-6:,i],P[:,i],P[:6,i]],g,'valid') for i in(0,1)]].T
    return Q
for i,n in enumerate(C):
    s=rows[i][6]
    if s.startswith('own:'):Q=np.array(proprio(s[4:]))
    elif s=='k:vermelho' or i in(240,264):Q=np.array(S0[{240:'polvo',264:'medusa'}.get(i,'vermelho')]['pts'],float)
    else:
        j={76:177,40:142,86:142,143:142,41:106,42:106,64:106,224:230}.get(i,i)
        im=cv2.imread(B+f'folhas/s{j//32}.jpg',0);r,c=divmod(j%32,8);Y0=28.5;x=c*240*k;y=Y0+r*238*k
        cel=im[int(round(y)):int(round(y+238*k)),int(round(x)):int(round(x+240*k))];cel=cv2.resize(cel,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC);m=(cel<128).astype(np.uint8)
        if i in(264,271,251):m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
        if i in(285,293,258,263,267,268):m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((13,13),np.uint8))
        Q=pts(m)
    Q=Q-Q.min(0);Q*=500/Q.max();R=dedupe([tuple(p) for p in Q]);
    if len(R)>900:R=R[::max(1,len(R)//800)]
    if s.startswith('own')or s.startswith('k:v')or i in(240,264):P=R;v=1
    else:
        g=ras(R);best=None
        for q in(48,60,72,86,100,120,140,165):
            P=slim(R,q) if len(R)>q else R;v=iou(g,ras(flat(P)))
            best=(v,P) if best is None or v>best[0]+.002 else best
            if v>=.968:break
        v,P=best
    P=[[int(round(a)),int(round(b))] for a,b in P];w,h=[max(p[t] for p in P) for t in(0,1)]
    ax,cm=rows[i][5][0],float(rows[i][5][1:]);out[i]=[float(f'{cm/(w if ax=="W" else h):.4g}'),w,h,P];rep.append((round(v,3),len(P),n))
json.dump(out,open(B+'sil.json','w'));rep.sort();print(rep[:25]);print('pontos',sum(r[1] for r in rep)/295)
# folha para conferir
from PIL import Image,ImageDraw,ImageFont
W=Image.new('RGB',(1900,20*95),'white');d=ImageDraw.Draw(W);F=ImageFont.load_default(10)
for i in range(295):
    r,c=divmod(i,20)if 0 else divmod(i,20);q=flat(out[i][3])*.16;d.polygon([(c*95+6+a,r*95+12+b) for a,b in q],fill='black');d.text((c*95+2,r*95),f'{i} {C[i][:13]}',fill='red',font=F)
W.crop((0,0,1900,15*95)).save(B+'sil.png')
