# Tira os elementos do caminho do texto mudando a POSIÇÃO deles no próprio cenário: o texto e as silhuetas não mudam.
# Bioma 4: as espigas descem. Bioma 9: o coral e a pedra descem. Bioma 1: a folha baixa do canto vai para a direita e para baixo.
# Bioma 3: o capim é recortado de novo, com hastes contínuas. Só cria arquivos novos.
import sys, json, numpy as np, cv2
from PIL import Image
R, OUT = sys.argv[1] + '/', sys.argv[2] + '/'; H, W = 1536, 1024; PX = 946; PY = 1496   # bordas direita e de baixo do painel, no cenário
f32 = np.float32; G = lambda a, s: cv2.GaussianBlur(a, (0, 0), s); yy, xx = np.mgrid[0:H, 0:W].astype(f32)
def cena(b):
    S = np.zeros((H, W, 3), np.uint8)
    for i in range(6):
        c, r = i % 2, i // 2; x, y = max(0, c * 512 - 8), max(0, r * 512 - 8); t = np.asarray(Image.open(f'{R}partes-v2/bioma-{b}-vertical-{i+1}.jpg').convert('RGB')); S[y:y + t.shape[0], x:x + t.shape[1]] = t
    return S
def salva(b, S, C):
    n = []
    for i in range(6):
        c, r = i % 2, i // 2; q = np.s_[max(0, r * 512 - 8):min(H, r * 512 + 520), max(0, c * 512 - 8):min(W, c * 512 + 520)]
        if (S[q] != C[q]).any(): Image.fromarray(C[q]).save(f'{OUT}partes-v2/bioma-{b}-vertical-{i+1}b.jpg', quality=93, subsampling=0); n.append(i)
    Image.fromarray(C).save(f'/home/claude/teste/cena{b}.png'); return n
def poly(ps, s=.8):
    m = np.zeros((H, W), np.uint8)
    for p in ps: cv2.fillPoly(m, [np.int32(np.array(p) * 8)], 255, cv2.LINE_AA, 3)
    return G(m.astype(f32) / 255, s)
def mv(a, dx, dy): return cv2.warpAffine(a, f32([[1, 0, dx], [0, 1, dy]]), (W, H))
def ref(S, dx, dy): return cv2.warpAffine(S, f32([[1, 0, -dx], [0, 1, -dy]]), (W, H), borderMode=cv2.BORDER_REFLECT).astype(f32)
def enche(S, hole, src, g=22, ruim=None):
    """textura de um trecho vizinho, com a cor e a luz do lugar"""
    w = 1 - np.clip(hole * 4, 0, 1)
    if ruim is not None: w = w * (1 - ruim)
    amb = G(S.astype(f32) * w[..., None], g) / np.maximum(G(w.astype(f32), g), 1e-5)[..., None]; q = np.clip(G(hole.astype(f32), 1.5) * 1.6, 0, 1)[..., None]
    return S * (1 - q) + (amb + src - G(src, 16)) * q
def camada(b): return np.asarray(Image.open(f'{R}camadas-b/bioma-{b}-v.png').convert('RGBA')).copy()
def vidro(T, N, z):
    """refaz o fundo desfocado só na região z"""
    z = cv2.resize(G(z.astype(f32), 10), (200, 300), interpolation=cv2.INTER_AREA)[..., None]; nb = cv2.resize(G(N.astype(f32), 4.14), (200, 300), interpolation=cv2.INTER_AREA); T[:300, :200, :3] = np.clip(T[:300, :200, :3] * (1 - z) + nb * z, 0, 255)
def recorte(rgb, al, luz, forca, z):
    """elemento com sombra de contato, até 34 pontos além do vidro"""
    d = np.maximum(xx - PX, yy - PY); al = al * np.clip((34 - d) / 6, 0, 1); ins = np.clip((3 - d) / 3, 0, 1)
    s = G(mv(al, luz[0] * z, luz[1] * z), 1.3 * z / .4167) * forca * 1.25 * ins; oa = al + s * (1 - al); return np.dstack([rgb * (al / np.maximum(oa, 1e-6))[..., None], oa])
def corta(F):
    ys, xs = np.where(F[..., 3] > .012); x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1; return int(x0), int(y0), np.clip(F[y0:y1, x0:x1] * [255] * 1 if 0 else np.dstack([F[y0:y1, x0:x1, :3], F[y0:y1, x0:x1, 3:] * 255]) + .5, 0, 255).round().astype(np.uint8)
