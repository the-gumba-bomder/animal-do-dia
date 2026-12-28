from PIL import Image,ImageDraw,ImageFont
import glob
D='/mnt/user-data/uploads/biomas/versao 2/'
def src(b,o):
    for f in glob.glob(D+f'Bioma {b} *'+'/*.png'):
        im=Image.open(f)
        if (im.height>im.width)==(o=='v'): return im.convert('RGB')
def geo(W,H):
    """painéis em dp, como no widget"""
    E=16;R=W-32
    if W>H:
        hh=38;body=H-32-hh;pw=round(min(R*.46,190));ph=round((body-8)*.58);rw=R-pw-8
        P=dict(photo=(E,E+hh,pw,ph),scale=(E,E+hh+ph+8,pw,body-ph-8),sheet=(W-E-rw,E+hh,rw,body))
        k=max(W/1536,H/1024);ox=(W-1536*k)/2;oy=(H-1024*k)/2
    else:
        hs=min(R*.11,40);hh=round(hs+12);body=H-32-hh;ph=round(min(body*.42,R/1.2));sh=round(body*.19);y2=E+hh+ph+8+sh+8
        P=dict(photo=(E,E+hh,R,ph),scale=(E,E+hh+ph+8,R,sh),sheet=(E,y2,R,H-E-y2))
        k=max(W/1024,H/1536);ox=(W-1024*k)/2;oy=(H-1536*k)/2
    return P,k,ox,oy
SZ=dict(v=(373,640),h=(374,204))
def tosrc(o,sz=None):
    P,k,ox,oy=geo(*(sz or SZ[o]))
    return {n:tuple(round(v) for v in ((x-ox)/k,(y-oy)/k,(x+w-ox)/k,(y+h-oy)/k)) for n,(x,y,w,h) in P.items()},k
def guide(b,o,box=None,z=1):
    a=src(b,o);d=ImageDraw.Draw(a);P,k=tosrc(o)
    for n,(x0,y0,x1,y1) in P.items(): d.rounded_rectangle((x0,y0,x1,y1),16/k,outline=(255,0,255) if n!='photo' else (255,255,0),width=2)
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',13)
    for x in range(0,a.width,100):
        for y in range(0,a.height,100): d.line((x-5,y,x+5,y),fill='white');d.line((x,y-5,x,y+5),fill='white');d.text((x+3,y+2),f'{x},{y}',fill='white',font=f)
    if box:a=a.crop(box)
    if z!=1:a=a.resize((int(a.width*z),int(a.height*z)),1)
    return a
