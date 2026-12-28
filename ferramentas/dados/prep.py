from PIL import Image,ImageFilter
import glob,os
D='/mnt/user-data/uploads/biomas/versao 2/';R='/home/claude/animal-do-dia/fundos/'
def L(c): c=c/255; return c/12.92 if c<=.03928 else ((c+.055)/1.055)**2.4
for f in sorted(glob.glob(D+'*/*.png')):
    t=f.split('Bioma ')[1].split(' ')[0].lower()
    if t in('1','2','3'): continue
    s='03b' if t=='3b' else t.zfill(2)
    a=Image.open(f).convert('RGB');v=a.height>a.width;o="vertical" if v else "horizontal"
    cx,cy=(2,3) if v else (3,2)
    for r in range(cy):
        for c in range(cx):
            a.crop((max(0,c*512-8),max(0,r*512-8),min(a.width,c*512+520),min(a.height,r*512+520))).save(f'{R}partes-v2/bioma-{s}-{o}-{r*cx+c+1}.jpg',quality=94,subsampling=0,optimize=True)
    a.filter(ImageFilter.GaussianBlur(15.6 if v else 26.6)).resize((400,600) if v else (600,400),Image.LANCZOS).save(f'{R}vidro/bioma-{s}-{o}.jpg',quality=95,subsampling=0)
    b=Image.open(f'{R}vidro/bioma-{s}-{o}.jpg');w,h=b.size
    def con(box):
        m=0
        for p in b.crop(box).resize((40,40)).getdata():
            m=max(m,.2126*L(p[0]*.95+13)+.7152*L(p[1]*.95+13)+.0722*L(p[2]*.95+13))
        return round((.835+.05)/(m+.05),1)
    print(s,o,'titulo',con((0,0,int(w*.72),int(h*.13))),'escala+ficha',con((int(w*.05),int(h*.47),int(w*.95),int(h*.96))) if v else con((int(w*.5),int(h*.15),w-10,h-10)), con((int(w*.05),int(h*.65),int(w*.95),int(h*.96))) if v else '')
