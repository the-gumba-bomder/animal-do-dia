from folha import *
js='../out/widget.js'
def linha(L,out,cap,hb=1680):
    ims=[(shot(js,i,'t.png',ww,hh),l) if s==1 else (None,l) for i,ww,hh,l,s in L];S=Image.new('RGB',(sum(a.width+50 for a,_ in ims)+50,max(a.height for a,_ in ims)+150),(26,28,30));d=ImageDraw.Draw(S);x=50
    for a,l in ims:S.paste(a,(x,100));d.text((x+2,34),l,font=FT(38),fill=(240,236,226));x+=a.width+50
    S.resize((S.width*3//4,S.height*3//4),Image.LANCZOS).save(out)
