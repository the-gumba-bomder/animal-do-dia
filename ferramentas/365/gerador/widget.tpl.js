// Animal do dia: 365 animais em 11 cenários, sem repetir cenário em dias seguidos. Os primeiros vêm no código; os outros, de dados/animais no GitHub, em blocos de 12. Uma fotografia e um só painel de vidro com nome, curiosidade, tamanho e onde vive.
const REPO = "https://raw.githubusercontent.com/the-gumba-bomder/animal-do-dia/", FUNDO = REPO + "main/fundos/partes-v2/bioma-", VIDRO = REPO + "@RAMO@/fundos/camadas-b/bioma-";
const slug = b => b === 11 ? "03b" : String(b).padStart(2, "0"); // o Cerrado, 3B, é o 11
@BICHOS@
// Silhuetas do PhyloPic@CREDITO@: centímetros por ponto, largura e altura.
const SIL = {
@SIL@
};
const DEDO = "@DEDO@";
// Contornos das silhuetas, letras do título (Fraunces) e dos textos (Figtree, Copyright 2022 The Figtree Project Authors), fontes de licença aberta OFL 1.1, comprimidos sem perda por ferramentas/proposta-b/blob.py.
const cod = (t, i) => { const c = t.charCodeAt(i) - 35; return c > 57 ? c - 1 : c; };
const DADOS = "@BLOB@";
const ler = () => { const probs = new Map(), last = {}; let at = 0, have = 0, held = 0, a = 0, b = 0xffffffff, x = 0;
  const byte = () => { while (have < 8) { held = held * 8192 + cod(DADOS, at) * 91 + cod(DADOS, at + 1); at += 2; have += 13; } have -= 8; const v = Math.floor(held / 2 ** have); held -= v * 2 ** have; return v; };
  for (let i = 0; i < 4; i++) x = x * 256 + byte();
  const bit = key => { const p = probs.get(key) ?? 2048, m = a + Math.floor((b - a) / 4096) * p, y = x <= m ? 1 : 0; if (y) b = m; else a = m + 1; probs.set(key, Math.max(32, y ? p + ((4095 - p) >> 4) : p - (p >> 4)));
    while (((a ^ b) & 0xff000000) === 0) { a = (a << 8) >>> 0; b = ((b << 8) | 255) >>> 0; x = ((x << 8) | byte()) >>> 0; } return y; };
  const num = t => { const [size, sign] = last[t] ?? [0, 0]; let c = 1, z = 0; for (let i = 0; i < 4; i++) c = c * 2 + bit(t * 1e6 + size * 1000 + c); const n = c - 16; if (n) z = 1; for (let i = n - 2; i >= 0; i--) z = z * 2 + bit(t * 1e6 + 2e5 + n * 100 + i); const less = z ? bit(t * 1e6 + 3e5 + sign + 1) : 0; last[t] = [n, z ? 1 - 2 * less : sign]; return less ? -z : z; };
  const shapes = {}; for (const key of Object.keys(SIL)) { if (key === "dedo") continue; let px = 0, py = 0; shapes[key] = Array.from({ length: num(0) + 90 }, () => [px += num(1), py += num(2)]); }
  const title = Object.fromEntries([..."animldo"].map(c => { const wide = num(16) + 100; let o = "", k; while ((k = num(17))) o += " Mlqz"[k] + (k === 1 ? [num(18), num(18)] : k === 2 ? [num(19), num(20)] : k === 3 ? [num(21), num(22), num(23), num(24)] : []).join(" "); return [c, [wide, o]]; }));
  const font = (chars, count, two) => { const parts = Array.from({ length: count }, () => { let px = 0, py = 0, u = 0, w = 0; return Array.from({ length: num(3) }, () => { let on = 1; return Array.from({ length: num(4) + 12 }, () => { on = bit(5e6 + on); px += num(6); py += num(7); if (two) { u += num(8); w += num(9); } return [px, py, u, w, on]; }); }); });
    return Object.fromEntries([...chars].map(c => { const wide = num(10) + 140, more = two ? num(11) : 0; return [c, [wide, more, Array.from({ length: num(12) + 1 }, (_, j) => j ? [parts[num(15)], num(14), num(14), two ? num(14) : 0, two ? num(14) : 0] : [parts[num(13)], 0, 0, 0, 0])]]; })); };
  // Por último, o primeiro plano de cada bioma, na vertical e na horizontal: x, y, largura e altura no cenário, x e y na imagem de camadas, a raiz (x e y) e 1 se passa sobre a foto.
  return { shapes, title, roman: font("@ROM@", @NP@, true), italic: font("@ITA@", @NPI@, false), perto: Array.from({ length: 11 }, () => [0, 1].map(() => Array.from({ length: num(25) }, () => Array.from({ length: 9 }, (_, i) => num(26 + i))))) }; };
