"""Portada (1080x1920) del short "¿Dónde está Charly?". BORRADOR.
Uso (desde la carpeta de trabajo, con src/v.mp4 y assets/logo.png):
    python3 portada.py portada.png
Todo lo importante va entre y=285 y y=1635, para que se vea también en el recorte 4:5 de Instagram.
La imagen final NO va al repositorio (tiene la cara de Charly y el repo es público).
"""
import subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = sys.argv[1] if len(sys.argv) > 1 else 'portada.png'
W, H = 1080, 1920
FONT = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
FONT_B = '/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf'
LIMA, NEGRO, BLANCO = (215, 255, 31), (10, 10, 10), (255, 255, 255)
T_CHARLY, T_GATO = 41.5, 4.6      # cuadros elegidos del original

def frame(t):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t), '-i', 'src/v.mp4', '-frames:v', '1',
                          '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    f = np.frombuffer(raw, np.uint8).reshape(H, W, 3).astype(np.float32)
    g = f.mean(axis=2, keepdims=True)
    f = g + (f - g) * 1.14
    f = (f - 128) * 1.08 + 128
    return Image.fromarray(np.clip(f, 0, 255).astype(np.uint8)).convert('RGBA')

def font(s, p=FONT):
    return ImageFont.truetype(p, s)

# fondo: la toma de Charly corrida hacia abajo, arriba se completa con la misma imagen desenfocada
ch = frame(T_CHARLY)
SHIFT = 250
img = ch.resize((int(W * 1.3), int(H * 1.3))).crop((int(W * 0.15), 0, int(W * 0.15) + W, H))
img = img.filter(ImageFilter.GaussianBlur(30))
img.alpha_composite(Image.new('RGBA', (W, H), (8, 8, 8, 120)))
fg = ch.copy()
m = np.ones((H, W), np.float32)
m[:140] = np.linspace(0, 1, 140)[:, None]          # borde de arriba esfumado
fg.putalpha(Image.fromarray((m * 255).astype(np.uint8)))
img.alpha_composite(fg.crop((0, 0, W, H - SHIFT)), (0, SHIFT))

# oscurecer abajo para el título
yy = np.arange(H)[:, None]
a = (np.clip((yy - 950) / 500, 0, 1) * 215).astype(np.uint8).repeat(W, 1)
grad = np.zeros((H, W, 4), np.uint8); grad[..., 3] = a
img.alpha_composite(Image.fromarray(grad, 'RGBA'))
d = ImageDraw.Draw(img)

def center(txt, f, y, fill, stroke=0):
    b = f.getbbox(txt)
    d.text(((W - (b[2] - b[0])) // 2 - b[0], y - b[1]), txt, font=f, fill=fill,
           stroke_width=stroke, stroke_fill=(0, 0, 0))
    return y + (b[3] - b[1])

# gato en un círculo con borde lima
cat = frame(T_GATO)
cx, cy, R = 590, 1075, 250                           # zona del gato en el cuadro original
cat = cat.crop((cx - R, cy - R, cx + R, cy + R)).resize((330, 330), Image.LANCZOS)
mask = Image.new('L', (330, 330), 0); ImageDraw.Draw(mask).ellipse((0, 0, 329, 329), fill=255)
ring = Image.new('RGBA', (360, 360), (0, 0, 0, 0))
ImageDraw.Draw(ring).ellipse((0, 0, 359, 359), fill=LIMA + (255,))
ring.paste(cat, (15, 15), mask)
sh = Image.new('RGBA', (400, 400), (0, 0, 0, 0))
ImageDraw.Draw(sh).ellipse((20, 30, 380, 390), fill=(0, 0, 0, 140))
sh = sh.filter(ImageFilter.GaussianBlur(12))
GX, GY = 690, 600
img.alpha_composite(sh, (GX - 20, GY - 20)); img.alpha_composite(ring, (GX, GY))
tag_f = font(48)
tb = tag_f.getbbox('¿ÉL?')
tag = Image.new('RGBA', (tb[2] - tb[0] + 50, tb[3] - tb[1] + 34), (0, 0, 0, 0))
ImageDraw.Draw(tag).rounded_rectangle((0, 0, tag.width - 1, tag.height - 1), tag.height // 2, fill=NEGRO + (255,))
ImageDraw.Draw(tag).text((25 - tb[0], 17 - tb[1]), '¿ÉL?', font=tag_f, fill=LIMA)
img.alpha_composite(tag.rotate(8, expand=True, resample=Image.BICUBIC), (GX + 10, GY + 300))

# logo arriba a la izquierda
logo = Image.open('assets/logo.png').convert('RGBA'); logo = logo.crop(logo.getbbox())
lw = 250; logo = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS)
pill = Image.new('RGBA', (lw + 40, logo.height + 30), (0, 0, 0, 0))
ImageDraw.Draw(pill).rounded_rectangle((0, 0, pill.width - 1, pill.height - 1), 18, fill=(10, 10, 10, 190))
pill.alpha_composite(logo, (20, 15))
img.alpha_composite(pill, (50, 300))

# título
d = ImageDraw.Draw(img)
y = center('¿DÓNDE ESTÁ', font(128), 1060, BLANCO, 8) + 34
y = center('CHARLY?', font(200), y, LIMA, 10) + 46
f = font(54, FONT_B)
b = f.getbbox('SÁBADO DE GLORIAS')
pw = b[2] - b[0] + 80
d.rounded_rectangle(((W - pw) // 2, y, (W + pw) // 2, y + 96), 48, fill=LIMA)
center('SÁBADO DE GLORIAS', f, y + 22, NEGRO)
y += 96 + 28
y = center('SÁBADOS 14 A 18 H · LV7', font(46, FONT_B), y, BLANCO, 3)
print('fondo del texto', y)
assert y < 1635
img.convert('RGB').save(OUT, quality=95)
print('listo', OUT)
