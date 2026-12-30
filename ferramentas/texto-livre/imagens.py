# Tira do caminho das letras os elementos de primeiro plano da esquerda.
# Bioma 10: a esponja-de-vidro desce no próprio cenário (e no vidro e no recorte). Bioma 1: a ponta da folha encolhe para dentro da margem. Bioma 11: sai o talo que passava sob "onde vive".
import sys, numpy as np, cv2
from PIL import Image
R = sys.argv[1] + '/'; OUT = sys.argv[2] + '/'
def tiles():
    S = np.zeros((1536, 1024, 3), np.uint8)
    for i in range(6):
        c, r = i % 2, i // 2; x, y = max(0, c * 512 - 8), max(0, r * 512 - 8); t = np.asarray(Image.open(f'{R}partes-v2/bioma-10-vertical-{i+1}.jpg').convert('RGB')); S[y:y + t.shape[0], x:x + t.shape[1]] = t
    return S
S = tiles(); H, W = S.shape[:2]
POLY = np.array([(66,995),(69,980),(75,976),(86,977),(100,980),(113,986),(125,996),(133,1005),(136,1012),(131,1018),(126,1030),(120,1045),(113,1060),(106,1075),(100,1090),(94,1105),(88,1120),(82,1140),(76,1165),(73,1190),(70,1205),(60,1215),(45,1220),(40,1205),(40,1180),(39,1150),(41,1120),(44,1090),(50,1065),(57,1040),(62,1015)])
DX, DY = -24, 116
m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [POLY * 8], 255, cv2.LINE_AA, 3); al = cv2.GaussianBlur(cv2.dilate(m, np.ones((3, 3))), (0, 0), .8).astype(np.float32) / 255
yy = np.arange(H)[:, None]; al *= np.clip((1222 - yy) / 30, 0, 1)          # a base se perde na rocha
# 1. o cenário sem a esponja: a textura da encosta vizinha, à direita, com a cor e a luz do lugar
hole = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25))); hole[1186:] = 0
shift = lambda dx, dy: cv2.warpAffine(S, np.float32([[1, 0, -dx], [0, 1, -dy]]), (W, H), borderMode=cv2.BORDER_REFLECT).astype(np.float32)
t = np.clip((yy - 1068) / 24, 0, 1)[..., None].astype(np.float32); near = shift(108, -26) * (1 - t) + shift(116, -122) * t
bl = lambda x, g: cv2.GaussianBlur(x, (0, 0), g)
w0 = (hole == 0).astype(np.float32); w0[1062:1225, 108:182] = 0; w0[1165:1250, :130] = 0      # a cor do entorno não conta as outras esponjas nem as raízes claras
amb = bl(S.astype(np.float32) * w0[..., None], 22) / np.maximum(bl(w0, 22), 1e-5)[..., None]
fill = amb + (near - bl(near, 16)); q = np.maximum(bl(hole.astype(np.float32) / 255, 3), cv2.erode(hole, np.ones((9, 9))) / 255.)[..., None]
N = np.clip(S * (1 - q) + fill * q, 0, 255).astype(np.uint8)
# 2. a esponja no lugar novo, com sombra de contato na rocha
A = np.float32([[1, 0, DX], [0, 1, DY]]); mv = lambda a: cv2.warpAffine(a, A, (W, H))
a2 = mv(al)[..., None]; rgb = mv(S).astype(np.float32)
sh = np.zeros((H, W), np.float32); cv2.ellipse(sh, (48, 1322), (38, 12), 0, 0, 360, .45, -1); sh = cv2.GaussianBlur(sh, (0, 0), 7)[..., None]
C = N * (1 - sh) * (1 - a2) + rgb * a2; C = np.clip(C, 0, 255).astype(np.uint8)
for i, n in ((2, '3b'), (4, '5b')):
    c, r = i % 2, i // 2; x, y = max(0, c * 512 - 8), max(0, r * 512 - 8); Image.fromarray(C[y:min(H, r * 512 + 520), x:min(W, c * 512 + 520)]).save(f'{OUT}partes-v2/bioma-10-vertical-{n}.jpg', quality=93, subsampling=0)