const { shapes, title, roman, italic, perto } = ler();
// A curva passa por todos os pontos, com quina só onde o contorno vira de verdade.
const smooth = P => { const n = P.length, dir = P.map((p, i) => { const a = P[(i + n - 1) % n], c = P[(i + 1) % n], u = [p[0] - a[0], p[1] - a[1]], v = [c[0] - p[0], c[1] - p[1]], lu = Math.hypot(...u) || 1, lv = Math.hypot(...v) || 1, t = [0, 1].map(k => u[k] / lu * lv + v[k] / lv * lu), l = Math.hypot(...t) || 1, turn = (u[0] * v[0] + u[1] * v[1]) / lu / lv < 0.5 ? 0 : 1; return [t[0] / l * turn, t[1] / l * turn, Math.min(lv, 2 * lu) / 3, Math.min(lu, 2 * lv) / 3]; });
  return "M" + P[0].join(" ") + P.map((p, i) => { const j = (i + 1) % n, q = P[j], s = dir[i], e = dir[j]; return "C" + [p[0] + s[0] * s[2], p[1] + s[1] * s[2], q[0] - e[0] * e[3], q[1] - e[1] * e[3], q[0], q[1]].map(v => Math.round(v * 10) / 10).join(" "); }).join("") + "Z"; };
const TITULO = "animal do dia", widthOf = t => [...t].reduce((w, c) => w + (c === " " ? 50 : title[c][0]), 0);

const M = Modifier, white = alpha => Color("#FFFFFF").copy({ alpha }), fade = (c, alpha) => Color(c).copy({ alpha });
// Cores e textos. Figtree 400 a 700; "i" é o itálico verdadeiro.
const INK = "#F8F5EB", GOLD = "#F2CF87";
const TIPO = { nome: { wt: 700, size: 24, lead: 1.16, track: -0.02, color: INK }, latim: { wt: "i", size: 14, lead: 1.22, color: white(0.8) }, fato: { wt: 400, size: 15.5, lead: 1.35, color: white(0.95) }, rotulo: { wt: 600, size: 11.5, lead: 1.2, track: 0.08, color: white(0.78) },
  onde: { wt: 500, size: 14, lead: 1.3, color: white(0.95) }, regua: { wt: 400, size: 12, lead: 1.25, color: white(0.8) }, medida: { wt: 700, size: 13.5, lead: 1.2, color: GOLD } };
