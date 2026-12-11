import sys, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
W, H = 1080, 1920
FD = '/home/claude/fonts/'
CARVAO = (28, 26, 24); LAR = (184, 80, 30); TURQ = (46, 196, 182); OSSO = (242, 234, 220)
def anton(s): return ImageFont.truetype(FD + 'Anton-Regular.ttf', s)
def osw(s, w='SemiBold'):
    f = ImageFont.truetype(FD + 'Oswald%5Bwght%5D.ttf', s)
    try: f.set_variation_by_name(w)
    except Exception: pass
    return f
def script(s): return ImageFont.truetype(FD + 'CaveatBrush-Regular.ttf', s)

def blur_layer(draw_fn, r):
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); draw_fn(ImageDraw.Draw(L)); return L.filter(ImageFilter.GaussianBlur(r))

im = Image.new('RGBA', (W, H), CARVAO + (255,))
# brasa laranja no rodapé
im.alpha_composite(blur_layer(lambda d: d.ellipse((-300, 1450, 1380, 2400), fill=LAR + (150,)), 220))
# porta de luz
DX0, DX1, DY0, DY1 = 430, 650, 290, 740
im.alpha_composite(blur_layer(lambda d: d.rectangle((DX0 - 60, DY0 - 60, DX1 + 60, DY1 + 40), fill=TURQ + (170,)), 120))
im.alpha_composite(blur_layer(lambda d: d.polygon([(DX0, DY1), (DX1, DY1), (DX1 + 520, 1180), (DX0 - 520, 1180)], fill=TURQ + (95,)), 45))
im.alpha_composite(blur_layer(lambda d: d.polygon([(DX0 + 20, DY0), (DX1 - 20, DY0), (DX1 + 260, 1150), (DX0 - 260, 1150)], fill=(200, 255, 248, 40)), 40))
d = ImageDraw.Draw(im)
d.polygon([(DX0, DY0), (DX0 - 120, DY0 - 50), (DX0 - 120, DY1 + 60), (DX0, DY1)], fill=(24, 22, 20, 255))
d.line([(DX0 - 120, DY0 - 50), (DX0 - 120, DY1 + 60)], fill=TURQ + (180,), width=3)  # folha da porta
im.alpha_composite(blur_layer(lambda d: d.rectangle((DX0, DY0, DX1, DY1), fill=(225, 255, 250, 255)), 6))
im.alpha_composite(blur_layer(lambda d: d.rectangle((DX0 + 30, DY0 + 20, DX1 - 30, DY1 - 10), fill=(255, 255, 255, 255)), 18))
# poeira
random.seed(7)
def dust(d):
    for _ in range(260):
        x = random.gauss(540, 230); y = random.uniform(250, 1250); r = random.choice([1, 1, 2, 2, 3])
        d.ellipse((x - r, y - r, x + r, y + r), fill=(220, 255, 250, random.randint(40, 160)))
im.alpha_composite(blur_layer(dust, 0.8))
# vinheta
vig = Image.new('L', (W, H), 0); ImageDraw.Draw(vig).ellipse((-260, -200, W + 260, H + 200), fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(200))
dark = Image.new('RGBA', (W, H), (10, 9, 8, 255)); im = Image.composite(im, dark, vig)
# escurecer base do texto
im.alpha_composite(blur_layer(lambda d: d.rectangle((0, 1000, W, H), fill=(18, 16, 15, 150)), 120))

d = ImageDraw.Draw(im)
def ctext(y, t, font, fill, sp=0, shadow=False):
    w = sum(d.textlength(c, font=font) for c in t) + sp * (len(t) - 1); x = (W - w) / 2
    if shadow:
        sh = blur_layer(lambda dd: [dd.text((x + sum(dd.textlength(c, font=font) + sp for c in t[:i]), y + 6), c, font=font, fill=(0, 0, 0, 200)) for i, c in enumerate(t)], 14)
        im.alpha_composite(sh)
    for c in t:
        d.text((x, y), c, font=font, fill=fill); x += d.textlength(c, font=font) + sp

logo = Image.open(sys.argv[1]).convert('RGBA'); logo.thumbnail((96, 134), Image.LANCZOS)
im.alpha_composite(logo, ((W - logo.width) // 2, 120))

ctext(800, 'Encontro com Deus para', script(92), TURQ, shadow=True)
ctext(885, 'HOMENS', anton(300), OSSO, sp=4, shadow=True)
d.rectangle((W / 2 - 70, 1265, W / 2 + 70, 1271), fill=TURQ)
ctext(1295, 'INSCRIÇÕES ABREM EM', osw(44), OSSO, sp=8)
ctext(1355, '1º DE JANEIRO', anton(150), LAR, sp=2, shadow=True)

cols = [('50', 'VAGAS'), ('R$200', 'INVESTIMENTO'), ('18+', 'ANOS')]
cw = 310; x0 = (W - cw * 3) / 2; y = 1545
for i, (a, b) in enumerate(cols):
    cx = x0 + cw * i + cw / 2
    d.text((cx - d.textlength(a, font=anton(86)) / 2, y), a, font=anton(86), fill=OSSO)
    d.text((cx - d.textlength(b, font=osw(26)) / 2, y + 122), b, font=osw(26), fill=TURQ)
    if i: d.line((x0 + cw * i, y + 20, x0 + cw * i, y + 150), fill=(120, 112, 104), width=2)

# grão
random.seed(3)
noise = Image.effect_noise((W, H), 28).convert('RGBA'); noise.putalpha(18)
im.alpha_composite(noise)
im.convert('RGB').save(sys.argv[2], quality=95)