J = {}
# ---- bioma 4: espigas 145 pontos mais baixas
D4 = 145; S = cena('04')
L4 = [[(852,949),(870,947),(890,950),(905,957),(917,972),(925,988),(935,1015),(945,1035),(957,1060),(967,1090),(980,1120),(988,1145),(996,1180),(1003,1215),(1010,1260)],[(874,996),(890,1002),(905,1010),(920,1017),(937,1032),(950,1052),(960,1075),(970,1100),(981,1130),(990,1165),(997,1200)]]
b = np.zeros((H, W), np.uint8)
for l in L4: cv2.polylines(b, [np.int32(l)], False, 255, 13, cv2.LINE_AA); cv2.polylines(b, [np.int32(l[:5])], False, 255, 20, cv2.LINE_AA)
b = b.astype(f32) / 255; lum = S.astype(f32) @ f32([.5, .4, .1]) / 255; rid = np.clip((G(lum, .8) - G(lum, 6)) / .07, 0, 1); al = G(np.maximum(rid * b, 0), .5) * np.clip((1235 - yy) / 40, 0, 1)
hole = b * np.clip((1235 - yy) / 40, 0, 1); N = enche(S, hole, ref(S, -46, 24), 14); a2 = mv(al, 0, D4)[..., None]; C = np.clip(N * (1 - a2) + mv(S, 0, D4).astype(f32) * a2, 0, 255).round().astype(np.uint8); C[:, :800] = S[:, :800]
J['04'] = salva('04', S, C); T = camada('04'); z = np.zeros((H, W), f32); z[930:1250, 850:] = 1; vidro(T, N, z); Image.fromarray(T).save(OUT + 'camadas-b/bioma-04c-v.png')
# ---- bioma 9: coral 95 e pedra 64 pontos mais baixos
S = cena('09'); DC, DP = 95, 64
CORAL = [(846,1029),(850,1024),(858,1026),(869,1031),(876,1033),(874,1026),(869,1015),(864,1006),(863,999),(870,997),(878,1001),(884,1010),(889,1009),(889,1002),(893,1000),(899,1005),(901,1014),(897,1021),(890,1024),(896,1030),(902,1034),(905,1027),(912,1027),(914,1022),(910,1012),(903,1005),(904,995),(911,990),(918,994),(923,1001),(924,990),(921,985),(911,985),(901,982),(898,977),(906,977),(916,979),(922,979),(918,968),(917,962),(923,958),(931,961),(935,971),(941,976),(940,968),(945,965),(954,968),(958,974),(960,963),(958,954),(964,948),(972,952),(975,962),(986,964),(992,958),(994,948),(1001,945),(1008,950),(1008,962),(1006,970),(1014,970),(1024,962),(1024,1058),(1000,1057),(985,1060),(968,1063),(950,1068),(935,1070),(922,1080),(910,1076),(900,1068),(893,1058),(882,1055),(873,1047),(858,1042),(849,1036)]
TOPO = [(505,1500),(520,1492),(540,1480),(560,1468),(580,1457),(600,1446),(620,1436),(640,1425),(660,1414),(680,1406),(695,1398),(720,1390),(745,1382),(765,1373),(790,1367),(812,1360),(830,1350),(850,1342),(875,1333),(900,1324),(920,1320),(945,1315),(970,1312),(1000,1311),(1024,1312)]
ca = poly([CORAL + [] ]); cheio = cv2.dilate(poly([[(840,1035),(858,985),(900,955),(960,930),(1024,930),(1024,1085),(915,1092),(880,1065)]]), np.ones((5, 5)))
tt = np.clip((yy - 1000) / 22, 0, 1)[..., None]; N = enche(S, cheio, ref(S, -118, -74) * (1 - tt) + ref(S, -200, -6) * tt, 20)
# a cerejeira de fundo estica 64 pontos para baixo, sem emenda, e a pedra vem por cima
cx = np.array([p[0] for p in TOPO], f32); cy = np.array([p[1] for p in TOPO], f32); c = np.interp(np.arange(W), cx, cy).astype(f32); c[:505] = 1500 + (505 - np.arange(505)) * .62
top = c - 7; a0 = top - 150; k = (yy - a0) / (150 + DP + 14); my = np.where(yy > a0, a0 + np.clip(k, 0, 1) * 150, yy).astype(f32); st = cv2.remap(N.astype(f32), xx, my, cv2.INTER_LINEAR); esq = np.clip((np.arange(W) - 470) / 60, 0, 1)[None, :, None].astype(f32); N9 = N * (1 - esq) + st * esq
pa = np.clip(yy - c + .5, 0, 1).astype(f32); pa[:, :505] = 0; pa = G(pa, .8); p2 = mv(pa, 0, DP)[..., None]; pe = mv(S, 0, DP).astype(f32)
# o coral nasce atrás do coral-cérebro da frente, cujo topo passa por aqui
cer = np.interp(np.arange(W), [860, 900, 940, 980, 1024], [1172, 1161, 1154, 1151, 1152]).astype(f32); atras = 1 - np.clip((yy - cer - 2) / 3, 0, 1); c2 = mv(ca, 0, DC) * np.where(xx > PX - 14, atras, 1)
C = N9 * (1 - c2[..., None]) + mv(S, 0, DC).astype(f32) * c2[..., None]; C = C * (1 - p2) + pe * p2; C = np.clip(C, 0, 255).round().astype(np.uint8); J['09'] = salva('09', S, C)
T = camada('09'); z = np.zeros((H, W), f32); z[(yy > c - 20) & (yy < c + DP + 40) & (xx > 480)] = 1; vidro(T, N9, z); z = np.zeros((H, W), f32); z[925:1105, 905:] = 1; vidro(T, N9, z); Image.fromarray(T).save(OUT + 'camadas-b/bioma-09c-v.png')
# ---- bioma 1: a folha mais baixa do canto
S = cena('01'); DX, DY = 58, 36
F1 = [(814,1369),(822,1357),(838,1349),(852,1342),(864,1334),(880,1329),(905,1326),(930,1325),(950,1326),(970,1330),(985,1336),(998,1346),(1008,1358),(1018,1372),(1024,1385),(1024,1402),(1012,1393),(1000,1383),(985,1373),(968,1364),(950,1357),(930,1357),(905,1355),(880,1352),(855,1351),(838,1353),(824,1361)]
F2 = [(823,1488),(822,1470),(824,1450),(830,1430),(840,1417),(852,1403),(865,1393),(880,1386),(900,1382),(925,1381),(945,1383),(965,1385),(985,1388),(1000,1393),(1012,1400),(1024,1408),(1024,1416),(1005,1406),(988,1399),(970,1397),(950,1396),(930,1401),(915,1406),(900,1414),(885,1424),(870,1435),(855,1447),(843,1458),(835,1470),(829,1480),(826,1490)]
F3 = [(697,1492),(705,1475),(718,1458),(735,1445),(755,1436),(780,1430),(800,1431),(818,1435),(832,1440),(860,1440),(880,1447),(892,1460),(902,1478),(914,1495),(926,1512),(916,1512),(900,1493),(880,1486),(858,1484),(838,1488),(822,1500),(804,1520),(794,1536),(727,1536),(728,1520),(738,1500),(755,1483),(775,1470),(795,1462),(812,1456),(800,1452),(775,1453),(750,1459),(730,1467),(712,1479)]
fr = np.maximum(poly([F1]), poly([F2])); a3 = poly([F3]) * (1 - fr); hole = np.clip(cv2.dilate(a3, np.ones((9, 9))) , 0, 1) * (xx < 822); N = enche(S, hole, ref(S, -4, -118), 18); a4 = mv(poly([F3]), DX, DY) * (1 - fr); m4 = mv(S, DX, DY).astype(f32)
C = np.clip(N * (1 - a4[..., None]) + m4 * a4[..., None], 0, 255).round().astype(np.uint8); J['01'] = salva('01', S, C)
al = np.maximum(fr, a4); F = recorte(C.astype(f32), al, (-4, 5), .22, 1.6); x, y, s = corta(F); T = np.asarray(Image.open(R + 'camadas-b/bioma-01b-v.png').convert('RGBA')).copy(); T[0:216, 203:483] = 0; h, w = s.shape[:2]; assert w <= 279 and h <= 300, (w, h); T[:h, 203:203 + w] = s; Image.fromarray(T).save(OUT + 'camadas-b/bioma-01c-v.png'); J['1planta'] = [x, y, w, h, 203, 0, 930, 1516, 0]
# ---- bioma 3: capim com hastes contínuas
S = cena('03'); I = S.astype(f32); L = I @ f32([.55, .4, .05]) / 255; reg = np.s_[1290:1536, 730:1024]; best = np.full((H, W), -1, f32)
for t in np.arange(0, 180, 6):
    a = np.deg2rad(t); r = 15; v, u = np.mgrid[-r:r + 1, -r:r + 1].astype(f32); s = u * np.cos(a) + v * np.sin(a); n = -u * np.sin(a) + v * np.cos(a); e = np.exp(-s * s / (2 * 5.5 ** 2)); p1 = e * np.exp(-n * n / (2 * 1.0 ** 2)); q1 = e * np.exp(-n * n / (2 * 3.2 ** 2)); best = np.maximum(best, cv2.filter2D(L, -1, p1 / p1.sum() - q1 / q1.sum()))