Image.fromarray(C).save('/home/claude/teste/cena10.png')
# 3. a imagem de camadas: vidro desfocado sem a esponja e o recorte novo
T = np.asarray(Image.open(R + 'camadas-b/bioma-10-v.png').convert('RGBA')).copy(); bg = T[:300, :200, :3].astype(np.float32)
nb = cv2.resize(cv2.GaussianBlur(N.astype(np.float32), (0, 0), 4.14), (200, 300), interpolation=cv2.INTER_AREA)
z = np.zeros((H, W), np.float32); z[940:1370, :170] = 1; z = cv2.GaussianBlur(z, (0, 0), 12); z = cv2.resize(z, (200, 300), interpolation=cv2.INTER_AREA)[..., None]; bg = bg * (1 - z) + nb * z; T[:300, :200, :3] = np.clip(bg, 0, 255)
gx = np.clip((np.arange(W) - 42) / 8, 0, 1)[None].astype(np.float32); ins = np.clip((np.arange(W) - 78) / 3, 0, 1)[None].astype(np.float32)
a = a2[..., 0] * gx; s = cv2.GaussianBlur(cv2.warpAffine(a2[..., 0], np.float32([[1, 0, -4], [0, 1, 6]]), (W, H)), (0, 0), 4) * .275 * ins; oa = a + s * (1 - a); col = rgb / 255 * (a / np.maximum(oa, 1e-6))[..., None]
X, Y, w, h = 42, 974 + DY, 76, 240; T[:h + 3, 203:203 + 79] = 0; spr = np.dstack([col, oa])[Y:Y + h, X:X + w]; T[:h, 203:203 + w] = np.clip(spr * 255 + .5, 0, 255); Image.fromarray(T).save(OUT + 'camadas-b/bioma-10b-v.png')
print('esponja:', [X, Y, w, h, 203, 0, 50 + DX, 1212 + DY])
# do vidro (x 78) para dentro, o recorte encolhe: continua ligado ao cenário na borda, mas para antes das letras
def encolhe(T, px, py, x, w, h, q):
    f = T[py:py + h, px:px + w].astype(np.float32); f[..., :3] *= f[..., 3:] / 255
    u = np.arange(w, dtype=np.float32) + x; u = np.where(u > 78, 78 + (u - 78) / q, u) - x
    g = cv2.remap(cv2.copyMakeBorder(f, 0, 0, 0, 90, cv2.BORDER_CONSTANT), np.repeat(u[None], h, 0), np.repeat(np.arange(h, dtype=np.float32)[:, None], w, 1), cv2.INTER_LINEAR); g[..., :3] /= np.maximum(g[..., 3:] / 255, 1e-6); T[py:py + h, px:px + w] = np.clip(g + .5, 0, 255)
# bioma 1: a folha da esquerda
T = np.asarray(Image.open(R + 'camadas-b/bioma-01-v.png').convert('RGBA')).copy(); encolhe(T, 483, 0, 62, 76, 118, .64); Image.fromarray(T).save(OUT + 'camadas-b/bioma-01b-v.png')
# bioma 11: o capim da esquerda, sem o talo baixo da direita
T = np.asarray(Image.open(R + 'camadas-b/bioma-03b-v.png').convert('RGBA')).copy(); px, py, w, h = 203, 0, 110, 276; yy, xx = np.mgrid[0:h, 0:w]; k = np.clip((116 - (xx + 83)) / 5, 0, 1); k = np.where(yy + 1260 > 1440, k, 1); T[py:py + h, px:px + w, 3] = T[py:py + h, px:px + w, 3] * k; encolhe(T, px, py, 83, w, h, .7); Image.fromarray(T).save(OUT + 'camadas-b/bioma-03bb-v.png')
