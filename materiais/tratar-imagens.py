# Trata e exporta as imagens do site. Originais ficam intocados em materiais/originais.
from PIL import Image, ImageOps, ImageEnhance, ImageFilter
import sys
O='materiais/originais/'; S='site/img/'
def load(f): return ImageOps.exif_transpose(Image.open(O+f)).convert('RGB')
def crop(im, box):  # box em frações (l,t,r,b)
    w,h=im.size; return im.crop((int(box[0]*w),int(box[1]*h),int(box[2]*w),int(box[3]*h)))
def out(im,name,widths):
    for w in widths:
        c=im.copy(); c.thumbnail((w,w*3),Image.LANCZOS)
        c.save(f'{S}{name}-{w}.webp',quality=78,method=6)
    im.thumbnail((widths[-1],widths[-1]*3),Image.LANCZOS); im.save(f'{S}{name}-{widths[-1]}.jpg',quality=80,optimize=True,progressive=True)
def clinic(im):  # fotos de celular: leve brilho/contraste e nitidez, sem alterar o ambiente
    im=ImageOps.autocontrast(im,cutoff=0.5)
    im=ImageEnhance.Brightness(im).enhance(1.04)
    return im.filter(ImageFilter.UnsharpMask(radius=1.2,percent=60,threshold=3))
jobs=[
 ('drive/IMG_9389.jpeg','dra-sala',(0,0.04,1,0.86),[640,1200]),       # abertura (retrato na sala clara)
 ('drive/IMG_8921.jpeg','dra-rosto',(0.22,0.06,0.72,0.40),[480,800]),  # recorte quadrado do rosto
 ('drive/IMG_9402.jpeg','dra-sorriso',(0,0,1,0.8),[640,1100]),        # retrato principal da seção Sobre
 ('drive/IMG_9087.jpeg','dra-olhar',(0,0.02,1,0.75),[640,1000]),
 ('drive/IMG_9485.jpeg','dra-azul',(0,0.02,1,0.68),[640,1000]),
 ('drive/IMG_9223.jpeg','dra-cadeira',(0,0.06,1,0.72),[640,1000]),
]
for f,n,b,w in jobs: out(crop(load(f),b),n,w)
cl=[('whatsapp/WhatsApp Image 2026-12-08 at 10.19.04.jpeg','clinica-recepcao'),
    ('whatsapp/WhatsApp Image 2026-12-08 at 10.19.04 (1).jpeg','clinica-sala-espera'),
    ('whatsapp/WhatsApp Image 2026-12-08 at 10.19.04 (2).jpeg','clinica-atendimento')]
for f,n in cl: out(clinic(load(f)),n,[640,1100])
for n in ['logo-horizontal','logo-horizontal-claro','logo-principal']:
    Image.open(S+n+'.png').save(S+n+'.webp',quality=90,method=6)
print('ok')

# Biografia: segunda foto, Dra. de blusa azul (recorte 4:5)
out(crop(load('drive/IMG_9485.jpeg'), (0, 0.02, 1, 0.85)), 'dra-azul', [640, 1000])
# Perguntas frequentes: imagem editorial da capa do catálogo em PDF (recorte 4:5)
im = Image.open('materiais/pdf-imagens/p00_x1981.png').convert('RGB'); W, H = im.size; h = min(H, int(W * 5 / 4))
out(im.crop((0, (H - h) // 2, W, (H - h) // 2 + h)), 'faq-labios', [640])

# Ponto de coleta (Rhema Lab): fotos da sala enviadas ao Drive em 11/12/2026, sem recorte (proporção 3:4 original)
for nome, arq in [('coleta-sala', 'drive/IMG-20261211-WA0007.jpg'), ('coleta-porta', 'drive/IMG-20261211-WA0006(1).jpg')]:
    im = load(arq); im.resize((900, round(900 * im.height / im.width)), Image.LANCZOS).save(f'{S}{nome}.webp', quality=80, method=6)
