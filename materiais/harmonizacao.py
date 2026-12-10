# Casos da seção "Harmonização: antes e depois", marcados pela Dra. Roselaine (prints de 09/12/2026).
# Faciais: montagens prontas (Antes à esquerda, Depois à direita), só redimensionadas.
# Glútea: original empilhado (960x1280), cortado na linha 640 em duas fotos.
from PIL import Image
O = 'materiais/originais/drive/'; S = 'site/img/harm/'
import os; os.makedirs(S, exist_ok=True)

for nome, arq in [('facial-1', '04A7BACD-CB05-4D3F-B8DC-44CC4C708E87.png'),
                  ('facial-2', '8E682695-365C-42D8-833E-40A389BC81EA.png'),
                  ('facial-3', '8B529413-6126-4B57-8AF8-B5FD54F7481B.png'),
                  ('facial-4', '43688D96-716C-4BA8-8BD7-9AAB7703DBF5.png')]:
    im = Image.open(O + arq).convert('RGB')
    im.resize((900, round(900 * im.height / im.width)), Image.LANCZOS).save(f'{S}{nome}.webp', quality=82, method=6)

g = Image.open(O + '5e1a0bf1-bd67-4f02-9b52-d063f9e79dff.jpg').convert('RGB')
assert g.size == (960, 1280)
# ordem confirmada em 09/12/2026: foto de baixo (biquíni) = antes; foto de cima (curativos) = depois
# corta as laterais (parede vazia) para as fotos ficarem maiores
antes, depois = g.crop((130, 640, 830, 1280)), g.crop((130, 0, 830, 640))

# Montagem no mesmo padrão das faciais: fundo e logo tirados da montagem 8B529413 (mesma arte da clínica)
from PIL import ImageDraw, ImageFont
modelo = Image.open(O + '8B529413-6126-4B57-8AF8-B5FD54F7481B.png').convert('RGB')
W, TOPO, FW, GAP = 1086, 110, 517, 13
fh = round(FW * 640 / 700)
logo = modelo.crop((0, 1140, W, 1448))
H = TOPO + fh + 30 + logo.height
tela = Image.new('RGB', (W, H), modelo.getpixel((540, 20)))
tela.paste(modelo.crop((0, 0, W, TOPO)), (0, 0)); tela.paste(logo, (0, H - logo.height))
d = ImageDraw.Draw(tela); fonte = ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', 38)
x0 = (W - 2 * FW - GAP) // 2
for k, (foto, rot) in enumerate([(antes, 'ANTES'), (depois, 'DEPOIS')]):
    x = x0 + k * (FW + GAP)
    m = Image.new('L', (FW, fh), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, FW - 1, fh - 1), 28, fill=255)
    tela.paste(foto.resize((FW, fh), Image.LANCZOS), (x, TOPO), m)
    d.rounded_rectangle((x, TOPO, x + FW - 1, fh + TOPO - 1), 28, outline=(201, 160, 92), width=3)
    tw = d.textlength(rot, font=fonte); px, py = x + 20, TOPO + 20
    pill = Image.new('RGB', (int(tw) + 56, 62)); pd = ImageDraw.Draw(pill)
    for c in range(pill.width):  # dourado em degradê, como nas montagens
        t = c / pill.width; pd.line((c, 0, c, 62), fill=(round(190 - 60 * t), round(145 - 50 * t), round(80 - 40 * t)))
    pm = Image.new('L', pill.size, 0); ImageDraw.Draw(pm).rounded_rectangle((0, 0, pill.width - 1, 61), 31, fill=255)
    tela.paste(pill, (px, py), pm)
    d.text((px + 28, py + 31), rot, font=fonte, fill='white', anchor='lm')
tela.resize((900, round(900 * H / W)), Image.LANCZOS).save(S + 'glutea.webp', quality=82, method=6)
print('glutea', tela.size)
