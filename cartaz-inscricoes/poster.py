import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1080, 1350
F = '/usr/share/fonts/opentype/inter/'
def f(n, s): return ImageFont.truetype(F + n, s)
CARVAO = (28, 26, 24); LARANJA = (184, 80, 30); AMBAR = (46, 196, 182); OSSO = (242, 234, 220); CINZA = (110, 104, 98)

def ctext(d, y, t, font, fill, sp=0):
    if sp:
        w = sum(d.textlength(c, font=font) for c in t) + sp * (len(t) - 1)
        x = (W - w) / 2
        for c in t:
            d.text((x, y), c, font=font, fill=fill); x += d.textlength(c, font=font) + sp
    else:
        w = d.textlength(t, font=font); d.text(((W - w) / 2, y), t, font=font, fill=fill)

im = Image.new('RGBA', (W, H), CARVAO + (255,))
glow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(glow)
g.ellipse((-200, 900, 1280, 1900), fill=LARANJA + (120,))
im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(160)))
beam = Image.new('RGBA', (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(beam)
bd.polygon([(W/2-70, 180), (W/2+70, 180), (W/2+330, 900), (W/2-330, 900)], fill=AMBAR + (70,))
bd.rectangle((W/2-40, 180, W/2+40, 900), fill=(200, 255, 245, 80))
im.alpha_composite(beam.filter(ImageFilter.GaussianBlur(70)))
d = ImageDraw.Draw(im)

logo = Image.open(sys.argv[1]).convert('RGBA'); logo.thumbnail((110, 152), Image.LANCZOS)
im.alpha_composite(logo, ((W - logo.width) // 2, 70))

ctext(d, 270, 'Encontro com Deus para', ImageFont.truetype('/usr/share/fonts/truetype/freefont/FreeSerifBoldItalic.ttf', 64), AMBAR)
ctext(d, 345, 'HOMENS', f('InterDisplay-Black.otf', 230), OSSO)
d.rectangle((W/2-60, 640, W/2+60, 646), fill=LARANJA)
ctext(d, 690, 'INSCRIÇÕES ABREM EM', f('Inter-SemiBold.otf', 40), OSSO, sp=4)
ctext(d, 745, '1º DE JANEIRO', f('InterDisplay-Black.otf', 120), LARANJA)

cols = [('50', 'VAGAS'), ('R$ 200', 'INVESTIMENTO'), ('18+', 'ANOS')]
cw = 320; x0 = (W - cw * 3) / 2; y = 960
for i, (a, b) in enumerate(cols):
    cx = x0 + cw * i + cw / 2
    fa = f('InterDisplay-Black.otf', 74); fb = f('Inter-SemiBold.otf', 26)
    d.text((cx - d.textlength(a, font=fa) / 2, y), a, font=fa, fill=OSSO)
    d.text((cx - d.textlength(b, font=fb) / 2, y + 108), b, font=fb, fill=AMBAR)
    if i: d.line((x0 + cw * i, y + 10, x0 + cw * i, y + 140), fill=CINZA, width=2)

ctext(d, 1230, 'VAGAS LIMITADAS  ·  GARANTA A SUA', f('Inter-Bold.otf', 28), OSSO, sp=3)
im.convert('RGB').save(sys.argv[2], quality=95)

# paleta
P = Image.new('RGB', (1080, 420), OSSO); pd = ImageDraw.Draw(P)
sw = [(CARVAO, 'Carvão', '#1C1A18'), (LARANJA, 'Laranja Queimado', '#B8501E'), (AMBAR, 'Turquesa Elétrico', '#2EC4B6'), (OSSO, 'Osso', '#F2EADC')]
for i, (c, n, h) in enumerate(sw):
    x = 40 + i * 255; pd.rectangle((x, 40, x + 235, 280), fill=c, outline=(200, 190, 175))
    pd.text((x, 300), n, font=f('Inter-Bold.otf', 30), fill=CARVAO)
    pd.text((x, 345), h, font=f('Inter-Medium.otf', 26), fill=CINZA)
P.save(sys.argv[3], quality=95)
