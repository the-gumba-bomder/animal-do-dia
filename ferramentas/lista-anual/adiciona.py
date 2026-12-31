#!/usr/bin/env python3
"""Lista anual do widget Animal do dia. Só usa a biblioteca padrão. Rode com python3 -I.

adiciona.py situacao            mostra o ano em preparo, quantos faltam, os cenários possíveis e as silhuetas disponíveis
adiciona.py existe NOME...      diz se um nome popular ou científico já foi usado em qualquer ano
adiciona.py foto ARQUIVO LARG   endereço da foto que o widget vai pedir ao Wikimedia Commons
adiciona.py junta novos.json    confere as fichas novas e, só se todas passarem, grava em dados/<ano>/
adiciona.py confere [ANO]       confere de novo a lista inteira do ano
adiciona.py refaz [ANO]         depois de corrigir lista.json à mão: confere e regrava os blocos que o widget lê
"""
import calendar, datetime, glob, hashlib, json, os, re, sys, unicodedata
RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); BLOCO = 12
BIOMAS = {1: 'Florestas e dossel', 2: 'Selva úmida de planície', 3: 'Savana', 4: 'Campos temperados e tocas', 5: 'Tundra, taiga e gelo', 6: 'Deserto e pedras quentes', 7: 'Picos e montanhas', 8: 'Rios, várzeas e pântanos', 9: 'Costões, manguezais e recifes', 10: 'Oceano aberto e abismo', 11: 'Cerrado'}
LIVRES = re.compile(r'^(CC0|CC BY(-SA)? \d\.\d|Public domain|PD)', re.I)
def ler(p):
    with open(p, encoding='utf8') as f: return json.load(f)
def chave(t): return re.sub(r'[^a-z]', '', unicodedata.normalize('NFD', t.lower()))
def base():
    L = []
    for f in sorted(glob.glob(f'{RAIZ}/dados/animais/[0-9][0-9].json')): L += ler(f)
    return L
def lista(ano):
    p = f'{RAIZ}/dados/{ano}/lista.json'; return ler(p) if os.path.exists(p) else []
def dias(ano): return 366 if calendar.isleap(ano) else 365
def alvo():
    """o ano a preparar: o atual, se ainda estiver incompleto, ou o seguinte. A lista de 2027 já está pronta. None: nada a fazer."""
    h = datetime.date.today().year
    return next((a for a in sorted({max(2028, h), max(2028, h + 1)}) if len(lista(a)) < dias(a)), None)
def anteriores(ano):
    """todas as fichas já usadas: 2027 e cada ano preparado, menos o ano dado"""
    L = [(2027, x[1], x[2], x[0], x[5]) for x in base()]
    for d in sorted(glob.glob(f'{RAIZ}/dados/[0-9][0-9][0-9][0-9]')):
        a = int(os.path.basename(d))
        if a != ano: L += [(a, x['nome'], x['cientifico'], x['bioma'], x['foto']['arquivo']) for x in lista(a)]
    return L
def silhuetas(): return {x[2]: x for x in base()}
def foto(arq, larg):
    n = arq.removeprefix('File:').replace(' ', '_'); n = n[0].upper() + n[1:]; h = hashlib.md5(n.encode()).hexdigest(); q = f'wikipedia/commons/{{}}{h[0]}/{h[:2]}/{n}'
    return 'https://thumb.wikimedia.org/' + q.format('thumb/') + f'/960px-{n}' if larg > 960 else 'https://upload.wikimedia.org/' + q.format('')
def linha(x, S):
    s = S[x['silhueta']['de']][7]; lado = s[2] if x['silhueta']['eixo'] == 'altura' else s[1]; f = x['foto']
    return [x['bioma'], x['nome'], x['cientifico'], x['fato'], x['onde'], foto(f['arquivo'], f['largura']), round(f['largura'] / f['altura'], 3), [float(f"{x['silhueta']['cm'] / lado:.4g}"), s[1], s[2], s[3]], x['tamanho'], x['medida']]
