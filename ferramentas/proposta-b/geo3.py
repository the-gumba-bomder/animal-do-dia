from base import *
def geo3(W,H):
    """mesma conta do widget novo: duas superfícies"""
    E=12 if W<150 else 16;R=W-2*E
    if W>H*1.15:
        low=H<190;hh=0 if low else 36;body=H-2*E-hh;pw=round(min(R*.44,max(170,body*1.25)));y=E+hh
        P=dict(photo=(E,y,pw,body),panel=(E+pw+10,y,R-pw-10,body))
    else:
        hs=min(R*.094,32);hh=round(hs+12);body=H-2*E-hh;ph=round(min(body*.42,R/1.2));y=E+hh+ph+10
        P=dict(photo=(E,E+hh,R,ph),panel=(E,y,R,H-E-y))
    if W>H:k=max(W/1536,H/1024);ox=(W-1536*k)/2;oy=(H-1024*k)/2
    else:k=max(W/1024,H/1536);ox=(W-1024*k)/2;oy=(H-1536*k)/2
    return P,k,ox,oy
SZ3=dict(v=(373,640),h=(780,340))
def tosrc3(o,sz=None):
    P,k,ox,oy=geo3(*(sz or SZ3[o]));return {n:tuple(round(v) for v in ((x-ox)/k,(y-oy)/k,(x+w-ox)/k,(y+h-oy)/k)) for n,(x,y,w,h) in P.items()},k
def guide3(b,o,box=None,z=1,sz=None,st=100):
    a=src(b,o);d=ImageDraw.Draw(a);P,k=tosrc3(o,sz)
    for n,(x0,y0,x1,y1) in P.items(): d.rounded_rectangle((x0,y0,x1,y1),16/k,outline=(255,0,255) if n!='photo' else (255,255,0),width=2)
    if box:a=a.crop(box)
    if z!=1:a=a.resize((int(a.width*z),int(a.height*z)),1)
    d=ImageDraw.Draw(a);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',12);bx=box or (0,0)
    for x in range(-(-bx[0]//st)*st,int(bx[0]+a.width/z),st):
        for y in range(-(-bx[1]//st)*st,int(bx[1]+a.height/z),st): X=(x-bx[0])*z;Y=(y-bx[1])*z;d.line((X-4,Y,X+4,Y),fill='white');d.line((X,Y-4,X,Y+4),fill='white');d.text((X+3,Y+2),f'{x},{y}',fill='white',font=f,stroke_width=1,stroke_fill='black')
    return a
