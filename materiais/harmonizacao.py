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
# corta as laterais (parede vazia) para as fotos ficarem maiores no celular
topo, base = g.crop((130, 0, 830, 640)), g.crop((130, 640, 830, 1280))
# ordem confirmada em 09/12/2026: foto de baixo (biquíni) = antes; foto de cima (curativos) = depois
ANTES, DEPOIS = base, topo
ANTES.save(S + 'glutea-antes.webp', quality=82, method=6)
DEPOIS.save(S + 'glutea-depois.webp', quality=82, method=6)