def erros(L, ano):
    E = []; S = silhuetas(); usados = {}
    for a, n, c, *_ in anteriores(ano): usados[chave(n)] = usados[chave(c)] = f'{n}, {a}'
    ant = lista(ano - 1); ant = ant[-1]['bioma'] if len(ant) >= dias(ano - 1) else base()[-1][0] if ano == 2028 else None
    fotos = set()
    for i, x in enumerate(L):
        e = lambda m: E.append(f"{i + 1}. {x.get('nome', '?')}: {m}")
        falta = [k for k in ('bioma', 'nome', 'cientifico', 'fato', 'onde', 'tamanho', 'medida', 'silhueta', 'foto', 'fontes') if not x.get(k)]
        if falta: e('falta ' + ', '.join(falta)); continue
        if x['bioma'] not in BIOMAS: e('bioma vai de 1 a 11')
        if x['bioma'] == ant: e('mesmo bioma do dia anterior')
        ant = x['bioma']
        for k in ('nome', 'cientifico'):
            c = chave(x[k])
            if c in usados: e(f'{x[k]} já foi usado ({usados[c]})')
        usados[chave(x['nome'])] = usados[chave(x['cientifico'])] = f"{x['nome']}, {ano}"
        if not re.fullmatch(r'[A-Z][a-z]+ [a-z-]+', x['cientifico']): e('nome científico deve ter gênero e espécie')
        for k, a, b in (('nome', 3, 31), ('fato', 50, 134), ('onde', 5, 66), ('tamanho', 3, 8), ('medida', 5, 17)):
            if not a <= len(x[k]) <= b: e(f'{k} tem {len(x[k])} letras; o painel aceita de {a} a {b}')
            if x[k] != x[k].strip() or '  ' in x[k] or '\n' in x[k]: e(f'{k} tem espaço sobrando')
        if x['fato'][-1:] != '.': e('a curiosidade termina com ponto')
        if '—' in x['fato'] + x['onde']: e('sem travessão')
        if not re.fullmatch(r'\d+(,\d+)? (mm|cm|m)', x['tamanho']): e('tamanho como "30 cm" ou "1,8 m"')
        s = x['silhueta']
        if s.get('de') not in S: e(f"silhueta {s.get('de')} não existe; use o nome científico de um animal de 2027")
        elif s.get('eixo') not in ('altura', 'largura') or not 0 < s.get('cm', 0) < 4000: e('silhueta precisa de eixo (altura ou largura) e cm')
        else:
            t, u = x['tamanho'].split(' '); cm = float(t.replace(',', '.')) * {'mm': .1, 'cm': 1, 'm': 100}[u]
            if not cm * .6 <= s['cm'] <= cm * 2.2: e(f"o desenho com {s['cm']} cm não combina com {x['tamanho']}")
        f = x['foto']; n = f.get('arquivo', '')
        if not re.search(r'\.(jpe?g|png)$', n, re.I) or re.search(r'[?%&#+"\\<>]', n): e('foto: só JPEG ou PNG, sem ? % & # + ou aspas no nome')
        if not LIVRES.match(f.get('licenca', '')): e(f"licença {f.get('licenca')} não serve")
        if not f.get('autor'): e('falta o autor da foto')
        if min(f.get('largura', 0), f.get('altura', 0)) < 500: e('foto pequena demais')
        elif not .56 <= f['largura'] / f['altura'] <= 2.4: e('foto estreita ou larga demais')
        if chave(n) in fotos: e('foto repetida')
        fotos.add(chave(n))
        if not all(str(u).startswith('https://') for u in x['fontes']): e('fontes são endereços https')
    if len(L) > dias(ano): E.append(f'{ano} tem só {dias(ano)} dias')
    if len(L) == dias(ano) and L[-1]['bioma'] == (lista(ano + 1) or [{'bioma': None}])[0]['bioma']: E.append('mesmo bioma na virada do ano')
    return E
def grava(L, ano):
    S = silhuetas(); d = f'{RAIZ}/dados/{ano}'; os.makedirs(d, exist_ok=True)
    with open(f'{d}/lista.json', 'w', encoding='utf8') as f: f.write('[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False) for x in L) + '\n]\n')
    for b in range(0, len(L), BLOCO):
        t = json.dumps([linha(x, S) for x in L[b:b + BLOCO]], ensure_ascii=False, separators=(',', ':')); assert len(t.encode()) < 22000, 'bloco grande demais'
        with open(f'{d}/{b // BLOCO:02d}.json', 'w', encoding='utf8') as f: f.write(t)
def main(a):
    if not a: sys.exit(__doc__)
    ano = alvo()
    if ano is None and a[0] in ('situacao', 'junta'): print('LISTA COMPLETA: não há nada a fazer por enquanto.'); return
    if a[0] in ('confere', 'refaz') and len(a) > 1: ano = int(a[1])
    ano = ano or max(2028, datetime.date.today().year + 1); L = lista(ano)
    if a[0] == 'situacao':
        faltam = dias(ano) - len(L); print(f'Ano em preparo: {ano}. Prontos: {len(L)} de {dias(ano)}. Faltam {faltam}.')
        ult = L[-1]['bioma'] if L else (base()[-1][0] if ano == 2028 else lista(ano - 1)[-1]['bioma'])
        print(f'O próximo animal não pode ser do bioma {ult}.'); c = {b: sum(x['bioma'] == b for x in L) for b in BIOMAS}; print('Biomas (número, nome, quantos já há):', '; '.join(f'{b} {n} {c[b]}' for b, n in BIOMAS.items()))
        print('Silhuetas (científico, nome, medida real, largura x altura do desenho em cm):')
        for x in base(): p = x[7]; print(f'  {x[2]} | {x[1]} | {x[8]} {x[9]} | {p[0] * p[1]:.3g} x {p[0] * p[2]:.3g}')
    elif a[0] == 'existe':
        U = {}
        for y, n, c, *_ in anteriores(None): U[chave(n)] = U[chave(c)] = f'{n} ({c}), {y}'
        for t in a[1:]: print(t, '->', U.get(chave(t), 'livre'))
    elif a[0] == 'foto': print(foto(a[1], int(a[2])))
    elif a[0] == 'junta':
        T = L + ler(a[1]); E = erros(T, ano)
        if E: print('NADA FOI GRAVADO:'); print('\n'.join(E)); sys.exit(1)
        grava(T, ano); print(f'Gravado em dados/{ano}: {len(T)} de {dias(ano)}.')
    elif a[0] in ('confere', 'refaz'):
        E = erros(L, ano)
        if a[0] == 'refaz' and not E: grava(L, ano)
        print('\n'.join(E) or f'{ano}: {len(L)} de {dias(ano)}, sem erros.'); sys.exit(bool(E))
    else: sys.exit(__doc__)
main(sys.argv[1:])
