import sys,subprocess,os,json;sys.path[:0]=['/home/claude/fg','/home/claude/fg/w6']
from cut3 import *
from spec3 import S3
from spec_poeira import PO
W,H,D=373,640,2.625;w,h=979,1680
FT=lambda s,wg='SemiBold':(lambda f:(f.set_variation_by_name(wg),f)[1])(ImageFont.truetype('/home/claude/animal-do-dia/fontes/figtree/Figtree[wght].ttf',s))
def shot(js,i,out,ww=W,hh=H):subprocess.run(['node','faz.mjs',js,out,str(i),str(ww),str(hh),str(D)],check=True);return Image.open(out).convert('RGB').crop((0,0,round(ww*D),round(hh*D)))
def fore(key,bg=None,outline=True,sz=None):
    b,o=key[:-1],key[-1];ww,hh=sz or (W,H);P,k,ox,oy=geo3(ww,hh);A=img(b,o);HH,WW=A.shape[:2];C=np.zeros((HH,WW,3),np.float32)
    C[:]=(214,40,150) if bg is None else 0
    if bg is not None:C=A.astype(np.float32).copy()
    else:
        for c in S3[key]['cuts']:F=element(b,o,c);a=F[...,3:];C=C*(1-a)+F[...,:3]*255*a
    M_=np.float32([[k*D,0,ox*D],[0,k*D,oy*D]]);I=cv2.warpAffine(np.clip(C,0,255).astype(np.uint8),M_,(round(ww*D),round(hh*D)),flags=cv2.INTER_CUBIC);I=Image.fromarray(I)
    L=Image.new('RGBA',I.size);d=ImageDraw.Draw(L)
    for n,(x,y,q,r) in P.items():d.rounded_rectangle((x*D,y*D,(x+q)*D,(y+r)*D),16*D,outline=(255,255,255,230 if bg is None else 120),width=3,fill=(255,255,255,36) if bg is None else None)
    I.paste(L,mask=L);return I
CEN=[('2v','Selva',28,'Sucuri-verde',[(700,480,280,210),(640,1380,339,260),(850,760,129,160)]),('3Bv','Cerrado',25,'Tucano-toco',[(0,290,220,240),(0,1330,280,330)]),('5v','Gelo',37,'Coruja-das-neves',[(640,1190,339,230),(640,1430,339,230)]),('9v','Recife',18,'Polvo-das-ilhas',[(760,1000,219,240),(420,1380,559,290)])]
if __name__=='__main__':
    os.system('rm -f img-*')
    for key,t,i,nm,Z in CEN:
        a=shot('velho.js',i,'a.png');n=shot('../out/widget.js',i,'n.png');f=fore(key);g=fore(key,1)
        a.save(f'antes-{t}.png');n.save(f'depois-{t}.png')
        S=Image.new('RGB',(4*w+5*50,110+h+130+760),(26,28,30));d=ImageDraw.Draw(S);T=FT(44)
        for j,(x,l) in enumerate(((a,f'{t} · versão anterior ao checkpoint'),(n,'Proposta B completa'),(f,'Primeiro plano isolado'),(g,'Primeiro plano no cenário, sem painéis'))):S.paste(x,(50+j*(w+50),100));d.text((52+j*(w+50),32),l,font=T,fill=(240,236,226))
        y=100+h+100;x=50;d.text((52,y-64),'Ampliação das sobreposições',font=T,fill=(240,236,226))
        room=2*w+50-(len(Z)-1)*30;tot=sum(z[2]/z[3] for z in Z);hh=min(740,int(room/tot))
        for z in Z:c=n.crop((z[0],z[1],z[0]+z[2],z[1]+z[3])).resize((int(z[2]/z[3]*hh),hh),Image.LANCZOS);S.paste(c,(x,y));x+=c.width+30
        X=50+2*(w+50);d.text((X+2,y-64),'Tipografia: antes',font=T,fill=(240,236,226));d.text((X+w+52,y-64),'Tipografia: depois',font=T,fill=(240,236,226))
        S.paste(a.crop((0,1100,w,1620)).resize((w,520)),(X,y));S.paste(n.crop((0,800,w,1540)),(X+w+50,y))
        S.resize((S.width*3//4,S.height*3//4),Image.LANCZOS).save(f'proposta-b-{t.lower()}.png');print(t)
