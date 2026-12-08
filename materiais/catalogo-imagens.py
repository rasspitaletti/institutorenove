# Uma imagem por procedimento, tirada do catálogo (PDF) e do Drive. Só recorte e redimensionamento.
from PIL import Image, ImageOps
import os, glob
P = 'materiais/pdf-imagens/'; S = 'site/img/proc/'; os.makedirs(S, exist_ok=True)
def half(f, side):  # montagens de antes/depois: usa só o "depois"
    im = Image.open(P + f).convert('RGB'); w, h = im.size
    return im.crop((w // 2, 0, w, h)) if side == 'r' else im.crop((0, h // 2, w, h))
src = {
 'harmonizacao-facial': Image.open('site/img/ad/harmonizacao-depois.webp'),
 'preenchimento-labial': Image.open('materiais/originais/drive/1.png').crop((0, 400, 1080, 930)),
 'rinomodelacao': half('p02_x937.jpeg', 'b'), 'mandibula-queixo': 'p03_x978.png', 'preenchimento-malar': 'p04_x1011.png',
 'bigode-chines': 'p03_x973.png', 'sorriso-harmonico': 'p09_x1219.png', 'rugas-expressao': 'p04_x1017.png',
 'protocolo-rejuvenescimento': 'p10_x1256.jpeg', 'bioestimulador': 'p21_x1684.png', 'skinbooster': 'p21_x1690.png',
 'fios-pdo': 'p22_x1724.png', 'radiofrequencia': 'p11_x1301.jpeg', 'endolaser-papada': half('p06_x1093.jpeg', 'r'),
 'lipo-enzimas-papada': 'p07_x1140.png', 'laser-co2': 'p11_x1307.jpeg', 'microagulhamento': 'p08_x1186.png',
 'peeling-mar-morto': 'p08_x1192.png', 'peeling-hollywood': 'p18_x1577.jpeg', 'limpeza-de-pele': 'p18_x1571.png',
 'vasinhos': 'p20_x1648.jpeg', 'depilacao-laser': 'p15_x1454.jpeg', 'sobrancelha': (lambda im: im.crop((int(im.width*.1), int(im.height*.05), int(im.width*.9), int(im.height*.78))))(Image.open(glob.glob(P + 'p13_x1377.*')[0])),
 'brow-lamination': 'p13_x1383.jpeg', 'lash-lift': 'p14_x1414.jpeg', 'hidragloss': 'p14_x1420.jpeg',
 'endolaser-gordura': half('p06_x1099.jpeg', 'r'), 'lipo-enzimas': 'p07_x1146.png', 'criolipolise': 'p15_x1460.jpeg',
 'celulite': 'p19_x1608.jpeg', 'estrias': 'p19_x1614.jpeg', 'drenagens': 'p17_x1531.jpeg', 'drenagem-pos': 'p12_x1346.jpeg',
 'massagens': 'p17_x1537.jpeg', 'ventosaterapia': 'p12_x1340.jpeg', 'head-spa': 'p16_x1494.jpeg', 'intradermoterapia': 'p20_x1654.jpeg',
}
for n, f in src.items():
    if isinstance(f, str): f = Image.open(glob.glob(P + f.rsplit('.', 1)[0] + '.*')[0])  # extensão varia
    im = f.convert('RGB')
    ImageOps.fit(im, (600, 450), Image.LANCZOS, centering=(0.5, 0.4)).save(f'{S}{n}.webp', quality=78, method=6)
print(len(src))