const PAR = { Ta: -62, To: -62, Te: -62, Tu: -45, Va: -40, "Vá": -40, Av: -42, Xo: -23 }, BOLD_PAR = { ka: -26, ko: -26, ox: -18, xo: -18 }, near2 = (a, b, bold) => PAR[a + b] ?? (bold && BOLD_PAR[a + b]) ?? (/^([vy][aoeéáóc]|[aeoéóc][vy])$/.test(a + b) ? -13 : 0);
const share = wt => ({ 500: 0.277, 600: 0.6077, 700: 1 })[wt] ?? 0, letter = (c, wt) => (wt === "i" ? italic : roman)[c];
const step = (c, next, { wt, track = 0 }) => (c === " " ? 61.75 : letter(c, wt)[0] + letter(c, wt)[1] * share(wt)) + (next && next !== " " && c !== " " ? near2(c, next, wt === 700) / 4 : 0) + track * 250;
const wide = (text, st) => [...text].reduce((w, c, i, all) => w + step(c, all[i + 1], st), 0) * st.size / 250;
const wrap = (text, st, room) => { const lines = [""]; for (const part of text.match(/[^ -]+[ -]?/g)) { const now = lines.at(-1); if (now && wide((now + part).trimEnd(), st) > room) lines.push(part); else lines[lines.length - 1] = now + part; } return lines.map(l => l.trimEnd()); };
// Sem palavra sozinha na última linha.
const neat = (text, st, room) => { const first = wrap(text, st, room); if (first.length < 2) return first; for (let r = room; r > room * 0.74; r -= 4) { const l = wrap(text, st, r); if (l.length > first.length) break; if (wide(l.at(-1), st) > r * 0.36) return l; } return first; };
const broken = (text, st, room) => text.split(/(?<=[ -])/).some(w => wide(w.trimEnd(), st) > room);
const fitted = (text, st, room, rows, least) => { for (let s = st.size; s > least; s -= 0.5) { const t = { ...st, size: s }; if (!broken(text, t, room) && wrap(text, t, room).length <= rows) return t; } return { ...st, size: least }; };
// Os caminhos das letras, em décimos de dp, com até 200 passos. "plain" é o contorno simples, para a sombra.
const DONE = new Map(), once = (key, make) => { if (!DONE.has(key)) DONE.set(key, make()); return DONE.get(key); };
const outline = (line, x, y, st, plain) => once([line, x, y, st.wt, st.size, plain].join(), () => { const out = [], s = st.size / 25, k = share(st.wt); let d = "", n = 0; const all = [...line];
  all.forEach((c, i) => { let g = "", gn = 0; if (c !== " ") for (const [part, dx, dy, bx, by] of letter(c, st.wt)[2]) { const at = p => [Math.round(x + (p[0] + p[2] * k + dx + bx * k) * s), Math.round(y - (p[1] + p[3] * k + dy + by * k) * s)];
      for (const ring of part) { const from = Math.max(0, ring.findIndex(p => p[4])), P = ring.map((_, j) => at(ring[(from + j) % ring.length])), on = ring.map((_, j) => ring[(from + j) % ring.length][4]); P.push(P[0]); on.push(1); let o = "M" + P[0].join(" "), m = 2, s0 = P[0];
        for (let i = 0, j = 1; j < P.length; j++) if (on[j]) { const p = P[i], q = P[j], u = P[i + 1], v = P[j - 1], f = (j - i - 1) * 2 / 3, c = [0, 1].map(k => p[k] + (u[k] - p[k]) * f), e = [0, 1].map(k => q[k] + (v[k] - q[k]) * f);
          for (const z of plain ? [...(f ? [[0, 1].map(k => Math.round((p[k] + 3 * c[k] + 3 * e[k] + q[k]) / 8))] : []), q] : []) if (Math.hypot(z[0] - s0[0], z[1] - s0[1]) > 0.21 * st.size * 10) { o += "L" + z.join(" "); m++; s0 = z; }
          if (!plain) { o += (f ? "C" + [...c, ...e].map(Math.round).join(" ") + " " : "L") + q.join(" "); m++; } i = j; }
        g += o + "Z"; gn += m; } }
    if (n + gn > 198) { out.push(d); d = ""; n = 0; } d += g; n += gn;
    x += step(c, all[i + 1], st) * s; }); if (d) out.push(d); return out; });
const ink = (d, line, x, y, st, shade) => { if (shade && st.size < 18) for (const p of outline(line, x * 10, y * 10 + 5, st, true)) for (const [w, f] of st.wt === 700 ? [[2, 0.5], [4.4, 0.4]] : [[3, 0.9]]) d.drawPath({ path: Path(p), color: fade("#000000", shade * f), style: Stroke({ width: w, cap: StrokeCap.Round, join: StrokeJoin.Round }) }); for (const p of outline(line, x * 10, y * 10, st)) d.drawPath({ path: Path(p), color: st.color }); };
const base = (st, i) => (i + 0.5) * st.size * st.lead + 0.35 * st.size;
// Um texto na Figtree, com o texto inteiro para o leitor de tela.
const words = (lines, st, room, shade, say = lines.join(" ")) => { const h = Math.ceil(lines.length * st.size * st.lead); return Canvas(M.size(room, h).semantics({ contentDescription: say }), { viewport: [room * 10, h * 10] }, d => lines.forEach((l, i) => ink(d, l, 0, base(st, i), st, shade))); };

