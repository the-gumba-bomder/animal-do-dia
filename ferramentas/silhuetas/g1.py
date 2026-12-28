import json
F='/home/claude/animais/pacote/animal-w3/widget.js';s=open(F).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
r('const WIKI =','const VIDRO = "https://raw.githubusercontent.com/the-gumba-bomder/animal-do-dia/main/fundos/vidro/bioma-0";\nconst WIKI =')
r(', com painéis na cor dele.',', com painéis de vidro fosco.')
r('texto suave, fundo escuro, painel, destaque e o degradê que aparece até o cenário carregar','texto suave, véu do título, fundo da foto enquanto carrega, destaque e o degradê que aparece até o cenário carregar')
r('"#FFC768"','"#FFE2A0"')
r('// O cenário em 6 pedaços','''// Onde o cenário inteiro fica no widget: a mesma conta serve para os 6 pedaços nítidos e para a cópia desfocada, que assim ficam alinhados.
const frameOf = (W, H) => { const lying = W > H, [cols, rows] = lying ? [3, 2] : [2, 3], k = Math.max(W / (cols * 512), H / (rows * 512)); return { lying, cols, rows, k, ox: (W - cols * 512 * k) / 2, oy: (H - rows * 512 * k) / 2 }; };
// O cenário em 6 pedaços''')
r('{ const lying = W > H, [cols, rows] = lying ? [3, 2] : [2, 3], k = Math.max(W / (cols * 512), H / (rows * 512)), ox = (W - cols * 512 * k) / 2, oy = (H - rows * 512 * k) / 2;\n  return Array','{ const { lying, cols, rows, k, ox, oy } = frameOf(W, H);\n  return Array')
r(', GLASS = fade(panel, 0.82);',';')
i=s.index('    const glass = (m, pad');j=s.index('\n',i)
s=s[:i]+'''    // Vidro fosco: a cópia desfocada do mesmo cenário, no mesmo lugar, branco a 5%, um brilho leve no alto e a borda mais clara em cima. x e y dizem onde o painel está no widget.
    const frost = (x, y, w, h, pad, ...kids) => { const { lying, cols, rows, k, ox, oy } = frameOf(W, H);
      return Box(M.size(w, h).dropShadow(G, Shadow({ radius: 10, color: fade("#000000", 0.2), offset: Offset(0, 3) })).clip(G),
        Image(VIDRO + bioma + (lying ? "-horizontal.jpg" : "-vertical.jpg"), M.wrapContentSize({ align: Alignment.TopStart, unbounded: true }).offset(ox - x, oy - y).size(cols * 512 * k, rows * 512 * k), { contentScale: ContentScale.FillBounds, contentDescription: "" }),
        Box(M.fillMaxSize().background(Brush.verticalGradient([[0, fade("#FFFFFF", 0.1)], [0.4, fade("#FFFFFF", 0.05)], [1, fade("#FFFFFF", 0.05)]])).border(1, Brush.verticalGradient([[0, fade("#FFFFFF", 0.22)], [0.2, fade("#FFFFFF", 0.12)], [0.85, fade("#FFFFFF", 0.07)], [1, fade("#FFFFFF", 0.12)]]), G)),
        Column(M.fillMaxSize().padding(pad), ...kids)); };
    const lit = { style: TextStyle({ shadow: Shadow({ color: fade("#000000", 0.75), offset: Offset(0, 1), blurRadius: 4 }) }) };'''+s[j:]
