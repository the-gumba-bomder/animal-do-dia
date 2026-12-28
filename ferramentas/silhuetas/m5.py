import json,re
F='/home/claude/animais/pacote/animal-w5/';s=open('/home/claude/animais/pacote/animal-w4/widget.js').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
AB=[chr(c) for c in range(35,127) if c!=92];IX={c:i for i,c in enumerate(AB)}
# silhuetas com até 92 pontos: o desvio fica abaixo de um pixel no tamanho em que aparecem
i=s.index('const SIL = {');j=s.index('\n};',i);b=s[i:j]
def rdp(P,e):
    st=[(0,len(P)-1)];K={0,len(P)-1}
    while st:
        a,c=st.pop();(x1,y1),(x2,y2)=P[a],P[c];L=((x2-x1)**2+(y2-y1)**2)**.5;m=0;q=0
        for t in range(a+1,c):
            x,y=P[t];d=abs((x2-x1)*(y1-y)-(x1-x)*(y2-y1))/L if L else ((x-x1)**2+(y-y1)**2)**.5
            if d>m:m,q=d,t
        if m>e:K.add(q);st+=[(a,q),(q,c)]
    return [P[t] for t in sorted(K)]
def slim(m):
    t=m[1];P=[]
    for z in range(0,len(t),3):
        v=(IX[t[z]]*91+IX[t[z+1]])*91+IX[t[z+2]];P.append((v%501,v//501))
    e=1;Q=P
    while len(Q)>92:Q=rdp(P,e);e*=1.12
    X=max(p[0] for p in P);Y=max(p[1] for p in P)
    return '"'+''.join(AB[(y*501+x)//8281]+AB[(y*501+x)//91%91]+AB[(y*501+x)%91] for x,y in Q)+'"'
b=re.sub(r'"((?:[^"M ][^" ]{2}|M[^"\d][^" ])(?:[^" ]{3})*)"',slim,b)
s=s[:i]+b+s[j:]
r('/fundos/vidro/bioma-"','/fundos/camadas/bioma-"')
G=json.load(open('/home/claude/fg/at/g.json'));import sys;sys.path.insert(0,'/home/claude/fg');from spec import PT
rows=[]
for k in ('1','2','3','4','5','6','7','8','9','10','3B'):
    n=11 if k=='3B' else int(k);c,m,r0,r1,a,t=PT[k]
    rows.append(f'  {n}: ["{c}", {m}, {r0:g}, {r1:g}, {a:g}, {t}, {json.dumps(G[k+"v"],separators=(",",":"))}, {json.dumps(G[k+"h"],separators=(",",":"))}],')
r('const fade = (c, alpha)','''// O primeiro plano de cada bioma. Partículas: cor, quantas, raio menor e maior, opacidade maior, tipo (0 poeira ou neve, 1 semente, 2 bolha). Depois os recortes do cenário, na vertical e na horizontal: x, y, largura e altura no cenário, e x e y na imagem de camadas.
const PERTO = {
'''+'\n'.join(rows)+'''
};
const fade = (c, alpha)''')
r('''    const root = body => Surface({ color: Brush.verticalGradient(sky), contentColor: INK }, Box(M.fillMaxSize(), Box(M.size(W, H).clip(WidgetCornerShape), scenery(W, H, bioma)),''','''    // As camadas, de trás para a frente: cenário, vidro, recortes do próprio cenário e partículas, e por cima a foto, os textos e o botão.
    const glass = [], root = body => Surface({ color: Brush.verticalGradient(sky), contentColor: INK }, Box(M.fillMaxSize(), Box(M.size(W, H).clip(WidgetCornerShape), scenery(W, H, bioma), glass.map(pane), near(), dust()),''')
i=s.index('    // Vidro fosco: a cópia');j=s.index('    const lit = ',i)
s=s[:i]+'''    // Vidro: a cópia pouco desfocada do mesmo cenário, no mesmo lugar, branco a 5%, um brilho leve no alto e a borda mais clara em cima. A imagem de camadas traz também os recortes, na faixa livre.
    const { lying, k, ox, oy } = frameOf(W, H), CAMADAS = VIDRO + slug(bioma) + (lying ? "-h.png" : "-v.png"), [ink, count, thin, thick, most, kind, upright, flat] = PERTO[bioma];
    const layer = (x, y, side) => Image(CAMADAS, M.wrapContentSize({ align: Alignment.TopStart, unbounded: true }).offset(x, y).size(side, side), { contentScale: ContentScale.FillBounds, contentDescription: "" });
    const pane = ([x, y, w, h]) => Box(M.offset(x, y).size(w, h).dropShadow(G, Shadow({ radius: 10, color: fade("#000000", 0.2), offset: Offset(0, 3) })).clip(G), layer(ox - x, oy - y, 1536 * k),
      Box(M.fillMaxSize().background(Brush.verticalGradient([[0, fade("#FFFFFF", 0.1)], [0.4, fade("#FFFFFF", 0.05)], [1, fade("#FFFFFF", 0.05)]])).border(1, Brush.verticalGradient([[0, fade("#FFFFFF", 0.22)], [0.2, fade("#FFFFFF", 0.12)], [0.85, fade("#FFFFFF", 0.07)], [1, fade("#FFFFFF", 0.12)]]), G)));
    // Um recorte entra só se atravessa a borda de um painel sem avançar muito nele.
    const near = () => (lying ? flat : upright).filter(([x, y, w, h]) => { const deep = glass.map(([a, b, c, d]) => Math.min(Math.min(ox + (x + w) * k, a + c) - Math.max(ox + x * k, a), Math.min(oy + (y + h) * k, b + d) - Math.max(oy + y * k, b))); return Math.max(...deep) > 2 && Math.max(...deep) < (W < 250 ? 20 : 38); })
      .map(([x, y, w, h, px, py]) => Box(M.offset(ox + x * k, oy + y * k).size(w * k, h * k).clip(RectangleShape), layer(-px * k, -py * k, 600 * k)));
    // Poucas partículas, em lugares irregulares, mas sempre os mesmos.
    const dust = () => { let s = bioma * 97 + (lying ? 7 : 3); const next = () => (s = (s * 1103 + 12345) % 65537) / 65537; for (let i = 0; i < 5; i++) next();
      return Canvas(M.size(W, H), d => { for (let i = 0; i < count; i++) { const at = Offset(next() * W, H * (0.2 + 0.78 * next())), q = next(), r = thin + (thick - thin) * q * q, a = 0.1 + (most - 0.1) * next();
        if (kind === 2 && i % 3) [[1, 0.5, 0], [0.3, 1, 0.4]].forEach(([f, p, o]) => d.drawCircle({ color: fade(ink, a * p), radius: r * f, center: Offset(at.x + r * o, at.y - r * o) }));
        else if (kind === 1 && i % 3 === 1) [0, 0.5, 1, 1.5].forEach(o => d.drawCircle({ color: fade(ink, a), radius: 0.45, center: Offset(at.x + r * o, at.y - r * o * 0.5) }));
        else [[1.7, 0.3], [1.2, 0.35], [0.7, 0.6]].slice(i % 3).forEach(([f, p]) => d.drawCircle({ color: fade(ink, a * p), radius: r * f, center: at })); } }); };
    const frost = (x, y, w, h, pad, ...kids) => { glass.push([x, y, w, h]); return Column(M.size(w, h).padding(pad), ...kids); };
'''+s[j:]
open(F+'widget.js','w').write(s)
j=json.load(open('/home/claude/animais/pacote/animal-w4/widget.json'))
j['prompt']+=' Change: desfoque do vidro 60% menor e profundidade em camadas, com recortes nítidos do próprio cenário passando na frente da borda dos painéis, sombra de contato e poucas partículas de cada ambiente.'
json.dump(j,open(F+'widget.json','w'),ensure_ascii=False,indent=1);print(len(s.encode()),s.count('\n'))
