# Gera os pares de antes e depois do site. Só recorte, alinhamento geométrico e redimensionamento:
# cor, luz e pele ficam como no original, para não alterar o resultado.
import numpy as np, cv2
from PIL import Image, ImageOps, ImageFilter
import pillow_heif; pillow_heif.register_heif_opener()
O='materiais/originais/'; S='site/img/ad/'
import os; os.makedirs(S, exist_ok=True)
W=900

def save(a, b, name, ratio=4/5):
    w = min(a.width, b.width); h = int(w / ratio)
    def fit(im):
        im = ImageOps.fit(im, (w, min(h, im.height) if im.height < h else h), Image.LANCZOS)
        return im.resize((W, int(W / ratio)), Image.LANCZOS)
    fit(a).save(f'{S}{name}-antes.webp', quality=80, method=6)
    fit(b).save(f'{S}{name}-depois.webp', quality=80, method=6)

def split(path):
    # montagem lado a lado com moldura branca: acha as colunas/linhas não brancas
    im = Image.open(path).convert('RGB'); a = np.asarray(im).astype(int)
    nonwhite = (a.min(axis=2) < 235)
    cols = nonwhite.mean(axis=0) > 0.5; rows = nonwhite.mean(axis=1) > 0.5
    xs = np.where(cols)[0]; ys = np.where(rows)[0]
    gaps = np.where(np.diff(xs) > 5)[0]
    mid = len(xs)//2 if not len(gaps) else gaps[np.argmin(abs(xs[gaps] - im.width/2))]
    l = (xs[0], ys[0], xs[mid] + 1, ys[-1] + 1); r = (xs[mid + 1], ys[0], xs[-1] + 1, ys[-1] + 1)
    return im.crop(l), im.crop(r)

def align(before, after):
    # alinha o "depois" ao "antes" (rotação, escala e deslocamento) para a transição não pular
    g1 = cv2.cvtColor(np.asarray(before), cv2.COLOR_RGB2GRAY); g2 = cv2.cvtColor(np.asarray(after), cv2.COLOR_RGB2GRAY)
    orb = cv2.ORB_create(4000); k1, d1 = orb.detectAndCompute(g1, None); k2, d2 = orb.detectAndCompute(g2, None)
    m = sorted(cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True).match(d2, d1), key=lambda x: x.distance)[:400]
    src = np.float32([k2[x.queryIdx].pt for x in m]); dst = np.float32([k1[x.trainIdx].pt for x in m])
    M, inl = cv2.estimateAffinePartial2D(src, dst, method=cv2.RANSAC, ransacReprojThreshold=4)
    print('  inliers', int(inl.sum()), 'de', len(m))
    if inl.sum() < 25: return after  # pouca correspondência: mantém a foto como está
    out = cv2.warpAffine(np.asarray(after), M, before.size, borderMode=cv2.BORDER_REPLICATE)
    return Image.fromarray(out)

def heic(f): 
    im = ImageOps.exif_transpose(Image.open(O + 'drive/' + f)).convert('RGB'); im.thumbnail((1600, 1600)); return im

collages = {'labios': '0005EB2E-COLLAGE.jpg', 'nariz': '2101E4D3-COLLAGE.jpg', 'bigode-chines': 'DAE8F2D6-COLLAGE.jpg',
            'rugas-olhos': 'F3D00430-COLLAGE.jpg', 'olheiras': 'D539E44F-COLLAGE.jpg'}
for n, f in collages.items():
    a, b = split(O + 'drive/' + f); print(n); b = align(a, b); save(a, b, n, a.width / a.height)

for n, (fa, fb) in {'labios-2': ('IMG_5285.HEIC', 'IMG_5291.HEIC')}.items():
    a = heic(fa); b = align(a, heic(fb)); print(n); save(a, b, n, 3/4)

# montagens de antes e depois que já estão no catálogo (PDF)
a, b = split('materiais/pdf-imagens/p09_x1225.jpeg'); save(a, b, 'harmonizacao', a.width / a.height)

# Barriga: print de celular enviado ao Drive (IMG-20261208-WA0003.jpg); fotos lado a lado com divisória branca em x=292-296
im = Image.open('materiais/originais/drive/IMG-20261208-WA0003.jpg').convert('RGB')
for nome, box in (('antes', (0, 497, 291, 780)), ('depois', (297, 497, 589, 780))):
    c = im.crop(box); c = c.resize((640, int(c.height * 640 / c.width)), Image.LANCZOS)
    c.filter(ImageFilter.UnsharpMask(radius=1.5, percent=40, threshold=2)).save(f'site/img/ad/barriga-{nome}.webp', quality=82, method=6)

# Harmonização (casos marcados pela Dra. nos prints de 09/12/2026). Montagens prontas da clínica:
# recorte de cada foto abaixo da etiqueta ANTES/DEPOIS (o site põe as suas), em 4:5.
D = O + 'drive/'
for n, f, l, r in [('harm-facial-1', '04A7BACD-CB05-4D3F-B8DC-44CC4C708E87.png', (0, 150, 538, 822), (548, 150, 1086, 822)),
                   ('harm-facial-2', '8E682695-365C-42D8-833E-40A389BC81EA.png', (0, 140, 538, 812), (548, 140, 1086, 812)),
                   ('harm-facial-3', '8B529413-6126-4B57-8AF8-B5FD54F7481B.png', (22, 255, 535, 896), (553, 255, 1066, 896)),
                   ('harm-facial-4', '43688D96-716C-4BA8-8BD7-9AAB7703DBF5.png', (18, 250, 532, 893), (558, 250, 1068, 893))]:
    im = Image.open(D + f).convert('RGB'); a, b = im.crop(l), im.crop(r); print(n); b = align(a, b); save(a, b, n)
# glúteo: original empilhado; ordem confirmada: baixo (biquíni) = antes, cima (curativos) = depois
g = Image.open(D + '5e1a0bf1-bd67-4f02-9b52-d063f9e79dff.jpg').convert('RGB'); assert g.size == (960, 1280)
a, b = g.crop((0, 640, 960, 1280)), g.crop((0, 0, 960, 640)); print('harm-glutea'); b = align(a, b); save(a, b, 'harm-glutea', 3/2)  # paisagem: o site muda a proporção do comparador (data-proporcao)