r('Normal, SOFT, M, { maxLines: two ? 2 : 1 })','Normal, SOFT, M, { ...lit, maxLines: two ? 2 : 1 })')
r('const scale = (w, h, words) =>','const scale = (x, y, w, h, words) =>')
r('GOLD, M, { maxLines: words','GOLD, M, { ...lit, maxLines: words')
r('"Mão: 18 cm", 13, Normal, SOFT)','"Mão: 18 cm", 13, Normal, SOFT, M, lit)')
r('return Row(M.size(w, h).background(GLASS, G).border(1, RIM, G).padding({ horizontal: 10, vertical: 6 }), {','return frost(x, y, w, h, { horizontal: 10, vertical: 6 }, Row(M.fillMaxSize(), {')
r('{ contentAlignment: Alignment.Center }, mine));','{ contentAlignment: Alignment.Center }, mine)));')
r('return Column(M.size(w, h).background(GLASS, G).border(1, RIM, G).padding({ horizontal: 8, vertical: 6 }), {','return frost(x, y, w, h, { horizontal: 8, vertical: 6 }, Column(M.fillMaxSize(), {')
r(': [mine, its]) : words ? mine : null); };',': [mine, its]) : words ? mine : null)); };')
r('const sheet = (m, room, most, size, pad, tight) =>','const sheet = (x, y, w, h, room, most, size, pad, tight) =>')
r('return glass(m, pad, most < 14','return frost(x, y, w, h, pad, most < 14')
r('/ name.length / 0.57))), Bold, INK)','/ name.length / 0.57))), Bold, INK, M, lit)')
r('Bold, INK, M, { maxLines: 3 })','Bold, INK, M, { ...lit, maxLines: 3 })')
r('INK, M.fillMaxWidth(), { maxLines: 20 })','INK, M.fillMaxWidth(), { ...lit, maxLines: 20 })')
r('say("Onde vive", 13, Normal, SOFT)','say("Onde vive", 13, Normal, SOFT, M, lit)',2)
r('SemiBold, INK, M.weight(1))','SemiBold, INK, M.weight(1), lit)')
r('SemiBold, INK, M, { maxLines: 7 })','SemiBold, INK, M, { ...lit, maxLines: 7 })')
r('const header = (room, most) =>','const headerOf = (room, most) => Math.min(most, (room - 2) / (widthOf(TITULO) + 4) * 200) * 1.04;\n    const header = (room, most) =>')
# posições
r('sw = Math.round(R * 0.4);','sw = Math.round(R * 0.4), y0 = 12 + (flat ? 0 : headerOf(R, th) + 5), y1 = y0 + ph + (W < 150 ? 4 : 6);')
r('scale(sw, ph, 0)','scale(W - E - sw, y0, sw, ph, 0)')
r('sheet(M.fillMaxWidth().weight(1), R - 20,','sheet(E, y1, R, H - E - y1, R - 20,')
r('scale(pw, body - ph - 8, pw','scale(E, E + hh + ph + 8, pw, body - ph - 8, pw')
r('scale(sw, body, 0)','scale(E + pw + 8, E + hh, sw, body, 0)')
r('sheet(M.weight(1).fillMaxHeight(), rw - 24,','sheet(W - E - rw, E + hh, rw, body, rw - 24,')
r('scale(R, sh, R >=','scale(E, E + hh + ph + 8, R, sh, R >=')
r('sheet(M.fillMaxWidth().weight(1), R - 22,','sheet(E, E + hh + ph + sh + 16, R, body - ph - sh - 16, R - 22,')
r('scale(sw, sh, 2)','scale(E, E + hh + ph + 8, sw, sh, 2)')
r('scale(sw, sh, sw > 118','scale(E + pw + 8, E + hh, sw, sh, sw > 118')
r('    return root(Column(M.fillMaxSize().padding(E), Box(M.height(hh), header(R, hs)), high','    const y2 = E + hh + ph + 8 + (high ? sh + 8 : 0);\n    return root(Column(M.fillMaxSize().padding(E), Box(M.height(hh), header(R, hs)), high')
r('sheet(M.fillMaxWidth().weight(1), R - 28,','sheet(E, y2, R, H - E - y2, R - 28,')
assert 'GLASS' not in s and 'glass(' not in s
open(F,'w').write(s)
J=F[:-2]+'json';d=json.load(open(J));d['prompt']+=' Change: os dois painéis de baixo viram vidro fosco quase incolor, com o cenário desfocado de verdade atrás, branco a 5%, borda fina com reflexo e texto com sombra discreta.';d['look']['palette']='cores do cenário de cada bioma, vidro claro e creme';json.dump(d,open(J,'w'),ensure_ascii=False,indent=1)
