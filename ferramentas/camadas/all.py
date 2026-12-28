from sim import *
B=('1','3B','4','5','6','7','8','9','10')
import sys
V=[sim(b,'v',373,640,text=False).crop((0,760,979,1680)) for b in B];S=Image.new('RGB',(985*3,926*3),'#777')
for i,x in enumerate(V):S.paste(x,(i%3*985,i//3*926))
for r in range(3):S.crop((0,r*926,2955,r*926+920)).resize((2216,690),1).save(f'v{r}.png')
V=[sim(b,'h',374,204,text=False) for b in B];S=Image.new('RGB',(985*3,540*3),'#777')
for i,x in enumerate(V):S.paste(x,(i%3*985,i//3*540))
S.resize((2216,1215),1).save('hh.png')
