from base import *
import sys
def zoom(b,o,boxes,out,z=4,st=20,cols=2):
    ims=[];P,k=tosrc(o);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',11)
    for x0,y0,x1,y1 in boxes:
        a=src(b,o).crop((x0,y0,x1,y1)).resize(((x1-x0)*z,(y1-y0)*z),3);d=ImageDraw.Draw(a)
        for n,(p,q,r,s) in P.items(): d.rounded_rectangle([(p-x0)*z,(q-y0)*z,(r-x0)*z,(s-y0)*z],16/k*z,outline=(255,0,255) if n!='photo' else (255,255,0),width=2)
        for x in range((x0+st-1)//st*st,x1,st):
            for y in range((y0+st-1)//st*st,y1,st):
                X,Y=(x-x0)*z,(y-y0)*z;d.line((X-3,Y,X+3,Y),fill='white');d.line((X,Y-3,X,Y+3),fill='white')
                if (x//st+y//st)%2==0:d.text((X+2,Y+1),f'{x},{y}',fill='white',font=f,stroke_width=1,stroke_fill='black')
        ims.append(a)
    R=[];
    for i in range(0,len(ims),cols):
        row=ims[i:i+cols];R.append((sum(a.width for a in row)+8*len(row),max(a.height for a in row),row))
    S=Image.new('RGB',(max(r[0] for r in R),sum(r[1]+8 for r in R)),'#888');y=0
    for w,h,row in R:
        x=0
        for a in row:S.paste(a,(x,y));x+=a.width+8
        y+=h+8
    S.save(out);print(S.size)
if __name__=='__main__':
    zoom('2','v',[(0,890,190,1110),(870,900,1024,1120),(780,1420,1010,1536),(870,700,1024,816)],'z.png')
