import json,re
F='/home/claude/animais/pacote/animal-w/widget.js'
s=open(F).read();sil=json.load(open('/home/claude/animais/sil/sil.json'))
L=s.split('\n')
s=s.replace('Animal do dia: teste do bioma 2, a selva úmida de planície. Um animal por dia, com foto real, nome, curiosidade e onde vive, sobre o cenário do bioma.','Animal do dia: teste do bioma 2, a selva úmida de planície. Um animal por dia, com foto real, nome, tamanho ao lado de uma pessoa ou mão, curiosidade e onde vive, sobre o cenário do bioma.')
s=s.replace('/main/fundos/bioma-02-"','/main/fundos/partes/bioma-02-"')
s=re.sub(r'const BIOMA = .*\n','',s)
s=s.replace('// Cada linha: nome, nome científico, curiosidade, onde vive, foto, largura dividida pela altura da foto.','// Cada linha: nome, nome científico, curiosidade, onde vive, foto, largura dividida pela altura da foto, silhueta, tamanho, o que ele mede.')
add={'Onça-pintada':'"onca", "70 cm", "até o ombro"','Harpia':'"harpia", "1 m", "do bico à cauda"','Sucuri-verde':'"sucuri", "4,6 m", "de comprimento"','Rã-kambô':'"kambo", "12 cm", "de corpo"','Morcego-vampiro':'"morcego", "40 cm", "de asa a asa"','Rã-dourada-venenosa':'"dourada", "4,7 cm", "de corpo"'}
for n,a in add.items(): s=re.sub(r'(  \["'+n+r'".*)\],\n',lambda m:m[1]+', '+a+'],\n',s)
cm={'onca':.262,'harpia':.2,'sucuri':.92,'kambo':.0346,'morcego':.08,'dourada':.0107,'pessoa':.34,'mao':.036}
S='// Silhuetas do PhyloPic (domínio público CC0; o morcego é de Roberto Díaz Sibaja, CC BY 3.0): [centímetros por ponto, largura, altura, caminho].\nconst SIL = {\n'+''.join(f'  {k}: [{cm[k]}, {v[0]}, {v[1]}, "{v[2]}"],\n' for k,v in sil.items())+'};\n'
s=s.replace('// Letras do título, da fonte',S+'// Letras do título, da fonte')
i=s.index('widget = {')
s=s[:i]+r'''// O cenário em 6 pedaços: o celular reduz cada imagem a 600 pontos, e juntos eles mostram os 1536 do original. Cada pedaço passa 8 pontos por baixo do vizinho.
const scenery = (W, H) => { const lying = W > H, [cols, rows] = lying ? [3, 2] : [2, 3], k = Math.max(W / (cols * 512), H / (rows * 512)), ox = (W - cols * 512 * k) / 2, oy = (H - rows * 512 * k) / 2;
  return Array.from({ length: 6 }, (_, i) => { const c = i % cols, r = Math.floor(i / cols), x0 = Math.max(0, c * 512 - 8), y0 = Math.max(0, r * 512 - 8), x1 = Math.min(cols * 512, c * 512 + 520), y1 = Math.min(rows * 512, r * 512 + 520);
    return Image(FUNDO + (lying ? "horizontal-" : "vertical-") + (i + 1) + ".jpg", M.offset(ox + x0 * k, oy + y0 * k).requiredSize((x1 - x0) * k, (y1 - y0) * k), { contentScale: ContentScale.FillBounds, contentDescription: i ? "" : "Cenário de selva úmida" }); }); };

widget = {
  initialState: { day: 0, skip: 0 }, refreshMinutes: 720,
  timeline(ctx) { return midnights(ctx.now); },
  actions: { next(ctx) { const day = dayOf(ctx.now, ctx.timeZone), s = ctx.state; s.skip = ((s.day === day ? s.skip : 0) + 1) % N; s.day = day; } },
  render(ctx) {
    const W = ctx.width, H = ctx.height, f = ctx.size, fs = ctx.fontScale, E = W < 150 ? 12 : 16, R = W - 2 * E;
    const day = dayOf(ctx.now, ctx.timeZone), b = bichoOf(day - START + (ctx.state.day === day ? ctx.state.skip : 0)), [name, latin, fact, where, url, ratio, key, dim, what] = b;
    const gap = h => Spacer(M.height(h)), side = w => Spacer(M.width(w));
    const root = body => Surface({ color: Brush.verticalGradient(["#0C3324", "#071C13"]), contentColor: INK }, Box(M.fillMaxSize(), Box(M.size(W, H).clip(WidgetCornerShape), scenery(W, H)),
      Box(M.fillMaxWidth().height(Math.min(H * 0.34, 96)).background(Brush.verticalGradient([fade(DEEP, 0.5), fade(DEEP, 0.32), fade(DEEP, 0)]))), body));
    const header = (room, most) => { const w = widthOf(TITULO) + 4, size = Math.min(most, (room - 2) / w * 200);
      return Canvas(M.size(Math.ceil(w * size / 200), size * 1.04).semantics({ contentDescription: "Animal do dia" }), { viewport: [w, 208] }, d => { let x = 1; for (const c of TITULO) { if (c !== " ") d.translate(x, 0, () => d.drawPath({ path: Path(glyphPath(T1[c][1])), color: INK })); x += c === " " ? 50 : T1[c][0]; } }); };
    const fit = (w, h) => [Math.round(Math.min(w, h * ratio)), Math.round(Math.min(h, w / ratio))];
    // A foto inteira, sem corte, no meio de um lugar de tamanho fixo. Um toque mostra outro animal do bioma.
    const photo = (fw, fh) => { const [w, h] = fit(fw, fh), bs = Math.max(20, Math.min(30, h * 0.24));
      return Box(M.size(fw, fh).clickable(action("next")), { contentAlignment: Alignment.Center }, Box(M.size(w, h).clip(G).background("#0D3022").border(1.5, RIM, G), { contentAlignment: Alignment.Center },
        Canvas(M.size(Math.min(w, h) * 0.36), { viewport: [20, 20] }, d => d.drawPath({ path: Path(PAW), color: fade(INK, 0.4) })),
        Image(url, M.size(w, h), { contentScale: ContentScale.Fit, contentDescription: "Fotografia: " + name + ". Ver outro animal" }),
        Box(M.align(Alignment.BottomEnd).padding(5).size(bs).background(DEEP, CircleShape).border(1, RIM, CircleShape), { contentAlignment: Alignment.Center }, Icon("caretRight", M.size(bs * 0.56), { tint: INK, bold: true })))); };
    const glass = (m, pad, ...kids) => Column(m.background(GLASS, G).border(1, RIM, G).padding(pad), ...kids);
    const longest = t => Math.max(...t.split(/[ -]/).map(x => x.length)), sized = (t, size, room) => Math.max(11, Math.min(size, Math.floor(room / fs / (longest(t) * 0.64))));
    const science = room => { const two = latin.length * 0.56 * 13 * fs > room * 0.95; return say(two ? latin.replace(" ", "\n") : latin, sized(latin, 13, room), Normal, SOFT, M, { maxLines: two ? 2 : 1 }); };
    // A escala: a pessoa de 1,70 m, ou a mão de 18 cm para os pequenos, e o animal, na mesma medida e no mesmo chão.
    const big = SIL[key][0] * 500 > 60, ref = SIL[big ? "pessoa" : "mao"], pet = SIL[key];
    const compare = (w, h) => { const space = Math.min(14, w * 0.1), k = Math.min((w - space) / (ref[0] * ref[1] + pet[0] * pet[1]), h / Math.max(ref[0] * ref[2], pet[0] * pet[2])), left = (w - space - k * (ref[0] * ref[1] + pet[0] * pet[1])) / 2;
      const put = (d, a, x, color) => d.translate(x, h - a[2] * a[0] * k, () => d.scale(a[0] * k, a[0] * k, Offset(0, 0), () => d.drawPath({ path: Path(a[3]), color })));
      return Canvas(M.size(w, h).semantics({ contentDescription: `${name}, ${dim} ${what}, ao lado de ${big ? "uma pessoa de 1,70 metro" : "uma mão de 18 centímetros"}` }), d => { put(d, ref, left, SOFT); put(d, pet, left + ref[0] * ref[1] * k + space, "#F2B95C"); }); };
    // words: 0 só o desenho, 1 o tamanho embaixo, 2 o tamanho e a medida da pessoa ou da mão.
    const scale = (w, h, words) => { const line = 17 * fs, roomy = w >= 230 * fs, rows = words === 2 ? (roomy ? 1 : 2) : words, inner = h - 12 - rows * line - (rows ? 3 : 0), size = <SIZE>;
      const mine = say(words === 2 ? dim + " " + what : dim, 13, SemiBold, "#F2B95C"), its = say(big ? "Pessoa: 1,70 m" : "Mão: 18 cm", 13, Normal, SOFT);
      return Column(M.size(w, h).background(GLASS, G).border(1, RIM, G).padding({ horizontal: 8, vertical: 6 }), { horizontalAlignment: Alignment.CenterHorizontally }, compare(w - 16, inner), rows ? gap(3) : null,
        words === 2 ? (roomy ? Row(M.fillMaxWidth(), { horizontalArrangement: Arrangement.SpaceBetween }, its, mine) : [mine, its]) : words ? mine : null); };
    // A ficha: o nome fica parado, só o texto embaixo dele rola.
    const sheet = (m, room, most, size, pad) => { const pair = room > (where.length * 7.4 + 80) * fs;
      return glass(m, pad, say(name, nameSize(name, room / fs, most), Bold, INK, M, { maxLines: 3 }), science(room), gap(4), LazyColumn(M.weight(1).fillMaxWidth(),
        item({ key: "fato" }, say(fact, sized(fact, size, room), Normal, INK, M.fillMaxWidth(), { maxLines: 20 })),
        item({ key: "onde" }, pair ? Row(M.fillMaxWidth().padding({ top: 8 }), { horizontalArrangement: Arrangement.spacedBy(8) }, say("Onde vive", 13, Normal, SOFT), say(where, 13, SemiBold, INK, M.weight(1)))
          : Column(M.fillMaxWidth().padding({ top: 8 }), say("Onde vive", 13, Normal, SOFT), say(where, 13, SemiBold, INK, M, { maxLines: 4 }))))); };

    if (f === "small") {
      const th = W < 150 ? 17 : 21, ph = Math.max(44, Math.min(H * 0.32, H - 12 - E - th - 11 - 88 * fs)), sw = Math.round(R * 0.4);
      return root(Column(M.fillMaxSize().padding({ horizontal: E, top: 12, bottom: E }), header(R, th), gap(5), Row(M.fillMaxWidth(), photo(R - sw - 6, ph), side(6), scale(sw, ph, 0)), gap(6),
        sheet(M.fillMaxWidth().weight(1), R - 20, 17, 13, { horizontal: 10, vertical: 6 })));
    }
    if (f === "wide") {
      const low = H < 190, hh = low ? 0 : 38, body = H - 2 * E - hh, stack = body >= 120, pw = Math.round(stack ? Math.min(R * 0.46, 190) : R * 0.3), sw = stack ? pw : Math.round(R * 0.2), ph = stack ? Math.round((body - 8) * 0.58) : body, rw = R - pw - (stack ? 0 : sw + 8) - 8;
      const left = stack ? Column(M.width(pw), photo(pw, ph), gap(8), scale(pw, body - ph - 8, body > 165 ? 1 : 0)) : [photo(pw, ph), side(8), scale(sw, body, 0)];
      return root(Column(M.fillMaxSize().padding(E), low ? null : Box(M.height(hh), header(R, 30)), Row(M.fillMaxWidth().weight(1), left, side(8), sheet(M.weight(1).fillMaxHeight(), rw - 24, H < 130 ? 15 : 17, rw > 230 ? 15 : 13, { horizontal: 12, vertical: 8 }))));
    }
    if (f === "tall") {
      const hs = W < 150 ? 17 : 23, hh = hs + 9, body = H - 2 * E - hh, ph = Math.round(Math.min(body * 0.3, R / 1.2)), sh = Math.round(Math.min(body * 0.24, 110));
      return root(Column(M.fillMaxSize().padding(E), Box(M.height(hh), header(R, hs)), photo(R, ph), gap(8), scale(R, sh, sh > 76 ? 1 : 0), gap(8), sheet(M.fillMaxWidth().weight(1), R - 22, 17, 13, { horizontal: 11, vertical: 8 })));
    }
    // Grande: foto e escala lado a lado, a ficha embaixo. Bem alto, a foto ocupa a largura toda e a escala fica entre ela e a ficha.
    const hs = Math.min(R * 0.11, 40), hh = Math.round(hs + 12), body = H - 2 * E - hh, high = H >= 480;
    const pw = Math.round(high ? R : R * 0.6), ph = Math.round(Math.min(body * (high ? 0.42 : 0.46), pw / 1.2)), sw = high ? R : R - pw - 8, sh = high ? Math.round(body * 0.22) : ph;
    return root(Column(M.fillMaxSize().padding(E), Box(M.height(hh), header(R, hs)), high ? [photo(pw, ph), gap(8), scale(sw, sh, 2)] : Row(M.fillMaxWidth(), photo(pw, ph), side(8), scale(sw, sh, sw > 118 * fs ? 2 : 1)), gap(8),
      sheet(M.fillMaxWidth().weight(1), R - 28, H < 360 ? 17 : 24, R > 300 ? 15 : 13, { horizontal: 14, vertical: 10 })));
  },
};
'''.replace(', size = <SIZE>','')
s=re.sub(r'const sayDay = .*\n','',s)
open(F,'w').write(s)
J=F[:-2]+'json';j=json.load(open(J));print(json.dumps(j,ensure_ascii=False)[:1500])
j['prompt']+=' Change: sem nome do bioma, o nome do animal sempre à mostra ao rolar, escala com pessoa ou mão, sem próximos dias, e o fundo em resolução cheia.'
json.dump(j,open(J,'w'),ensure_ascii=False,indent=1)