// Cada bioma: véu do título, fundo da foto, o degradê que aparece até o cenário carregar e a sombra do texto.
const CORES = {@CORES@};
// As partículas de cada bioma: cor, quantas, raio menor e maior, tipo (0 poeira ou neve, 1 semente, 2 bolha).
const POEIRA = {@POEIRA@};
const G = RoundedCornerShape(18), RIM = fade("#E9D9C4", 0.34);
@PAW@
@DATAS@
const START = dayAt(2026, 12, 28), N = 365, BLOCO = 12, posto = n => ((n % N) + N) % N;
// O animal de um dia. Se o bloco dele ainda não chegou, vale um dos que vêm no código.
const bichoOf = (n, s) => { const i = posto(n); return BICHOS[i] ?? s.blocos?.[Math.floor(i / BLOCO)]?.[i % BLOCO] ?? BICHOS[i % BICHOS.length]; };
// Traz os blocos dos dias pedidos e solta os que já passaram. Diz se todos chegaram.
const trazer = async (s, dias) => { const quero = new Set(dias.map(posto).filter(i => i >= BICHOS.length).map(i => Math.floor(i / BLOCO))), blocos = {}; let tudo = true;
  for (const b of quero) try { if (s.blocos?.[b]) blocos[b] = s.blocos[b]; else { const r = await fetch(REPO + "main/dados/animais/" + String(b).padStart(2, "0") + ".json"), l = await r.json(); if (!r.ok || l.length < 5) throw new Error("bloco"); blocos[b] = l; } } catch (e) { tudo = false; }
  s.blocos = blocos; return tudo; };

@CENARIO@

