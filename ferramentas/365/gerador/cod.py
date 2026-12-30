# Codificador aritmético adaptativo (sem perda) para contornos; o widget traz só o decodificador, umas 12 linhas.
AB=[chr(c) for c in range(35,127) if c!=92]
class Enc:
    def __init__(s):s.a=0;s.b=0xffffffff;s.o=bytearray();s.p={}
    def bit(s,k,y):
        p=s.p.get(k,2048);m=s.a+((s.b-s.a)>>12)*p
        if y:s.b=m;p+=(4095-p)>>4
        else:s.a=m+1;p-=p>>4
        s.p[k]=max(p,32)
        while (s.a^s.b)&0xff000000==0:s.o.append(s.a>>24);s.a=(s.a<<8)&0xffffffff;s.b=((s.b<<8)&0xffffffff)|255
    def num(s,t,v):
        """t: tipo; o contexto é o tamanho e o sinal do número anterior do mesmo tipo"""
        q=s.p.get(('q',t),(0,0));z=abs(v);n=z.bit_length();c=1
        for i in(3,2,1,0):y=n>>i&1;s.bit((t,q[0],c),y);c=c*2+y
        for i in range(n-2,-1,-1):s.bit((t,'m',n,i),z>>i&1)
        if z:s.bit((t,'s',q[1]),v<0)
        s.p['q',t]=(n,(v>0)-(v<0) if z else q[1])
    def done(s):
        s.o+=bytes([s.a>>24&255,(s.a>>16&255)+1&255 if 0 else 255,255,255]);n=0;b=0;o=''
        for x in s.o+b'\0\0':
            n=n<<8|x;b+=8
            while b>=13:b-=13;v=n>>b;n&=(1<<b)-1;o+=AB[v//91]+AB[v%91]
        return o
