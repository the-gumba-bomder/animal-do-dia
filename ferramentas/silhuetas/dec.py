import glob,json,math,cairosvg
from PIL import Image
D='/tmp/claude-tool-results/96de579c-d109-572e-837a-16c134e7a0f7/'
b=''
for n in ('9549230','9555969','9557797','9559108'):
    a=Image.open(glob.glob(D+'*179843'+n+'*')[0]).convert('L')
    b+=''.join('1' if a.getpixel((int((10+i%145*4)*1.25),int((10+i//145*4)*1.25)))<128 else '0' for i in range(145*187))
b=b[:98450]
K='v26 v27 v28 v29 v29b v30 v31 v32 v33 v34 v35 v36 v37 v39 v40 v41 v42 v42b v43 v44 v45 v45b v46 v47 v48 v49 v50 v50b v51 v51b v52 v53 v54 v55 v56 v59 v60 v62 v63 v64 v65 v66 v67 v68 v69 v70'.split()
P={};i=0
for k in K:
    n=int(b[i:i+8],2);i+=8;P[k]=[[int(b[i+18*j:i+18*j+9],2),int(b[i+18*j+9:i+18*j+18],2)] for j in range(n)];i+=18*n
assert i==98450 and P['v26'][:2]==[[61,0],[83,1]] and P['v70'][-1]==[480,1] and P['v48'][3]==[339,12],i
from shapely.geometry import LineString,Point,Polygon,box
from shapely.ops import unary_union
import random
# coral-de-fogo: ramos que se dividem
random.seed(5);S=[]
def ramo(x,y,a,l,w,d):
    x2,y2=x+l*math.sin(a),y-l*math.cos(a);S.append(LineString([(x,y),(x2,y2)]).buffer(w,6))
    if d:
        for s in ((-.42,.36) if d>1 else (-.4,.05,.45)): ramo(x2,y2,a+s+random.uniform(-.1,.1),l*random.uniform(.74,.95),w*.82,d-1)
for a in (-.75,-.05,.7): ramo(250,480,a,120,21,3)
S.append(box(195,470,305,500));f=unary_union(S)
own={'v58':f}
# coral-cérebro: cogumelo largo e irregular
t=[(250+250*math.cos(q)*(1+.012*math.sin(9*q)),215-200*math.sin(q)*(1+.02*math.sin(11*q))) for q in [i*math.pi/24 for i in range(25)]]
own['v57']=Polygon(t+[(14,262),(60,292),(130,310),(160,345),(340,345),(370,310),(440,292),(486,262)])
# bolacha-do-mar: disco com cinco recortes na borda e uma fenda
c=Point(250,250).buffer(250,24)
for q in range(5):
    a=math.radians(90+72*q);p=lambda r:(250+r*math.cos(a),250-r*math.sin(a))
    c=c.difference(LineString([p(172),p(222)]).buffer(17,5)).difference(LineString([p(222),p(270)]).buffer(7,3))
c=c.difference(LineString([(250,330),(250,392)]).buffer(17,5)).difference(LineString([(250,392),(250,520)]).buffer(4,3))
own['v61']=c
# diabo-espinhoso, de lado, cabeça à direita
top=[(0,196),(40,182),(90,176),(130,160),(165,120),(215,88),(275,80),(325,98),(352,118),(368,92),(392,98),(402,122),(425,118),(455,130),(478,150),(486,166)]
bot=[(474,182),(440,192),(405,196),(392,214),(408,240),(430,252),(428,262),(396,262),(368,232),(345,214),(240,216),(222,232),(236,252),(248,258),(244,267),(206,266),(186,232),(176,204),(130,200),(80,200),(30,204)]
sh=[Polygon(top+bot)]
L=LineString(top);n=17
for i in range(n):
    s=L.length*(.09+.86*i/(n-1));p=L.interpolate(s);q=L.interpolate(s+1);dx,dy=q.x-p.x,q.y-p.y;h=(15 if s<150 else 34 if i%2 else 25) if s<430 else 16
    sh.append(Polygon([(p.x-9*dx,p.y-9*dy),(p.x+dy*h-dx*7,p.y-dx*h-dy*7),(p.x+9*dx,p.y+9*dy)]))
for x,y,dx,dy in ((262,216,-4,16),(300,215,-3,16),(205,214,-10,14),(380,238,-14,6),(192,246,-14,5),(60,201,-3,11),(110,200,-3,12)): sh.append(Polygon([(x-8,y-3),(x+dx,y+dy),(x+8,y-3)]))
own['v38']=unary_union(sh)
# estrela-cesto: cinco braços que se dividem várias vezes
random.seed(3);T=[Point(250,250).buffer(58,10)]
def braco(x,y,a,l,w,d):
    x2,y2=x+l*math.cos(a),y+l*math.sin(a);T.append(LineString([(x,y),(x2,y2)]).buffer(w,3))
    if d:
        for u in (-.33,.33): braco(x2,y2,a+u*(1 if d>1 else 1.1)+random.uniform(-.08,.08),l*.8,w*.72,d-1)
for i in range(5): braco(250+45*math.cos(i*1.2566-1.57),250+45*math.sin(i*1.2566-1.57),i*1.2566-1.57,66,13,3)
own['v69']=unary_union(T)
for k,g in own.items():
    g=max(g.geoms,key=lambda x:x.area) if g.geom_type.startswith('Multi') else g
    e=1.2;q=g
    while len(q.exterior.coords)>150: q=g.simplify(e);e*=1.2
    p=list(q.exterior.coords)[:-1];x0=min(a for a,_ in p);y0=min(b for _,b in p);m=max(max(a for a,_ in p)-x0,max(b for _,b in p)-y0)
    P[k]=[[round((a-x0)/m*500),round((b-y0)/m*500)] for a,b in p];print(k,len(P[k]))
json.dump(P,open('novos.json','w'))
c=9;h=''
for i,k in enumerate(sorted(P)):
    h+=f'<g transform="translate({i%c*180+10},{i//c*180+20}) scale(.31)"><path d="M'+'L'.join(f'{a} {b}' for a,b in P[k])+f'Z"/></g><text x="{i%c*180+6}" y="{i//c*180+14}" font-size="14" fill="red">{k}</text>'
cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" width="1620" height="1080"><rect width="1620" height="1080" fill="#fff"/>{h}</svg>'.encode(),write_to='/tmp/sil2.png')