widget = {
  initialState: { day: 0, skip: 0, blocos: {} }, refreshMinutes: 720,
  async load(ctx) { const n = dayOf(ctx.now, ctx.timeZone) - START; await trazer(ctx.state, [0, 1, 7].map(d => n + d)); },
  timeline(ctx) { return midnights(ctx.now, @NOITES@); },
  actions: { async next(ctx) { const day = dayOf(ctx.now, ctx.timeZone), s = ctx.state, n = day - START, skip = ((s.day === day ? s.skip : 0) + 1) % N; const veio = await trazer(s, [n, n + 1, n + skip]); s.skip = veio ? skip : 0; s.day = day; } },
  render(ctx) {
    const W = ctx.width, H = ctx.height, fs = ctx.fontScale, E = W < 150 ? 12 : 16, R = W - 2 * E, gap = h => Spacer(M.height(h));
    const day = dayOf(ctx.now, ctx.timeZone), [bioma, name, latin, fact, where, photoUrl, ratio, key, dim, what] = bichoOf(day - START + (ctx.state.day === day ? ctx.state.skip : 0), ctx.state), [DEEP, panel, sky, shade] = CORES[bioma];
    // Duas superfícies: a foto e o painel. Em pé, uma sobre a outra; deitado, lado a lado.
    const beside = W > H * 1.15, bare = H < 190, hs = Math.min(32, R * 0.135, beside ? 28 : 32), hh = bare ? 0 : Math.round(hs + (H < 300 ? 7 : 12)), body = H - 2 * E - hh, room = H < 300 ? 7 : 10, top = E + hh;
    const pw = beside ? Math.round(Math.min(R * 0.44, Math.max(170, body * 1.25))) : R, ph = beside ? body : Math.round(Math.min(body * (H < 300 ? 0.36 : 0.42), R / 1.2)), glass = beside ? [E + pw + 10, top, R - pw - 10, body] : [E, top + ph + room, R, body - ph - room];
    const fw = Math.round(Math.min(pw, ph * ratio)), fh = Math.round(Math.min(ph, pw / ratio)), frame = [E + (pw - fw) / 2, top + (ph - fh) / 2, fw, fh];
    const { lying, k, ox, oy } = frameOf(W, H), CAMADAS = VIDRO + slug(bioma) + (lying ? "-h.png" : "-v.png");
    const layer = (x, y, side) => Image(CAMADAS, M.wrapContentSize({ align: Alignment.TopStart, unbounded: true }).offset(x, y).size(side, side), { contentScale: ContentScale.FillBounds, contentDescription: "" });
    // Vidro: a cópia desfocada do cenário no mesmo lugar, branco a 5%, uma borda e uma sombra.
    const pane = ([x, y, w, h]) => Box(M.offset(x, y).size(w, h).dropShadow(G, Shadow({ radius: 10, color: fade("#000000", 0.2), offset: Offset(0, 3) })).clip(G), layer(ox - x, oy - y, 3072 * k),
      Box(M.fillMaxSize().background(Brush.verticalGradient([[0, white(0.1)], [0.4, white(0.05)], [1, white(0.05)]])).border(1, Brush.verticalGradient([[0, white(0.22)], [0.2, white(0.12)], [0.85, white(0.07)], [1, white(0.12)]]), G)));
    // Um elemento entra só se a raiz está fora da superfície e se ele não avança na área de leitura.
    const near = (over, [a, b, c, d], left = 0, high = 0) => perto[bioma - 1][lying ? 1 : 0].filter(([x, y, w, h, , , rx, ry, ph]) => { const X = ox + rx * k, Y = oy + ry * k, wide = Math.min(ox + (x + w) * k, a + c) - Math.max(ox + x * k, a), tall = Math.min(oy + (y + h) * k, b + d) - Math.max(oy + y * k, b); return !!ph === over && !(X > a && X < a + c && Y > b && Y < b + d) && Math.min(wide, tall) > 2 && Math.min(wide, tall) < (over ? c * 0.09 : Math.min(c, d) * 0.26); })
      .map(([x, y, w, h, px, py]) => Box(M.offset(ox + x * k - left, oy + y * k - high).size(w * k, h * k).clip(RectangleShape), layer(-px * k, -py * k, 600 * k)));
    // Partículas espalhadas sem se juntar. Uma em cada cinco fica ao lado da foto.
    const dust = () => { const [color, count, thin, thick, kind] = POEIRA[bioma], part = (i, f) => (i * f + bioma * 0.37 + 0.13) % 1;
      return Canvas(M.size(W, H), d => { for (let i = 0; i < count; i++) { const x = part(i, 0.61803), y = part(i, 0.41421), q = part(i, 0.73205), aside = i % 5 === 0 && !beside, at = Offset(W * (aside ? (y < 0.5 ? 0.02 + 0.05 * x : 0.93 + 0.05 * x) : x), H * (aside ? 0.12 + 0.34 * q : beside ? 0.06 + 0.88 * y : 0.455 + 0.525 * y)), r = thin + (thick - thin) * q ** 1.25, a = 0.22 + 0.23 * part(i, 0.2361);
        if (kind === 2 && i % 3) [[1, 0.5, 0], [0.3, 1, 0.4]].forEach(([f, p, o]) => d.drawCircle({ color: fade(color, a * p), radius: r * f, center: Offset(at.x + r * o, at.y - r * o) }));
        else if (kind === 1 && i % 3 === 1) [0, 0.5, 1, 1.5].forEach(o => d.drawCircle({ color: fade(color, a), radius: 0.5, center: Offset(at.x + r * o, at.y - r * o * 0.5) }));
        else [[1.7, 0.3], [1.2, 0.35], [0.7, 0.6]].slice(i % 3).forEach(([f, p]) => d.drawCircle({ color: fade(color, a * p), radius: r * f, center: at })); } }); };
    const header = () => { const w = widthOf(TITULO) + 4, size = Math.min(hs, (R - 2) / w * 200);
      return Canvas(M.size(Math.ceil(w * size / 200), size * 1.04).semantics({ contentDescription: "Animal do dia" }), { viewport: [w, 208] }, d => { let x = 1; for (const c of TITULO) { if (c !== " ") d.translate(x, 0, () => d.drawPath({ path: Path(title[c][1]), color: INK })); x += c === " " ? 50 : title[c][0]; } }); };
    // A foto inteira, sem corte. Um toque mostra o próximo animal.
    const bs = Math.min(Math.max(20, Math.min(30, fh * 0.24)), fw - 12, fh - 11);
    const photo = Box(M.size(pw, ph), Box(M.size(pw, ph).clickable(action("next")), Box(M.align(Alignment.Center).size(fw, fh).clip(G).background(panel).border(1.5, RIM, G), { contentAlignment: Alignment.Center },
      Canvas(M.size(Math.min(fw, fh) * 0.36), { viewport: [20, 20] }, d => d.drawPath({ path: Path(PAW), color: fade(INK, 0.4) })),
      Image(plain(photoUrl), M.size(fw, fh), { contentScale: ContentScale.Fit, contentDescription: "Fotografia: " + name + ". Ver outro animal" })),
      Box(M.offset(frame[0] - E + fw - bs - 6, frame[1] - top + fh - bs - 6).size(bs).background(DEEP, CircleShape).border(1, RIM, CircleShape), { contentAlignment: Alignment.Center }, Icon("caretRight", M.size(bs * 0.56), { tint: INK, bold: true }))), near(true, frame, E, top));

    // O painel, de cima para baixo: nome, nome científico, curiosidade, tamanho e onde vive.
    const [, , gw, gh] = glass, roomy = gw >= 250, tight = gh < 130, big = roomy && gh >= 200, left = roomy ? 18 : gw < 130 ? 10 : 13, right = roomy ? 22 : left, inner = Math.floor(gw - left - right), pad = tight ? 7 : big ? 14 : 10;
    const type = (id, size) => ({ ...TIPO[id], size: (size ?? TIPO[id].size) * fs });
    const nome = (() => { const st = { ...type("nome", big ? 24 : roomy ? 20 : 18) }, one = fitted(name, st, inner, 1, 8); return one.size >= (big ? 19 : 14) || tight ? one : fitted(name, st, inner, 2, 9); })(), nameLines = wrap(name, nome, inner);
    const latim = fitted(latin, type("latim", big ? 14 : 12.5), inner, 2, 9), latinLines = wrap(latin, latim, inner), fato = fitted(fact, type("fato", big ? 15.5 : 13.5), inner, 40, 9), factLines = neat(fact, fato, inner), rotulo = type("rotulo", big ? 11.5 : 11), onde = fitted(where, type("onde", big ? 14 : 13), inner * (roomy ? 0.74 : 1), 40, 9), whereLines = neat(where, onde, inner * (roomy ? 0.74 : 1));
    const high = (lines, st) => Math.ceil(lines.length * st.size * st.lead), science = words(latinLines, latim, inner, shade), [g1, g2, g3, g4] = big ? [3, 11, 14, 4] : [2, 7, 10, 3];
    const head = high(nameLines, nome) + (tight ? 4 : g1 + high(latinLines, latim)), fixed = pad * 2 + head + g2 + high(factLines, fato) + g3 * 2 + high(["O"], rotulo) + g4 + high(whereLines, onde), free = Math.floor(gh - fixed);
    // A escala: pessoa, mão ou dedo e o animal, na mesma medida e no mesmo chão, cada um com a sua legenda.
    const pet = SIL[key] ?? key, cm = pet[0] * 500, [who, tag, aloud] = cm > 70 ? ["pessoa", "Pessoa: 1,70 m", "uma pessoa de 1,70 metro"] : cm > 3.5 ? ["mao", "Mão: 18 cm", "uma mão de 18 centímetros"] : ["dedo", "Dedo: 1,6 cm", "a ponta de um dedo, de 1,6 centímetro de largura"], ref = SIL[who], mine = dim + " " + what;
    const compare = h => { const regua = type("regua"), medida = type("medida", big ? 13.5 : 13), a = wide(tag, regua), b = wide(mine, medida), between = roomy ? 22 : 10, stacked = a + b + between > inner, leg = Math.ceil(medida.size * 1.25), art = h - (stacked ? 2 : 1) * leg - 6;
      let s = Math.min(art / Math.max(ref[0] * ref[2], pet[0] * pet[2]), inner / 2 / ref[0] / ref[1]); const w = z => stacked ? [ref[0] * ref[1] * z, pet[0] * pet[1] * z] : [Math.max(a, ref[0] * ref[1] * z), Math.max(b, pet[0] * pet[1] * z)]; while (w(s)[0] + w(s)[1] + between > inner && s > 1e-4) s *= 0.97;
      const [wa, wb] = w(s), x0 = (inner - wa - wb - between) / 2, ca = x0 + wa / 2, cb = x0 + wa + between + wb / 2, put = (d, [z, aw, ah], id, mid, color) => { const path = Path(id === "dedo" ? DEDO : once(id, () => smooth(shapes[id] ?? pet[3]))), x = mid - z * s * aw / 2, y = art - z * s * ah; [[1, fade("#000000", 0.24)], [0, color]].forEach(([low, c]) => d.translate((x + low * 0.5) * 10, (y + low) * 10, () => d.scale(z * s * 10, z * s * 10, Offset(0, 0), () => d.drawPath({ path, color: c })))); };
      return Canvas(M.size(inner, h).semantics({ contentDescription: `${name}, ${mine}, ao lado de ${aloud}` }), { viewport: [inner * 10, h * 10] }, d => { put(d, ref, who, ca, white(0.95)); put(d, pet, SIL[key] ? key : name, cb, GOLD);
        if (stacked) { ink(d, mine, (inner - b) / 2, art + 6 + leg * 0.8, medida, shade); ink(d, tag, (inner - a) / 2, art + 6 + leg * 1.8, regua, shade); } else { ink(d, tag, ca - a / 2, art + 6 + leg * 0.8, regua, shade); ink(d, mine, cb - b / 2, art + 6 + leg * 0.8, medida, shade); } }); };
    // Quando não cabe tudo, a escala termina na dobra e "onde vive" vem ao rolar.
    const least = (roomy ? 54 : 78) * Math.min(fs, 1.2), seen = Math.floor(gh - pad - head - g2 - high(factLines, fato) - g3 - 6), tall = Math.round(free >= least ? Math.min(free, 150) : seen >= least * 0.86 ? Math.min(seen, 130) : least * 1.2), under = (m, node) => Box(M.padding({ top: m }), node);
    const sheet = Column(M.size(gw, gh).padding({ start: left, end: right, top: pad, bottom: 0 }), words(nameLines, nome, inner, shade), tight ? null : [gap(g1), science], LazyColumn(M.weight(1).fillMaxWidth(),
      tight ? item({ key: "latim" }, under(2, science)) : null, item({ key: "fato" }, under(tight ? 5 : g2, words(factLines, fato, inner, shade))), item({ key: "tamanho" }, under(g3, compare(tall))),
      item({ key: "onde" }, Column(M.padding({ top: g3, bottom: pad }), words(["ONDE VIVE"], rotulo, inner, shade, "Onde vive"), gap(g4), words(whereLines, onde, inner, shade)))));
    const over = beside ? Row(M.fillMaxWidth(), photo, Spacer(M.width(10)), sheet) : [photo, gap(room), sheet];
    return Surface({ color: Brush.verticalGradient(sky), contentColor: INK }, Box(M.fillMaxSize(), Box(M.size(W, H).clip(WidgetCornerShape), scenery(W, H, bioma), pane(glass), near(false, glass), dust()),
      bare ? null : Box(M.fillMaxWidth().height(Math.min(H * 0.34, 96)).background(Brush.verticalGradient([fade(DEEP, 0.5), fade(DEEP, 0.32), fade(DEEP, 0)]))), Column(M.fillMaxSize().padding({ horizontal: E, top: E }), bare ? null : Box(M.height(hh), header()), over)));
  },
};
