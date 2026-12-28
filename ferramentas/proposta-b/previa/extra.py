from folha import *
js='../out/widget.js'
def linha(L,out,cap,hb=1680):
    ims=[(shot(js,i,'t.png',ww,hh),l) if s==1 else (None,l) for i,ww,hh,l,s in L];S=Image.new('RGB',(sum(a.width+50 for a,_ in ims)+50,max(a.height for a,_ in ims)+150),(26,28,30));d=ImageDraw.Draw(S);x=50
    for a,l in ims:S.paste(a,(x,100));d.text((x+2,34),l,font=FT(38),fill=(240,236,226));x+=a.width+50
    S.resize((S.width*3//4,S.height*3//4),Image.LANCZOS).save(out)
os.system('rm -f img-*')
linha([(65,373,640,'Animal muito pequeno · 4,7 cm',1),(7,373,640,'Animal de grande porte · urso-polar',1),(9,373,640,'Nome científico longo',1),(55,373,640,'Nome popular extenso',1)],'proposta-b-casos-limite.png','')
linha([(28,374,204,'Selva · 374 x 204',1),(25,374,204,'Cerrado · 374 x 204',1),(37,374,204,'Gelo · 374 x 204',1),(18,374,204,'Recife · 374 x 204',1)],'h1.png','')
linha([(25,640,300,'Cerrado · 640 x 300',1),(18,640,300,'Recife · 640 x 300',1)],'h2.png','')
linha([(28,179,204,'179 x 204',1),(25,179,419,'179 x 419',1),(37,374,419,'374 x 419',1),(18,374,419,'374 x 419',1),(25,373,640,'fonte 130%',0)][:4],'h3.png','')
A=[Image.open(f'h{i}.png') for i in(1,2,3)];W_=max(a.width for a in A);S=Image.new('RGB',(W_,sum(a.height for a in A)),(26,28,30));y=0
for a in A:S.paste(a,(0,y));y+=a.height
S.save('proposta-b-horizontal-e-tamanhos.png');print(S.size)
