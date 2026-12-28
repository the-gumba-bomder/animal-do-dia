from sim import *
import atlas,atlas2,io,cairosvg,subprocess
from spec import PT
from spec2 import S2,PT2
J=json.load(open('paths.json'));SIL=J['S'];BI={b[1]:b for b in J['B']}
# sucuri: alisa o contorno inteiro e devolve à mesma largura
def smooth(P,sg=5,N=500):
    P=np.array(P,float);Q=np.vstack([P,P[:1]]);s=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];t=np.linspace(0,s[-1],N,endpoint=False);X=np.c_[np.interp(t,s,Q[:,0]),np.interp(t,s,Q[:,1])]
    g=np.exp(-.5*(np.arange(-20,21)/sg)**2);g/=g.sum();Y=np.c_[[np.convolve(np.r_[X[-20:,i],X[:,i],X[:20,i]],g,'valid') for i in(0,1)]].T;Y-=Y.min(0);Y*=(P[:,0].max()-P[:,0].min())/Y[:,0].max();return [[round(a),round(b)] for a,b in Y]
sm=smooth(SIL['sucuri']['pts']);js=open('paths.js').read().split('const S={}')[0]+f"const p=slim({json.dumps(sm)},84);console.log(JSON.stringify([curve(p),p.length,Math.max(...p.map(q=>q[1]))]))"
SIL['sucuri']['neu'],n,hh=json.loads(subprocess.check_output(['node','-e',js]));SIL['sucuri']['hn']=hh;print('sucuri',n,'pontos, altura',SIL['sucuri']['h'],'->',hh)
CORES={'2':('#CFE0D2','#06190F','#F2B95C'),'3B':('#F6E1C6','#2E1007','#FFE2A0'),'5':('#EDF5FA','#04162C','#FFE2A0'),'9':('#E6F7F3','#04263A','#FFE2A0')}
hexc=lambda h:tuple(int(h[i:i+2],16) for i in(1,3,5))
W,H=373,640;w,h=round(W*D),round(H*D);INK=(244,235,221)
YY,XX=np.mgrid[0:h,0:w].astype(np.float32)
def svg(body,W_=w,H_=h):
    return np.asarray(Image.open(io.BytesIO(cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W_}" height="{H_}" viewBox="0 0 {W_/D} {H_/D}">{body}</svg>'.encode()))).convert('RGBA'),np.float32)
def put(a,L): al=L[...,3:]/255;a[:]=a*(1-al)+L[...,:3]*al
def wrapt(t,z,wg,room):
    f=font(round(z*D),wg);L=[];c=''
    for x in t.split(' '):
        n=(c+' '+x).strip()
        if f.getlength(n)<=room*D:c=n
        else:L.append(c);c=x
    return L+[c]
def dustmap(pa,col):
    out=np.zeros((h,w),np.float32)
    for x,y,r,al,z in pa:
        R=r*D*(1.8 if z==0 else 1.15);x0,x1,y0,y1=[int(v) for v in(max(0,x*D-R-2),min(w,x*D+R+3),max(0,y*D-R-2),min(h,y*D+R+3))];d=np.hypot(XX[y0:y1,x0:x1]-x*D,YY[y0:y1,x0:x1]-y*D)/R;core=(0,.25,.6)[z];m=np.clip((1-d)/(1-core),0,1)*al;out[y0:y1,x0:x1]=1-(1-out[y0:y1,x0:x1])*(1-m)
    return out
def full(b,name,photo,new,iso=False):
    B=BI[name];ratio=B[6];key,dim,what=B[7:10];SOFT,DEEP,GOLD=map(hexc,CORES[b]);P,k,ox,oy=geo(W,H);S=src(b,'v')
    if new:T=np.asarray(Image.open(f'at2/{b}v.png'),np.float32);G=json.load(open('at2/g.json'))[b];bl=T[:510,:340,:3];pa=atlas2.parts2(b,W,H);col=hexc(PT2[b][0])
    else:T=np.asarray(Image.open(f'at/{b}v.png'),np.float32);G=[g+[0] for g in json.load(open('at/g.json'))[b+'v']];bl=T[:600,:400,:3];pa=parts(b,'v',W,H);col=hexc(PT[b][0])
    px,py,pw,phh=P['photo'];fw,fh=round(min(pw,phh*ratio)),round(min(phh,pw/ratio));FB=(px+(pw-fw)/2,py+(phh-fh)/2,fw,fh)
    def sprite(a,g):
        sp=T[g[5]:g[5]+g[3],g[4]:g[4]+g[2]].copy();sp[...,:3]*=sp[...,3:]/255;L=place(sp,ox+g[0]*k,oy+g[1]*k,g[2]*k,g[3]*k,w,h);a[:]=a*(1-L[...,3:]/255)+L[...,:3]
    dm=dustmap(pa,col)
    if iso:
        a=np.zeros((h,w,3),np.float32);a[:]=(214,40,150)
        for n,q in (('scale',P['scale']),('sheet',P['sheet']),('photo',FB)): m=rr(q,w,h);over(a,(240,110,195) if n!='photo' else (250,170,215),m)
        for g in G:sprite(a,g)
        over(a,col,np.clip(dm,0,1));return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
    a=cv2.resize(np.asarray(S,np.float32),None,fx=k*D,fy=k*D,interpolation=1);X,Y=round(-ox*D),round(-oy*D);a=a[Y:Y+h,X:X+w].copy()
    BL=place(bl,ox,oy,S.width*k,S.height*k,w,h)
    for n in('scale','sheet'):
        m=rr(P[n],w,h);x,y,qw,qh=P[n];over(a,(0,0,0),cv2.GaussianBlur(np.roll(m,int(3*D),0),(0,0),5*D)*.2*(1-m));t=np.clip((np.arange(h)/D-y)/qh,0,1);wa=np.interp(t,[0,.4,1],[.1,.05,.05])[:,None,None];over(a,BL*(1-wa)+255*wa,m)
        im=Image.new('L',(w,h));ImageDraw.Draw(im).rounded_rectangle([x*D,y*D,(x+qw)*D,(y+qh)*D],16*D,outline=255,width=round(D));over(a,(255,255,255),(np.asarray(im,np.float32)/255*np.interp(t,[0,.2,.85,1],[.22,.12,.07,.12])[:,None]).astype(np.float32))
    for g in G:
        if not g[6]:sprite(a,g)
    over(a,col,dm)
    # véu e título
    v=np.interp(np.arange(h)/D/96,[0,.5,1],[.5,.32,0])*(np.arange(h)/D<96);over(a,DEEP,np.repeat(v[:,None],w,1).astype(np.float32))
    R=341;sz=min(37.51,(R-2)/J['tw']*200);z=sz/200;put(a,svg(f'<g transform="translate(16,16) scale({z})" fill="#F4EBDD">'+''.join(f'<path transform="translate({x},0)" d="{d}"/>' for x,d in J['T'])+'</g>'))
    # foto
    ph=np.asarray(Image.open(photo).convert('RGB'),np.float32);hh=round(ph.shape[1]/ratio);ph=ph[:hh-1,:757];L=place(ph,*FB,w,h);m=rr(FB,w,h);over(a,L,m)
    im=Image.new('L',(w,h));ImageDraw.Draw(im).rounded_rectangle([FB[0]*D,FB[1]*D,(FB[0]+fw)*D,(FB[1]+fh)*D],16*D,outline=255,width=round(1.5*D));over(a,(233,217,196),np.asarray(im,np.float32)/255*.34)
    for g in G:
        if g[6]:sprite(a,g)
    bs=min(max(20,min(30,fh*.24)),fw-12,fh-11);cx,cy=FB[0]+fw-5-bs/2,FB[1]+fh-5-bs/2;q=bs*.11
    put(a,svg(f'<circle cx="{cx}" cy="{cy}" r="{bs/2}" fill="rgb{DEEP}"/><circle cx="{cx}" cy="{cy}" r="{bs/2-.5}" fill="none" stroke="#E9D9C4" stroke-opacity=".34"/><path d="M{cx-q} {cy-2*q}L{cx+q} {cy}L{cx-q} {cy+2*q}" fill="none" stroke="#F4EBDD" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'))
    # escala
    x,y,qw,qh=P['scale'];cw,ch=qw-16,qh-12-17-3;s=SIL[key];big=s['cm']*500>70;r=SIL['pessoa' if big else 'mao'];v='neu' if new else 'old';sh=s.get('hn',s['h']) if new else s['h'];sp=min(14,cw*.1);kk=min((cw-sp)/(r['cm']*r['w']+s['cm']*s['w']),ch/max(r['cm']*r['h'],s['cm']*sh));l=(cw-sp-kk*(r['cm']*r['w']+s['cm']*s['w']))/2
    body=''
    for lo,op in((1,1),(0,0)):
        for o_,X0,c,hx in((r,l,SOFT,r['h']),(s,l+r['cm']*r['w']*kk+sp,GOLD,sh)):
            body+=f'<g transform="translate({x+8+X0+lo*.6},{y+6+ch-hx*o_["cm"]*kk+lo}) scale({o_["cm"]*kk})" '+(f'fill="#000" fill-opacity=".35"' if lo else f'fill="rgb{c}"')+f'><path d="{o_[v]}"/></g>'
    put(a,svg(body));TX=[]
    base=y+6+ch+3;tl='Pessoa: 1,70 m' if big else 'Mão: 18 cm';d2=dim+' '+what;TX+=[(tl,x+8,base,13,400,SOFT),(d2,x+8+cw-font(round(13*D),600).getlength(d2)/D,base,13,600,GOLD)]
    x,y,qw,qh=P['sheet'];x+=14;yy=y+10;room=313
    TX.append((name,x,yy+1,24,700,INK));yy+=31;TX.append((B[2],x,yy,13,400,SOFT));yy+=15.5+4
    for t in wrapt(B[3],15,400,room):TX.append((t,x,yy+1,15,400,INK));yy+=19.5
    yy+=8;pair=room>len(B[4])*7.4+80;TX.append(('Onde vive',x,yy,13,400,SOFT))
    if pair:TX.append((B[4],x+font(round(13*D),400).getlength('Onde vive')/D+8,yy,13,600,INK))
    else:TX.append((B[4],x,yy+15.5,13,600,INK))
    i=Image.fromarray(np.clip(a,0,255).astype(np.uint8));sd=Image.new('L',i.size);d=ImageDraw.Draw(sd);d1=ImageDraw.Draw(i)
    for t,X0,Y0,z,wg,c in TX:d.text((X0*D,Y0*D+D),t,font=font(round(z*D),wg),fill=217)
    i.paste((0,0,0),mask=Image.fromarray(cv2.GaussianBlur(np.asarray(sd),(0,0),4*D/2)))
    for t,X0,Y0,z,wg,c in TX:d1.text((X0*D,Y0*D),t,font=font(round(z*D),wg),fill=c)
    # cantos do widget
    m=rr((0,0,W,H),w,h);r_=28;mm=Image.new('L',(w,h));ImageDraw.Draw(mm).rounded_rectangle([0,0,w-1,h-1],r_*D,fill=255);o=Image.new('RGB',i.size,(28,30,32));o.paste(i,mask=mm);return o
import glob
F=lambda n:glob.glob(f'/tmp/claude-tool-results/*/*{n}*')[0]
C=[('2','Sucuri-verde',F('1963949'),'Selva'),('3B','Tucano-toco',F('1965237'),'Cerrado'),('5','Coruja-das-neves',F('1966382'),'Gelo'),('9','Polvo-das-ilhas',F('1967561'),'Recife')]
if __name__=='__main__':
    f=font(40,600);fs=font(28,400)
    for b,n,p,t in C:
        A=full(b,n,p,False);N=full(b,n,p,True);I=full(b,n,p,True,iso=True);S=Image.new('RGB',(w*3+160,h+150),(28,30,32));d=ImageDraw.Draw(S)
        for j,(x,l) in enumerate(((A,'Atual'),(N,'Refinada'),(I,'Só o primeiro plano'))):S.paste(x,(40+j*(w+40),110));d.text((44+j*(w+40),40),f'{t}: {l}' if j<2 else l,font=f,fill=(240,235,225))
        S.save(f'comparacao-{t.lower()}.png');N.save(f'n-{b}.png');A.save(f'a-{b}.png')
