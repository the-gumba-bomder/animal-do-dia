import json,collections
L=[];f=b=None
for l in open('novos.txt'):
    l=l.strip()
    if l[0]=='#':
        f={'C':'Cordados','M':'Moluscos','N':'Cnidários','E':'Equinodermos'}[l[1]];b=l[3:];continue
    p=l.split('|')
    if f=='Cordados':p=[b]+p
    g=p[4] if len(p)>4 else '';L.append(dict(bioma=p[0],nome=p[1],lat=p[2],grupo=p[3],filo=f,br='b' in g,res='r' in g))