fino = G(L, .7) - G(L, 4)
MASC = [(919,1352),(906,1337),(882,1331),(855,1338),(832,1354),(812,1376),(792,1400),(776,1430),(766,1470),(756,1536),(1024,1536),(1024,1345),(960,1362)]
m = poly([MASC], 1.2); dentro = np.maximum(np.minimum(PX - xx, PY - yy), 0)            # distância até a borda do vidro
haste = np.clip((best - .012) / .03, 0, 1) * np.clip((fino + .035) / .05, 0, 1); q = (haste * m > .28).astype(np.uint8)
_, lab, st_, _ = cv2.connectedComponentsWithStats(q, connectivity=8); ids = set(np.unique(lab[1490:, 750:])) | set(np.unique(lab[1345:, 938:])); ids.discard(0); keep = G(cv2.dilate(np.isin(lab, list(ids)).astype(f32), np.ones((3, 3))), .7); haste = haste * m * np.clip(keep * 1.3, 0, 1)
# perto da borda entra também a massa escura entre as hastes: o capim de dentro emenda com o de fora
denso = m * np.clip((L - G(L, 9) + .16 - dentro * .0062) / .07, 0, 1) * np.clip((46 - dentro) / 30, 0, 1) * np.clip((xx - 758) / 50, 0, 1); al = np.clip(np.maximum(haste, denso), 0, 1)
_, lab, st_, _ = cv2.connectedComponentsWithStats((al > .22).astype(np.uint8), connectivity=8); ok = np.zeros(len(st_), bool); ok[[i for i in np.unique(lab[1488:1500, 750:]).tolist() + np.unique(lab[1345:, 942:950]).tolist() if i]] = 1; ok |= st_[:, 4] > 90; ok[0] = 0; al *= np.clip(G(cv2.dilate(ok[lab].astype(f32), np.ones((3, 3))), .6) * 1.3, 0, 1)
w = np.clip((fino + .01) / .05, .02, 1); cor = G(I * w[..., None], 1.6) / np.maximum(G(w, 1.6), 1e-4)[..., None]; k = (np.clip((.02 - fino) / .04, 0, 1) * haste * (1 - np.clip((30 - dentro) / 20, 0, 1)))[..., None]; rgb = I * (1 - k) + cor * k
F = recorte(rgb, al, (4, 5), .22, 1.3); x, y, s = corta(F); T = camada('03'); h, w_ = s.shape[:2]; T[:, 203:] = 0; T[:h, 203:203 + w_] = s; Image.fromarray(T).save(OUT + 'camadas-b/bioma-03c-v.png'); J['3capim'] = [x, y, w_, h, 203, 0, 880, 1530, 0]
# ---- bioma 8: as duas folhas do centro ficam 5 pontos mais baixas dentro do vidro
T = camada('08'); f = T[0:85, 203:378].astype(f32); f[..., :3] *= f[..., 3:] / 255; v = np.arange(85, dtype=f32) + 1451; v = np.where(v < PY, PY - (PY - v) / .88, v) - 1451; g = cv2.remap(f, np.repeat(np.arange(175, dtype=f32)[None], 85, 0), np.repeat(v[:, None], 175, 1), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT); g[..., :3] /= np.maximum(g[..., 3:] / 255, 1e-6); T[0:85, 203:378] = np.clip(g + .5, 0, 255); Image.fromarray(T).save(OUT + 'camadas-b/bioma-08c-v.png')
json.dump(J, open('/home/claude/teste/posicoes.json', 'w')); print(J)
