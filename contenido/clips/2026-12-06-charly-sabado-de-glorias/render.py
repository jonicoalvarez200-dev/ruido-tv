"""Short "¿Dónde está Charly?" — Sábado de Glorias (RUIDO TV). BORRADOR.
Basado en ../2026-12-05-bomberos-yerba-buena/render.py, con los colores de RUIDO TV.
Uso (desde la carpeta de trabajo, con src/v.mp4 y assets/logo.png):
    python3 render.py salida.mp4
"""
import json, subprocess, sys, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = 'src/v.mp4'
OUT = sys.argv[1] if len(sys.argv) > 1 else 'out.mp4'
W, H, FPS = 1080, 1920, 30
DUR = 42.9
FONT = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
FONT_B = '/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf'
LIMA = (215, 255, 31)        # color de marca RUIDO TV
NEGRO = (10, 10, 10)
BLANCO = (255, 255, 255)

# ---------- subtítulos ----------
W2 = json.load(open(os.path.join(HERE, 'words.json')))
# (índice de la primera palabra, textos en pantalla). None = palabra que no se muestra.
# Sin mostrar (no se entienden bien en el audio, a confirmar con el dueño):
#   17 "para" (Whisper lo duplicó), 22-24 "mi otro cuatro", 74-76 "por la cámara".
GROUPS = [
    (0, ['TENEMOS', 'QUE', 'HACER']), (3, ['EL', 'PROGRAMA']),
    (5, ['¿DÓNDE', 'ESTÁ', 'CHARLY?']), (8, ['CHARLY,', 'VAMOS,']), (10, ['LEVANTATE,']),
    (11, ['HOY', 'VOLVIMOS,']), (13, ['VOLVIMOS,', 'VAMOS']),
    (15, ['PARÁ,', 'HERMANO,']), (17, [None]), (18, ['¿QUÉ', 'CHARLY?']), (20, ['¿QUÉ', 'CHARLY?']),
    (22, [None, None, None]), (25, ['HERMANO,']),
    (26, ['SON', 'MÁS', 'DE', 'LAS']), (30, ['6', 'DE', 'LA', 'TARDE,']),
    (34, ['VOS', 'RECIÉN', 'APARECÉS']), (37, ['EL', 'PROGRAMA']), (39, ['YA', 'TERMINÓ']),
    (41, ['A', 'LAS', 'DOS']), (44, ['ARRANCABA', 'EL', 'PROGRAMA']),
    (47, ['A', 'LAS', 'DOS']), (50, ['ARRANCABA', 'EL', 'PROGRAMA']),
    (53, ['DE', 'TODAS', 'MANERAS,']), (56, ['NO', 'IMPORTA']), (58, ['SI', 'TE', 'LO']),
    (61, ['PERDISTE', 'HOY']), (63, ['TE', 'INVITO']), (65, ['PARA', 'EL']),
    (67, ['PRÓXIMO', 'SÁBADO']), (69, ['DE', '14', 'A', '18']), (73, ['HORAS']),
    (74, [None, None, None, None]),
    (78, ['EN', 'LV7']), (80, ['RADIO', 'TUCUMÁN']), (82, ['ALLÍ', 'EN', 'LA']),
    (85, ['PRIMERA', 'EMISORA']), (87, ['DEL', 'NORTE', 'ARGENTINO']), (90, ['HACEMOS']),
    (91, ['SÁBADO', 'DE', 'GLORIAS']), (94, ['YA', 'SABÉS']), (96, ['DE', '14', 'A', '18']),
    (100, ['HORAS']), (101, ['TODOS', 'LOS', 'SÁBADOS']), (104, ['SÍ']),
    (105, ['UNA', 'CITA']), (107, ['CON', 'EL', 'RECUERDO']), (110, ['Y', 'UN', 'REGRESO']),
    (113, ['HACIA', 'EL', 'PASADO']),
]
assert sum(len(g) for _, g in GROUPS) == len(W2)
END_T = 41.75                      # aparece "TE ESPERAMOS"

chunks = []
for i0, g in GROUPS:
    toks = [[txt, W2[i0 + k][0], W2[i0 + k][1]] for k, txt in enumerate(g) if txt]
    if toks:
        chunks.append(toks)
for n, c in enumerate(chunks):
    nxt = chunks[n + 1][0][1] if n + 1 < len(chunks) else END_T
    c.append(min(nxt, c[-1][2] + 0.6, c[-1][1] + 0.8, END_T))

# ---------- movimiento ----------
# Una sola toma con cámara en mano (más un corte real a los 2,17 s).
# "Tramos": (inicio, zoom base, altura de la cara 0-1). El zoom queda fijo sobre esa altura.
BEATS = [(0.0, 1.00, 0.40), (2.1667, 1.00, 0.58), (7.35, 1.00, 0.16), (10.09, 1.10, 0.16),
         (12.25, 1.00, 0.16), (13.59, 1.10, 0.16), (17.43, 1.00, 0.16), (19.83, 1.10, 0.16),
         (23.40, 1.00, 0.35), (30.03, 1.08, 0.16), (33.95, 1.00, 0.16), (36.27, 1.10, 0.16),
         (38.51, 1.00, 0.16)]
REAL_CUTS = [2.1667]
EMPH = [2.17, 12.85, 21.87, 25.91, 30.73, 36.59, 39.41, 41.35]

def ease(x):
    x = min(max(x, 0), 1)
    return 1 - (1 - x) ** 3

def zoom_at(t):
    k = max(j for j in range(len(BEATS)) if BEATS[j][0] <= t)
    s, zb, fy = BEATS[k]
    e = BEATS[k + 1][0] if k + 1 < len(BEATS) else DUR
    z = zb + 0.05 * (t - s) / (e - s)                   # acercamiento lento
    z += 0.10 * (1 - ease((t - s) / 0.35))              # golpe de zoom al cambiar de tramo
    for p in EMPH:                                      # zoom extra en palabras clave
        if p <= t < p + 0.9:
            z += 0.05 * ease((t - p) / 0.12)
    since = min([t - c for c in REAL_CUTS if c <= t] or [99])
    return z, since, fy

# ---------- dibujo ----------
_fc = {}
def font(size, path=FONT):
    if (size, path) not in _fc:
        _fc[(size, path)] = ImageFont.truetype(path, size)
    return _fc[(size, path)]

def caption_img(toks, active):
    f, space = font(104), 26
    sizes = [f.getbbox(t[0]) for t in toks]
    widths = [b[2] - b[0] for b in sizes]
    lines, cur, cw = [], [], 0
    for j, wd in enumerate(widths):
        if cur and cw + space + wd > 940:
            lines.append(cur); cur, cw = [], 0
        cw += (space if cur else 0) + wd
        cur.append(j)
    lines.append(cur)
    lh = 124
    img = Image.new('RGBA', (1080, lh * len(lines) + 60), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for li, line in enumerate(lines):
        lw = sum(widths[j] for j in line) + space * (len(line) - 1)
        x, y = (1080 - lw) // 2, 30 + li * lh
        for j in line:
            d.text((x - sizes[j][0], y), toks[j][0], font=f, fill=LIMA if j == active else BLANCO,
                   stroke_width=11, stroke_fill=(0, 0, 0))
            x += widths[j] + space
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
    sh.putalpha(img.getchannel('A').point(lambda v: int(v * 0.55)))
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    base = Image.new('RGBA', img.size, (0, 0, 0, 0))
    base.alpha_composite(sh, (0, 8)); base.alpha_composite(img)
    return base

def badge_img(label, bigs, big_size=92):
    fl, fb = font(44, FONT_B), font(big_size)
    lb = fl.getbbox(label) if label else (0, 0, 0, 0)
    bbs = [fb.getbbox(b) for b in bigs]
    bh = big_size + 8
    w = max([lb[2] - lb[0]] + [b[2] - b[0] for b in bbs]) + 100
    h = (lb[3] - lb[1] + 22 if label else 0) + bh * len(bigs) + 56
    img = Image.new('RGBA', (w + 30, h + 30), (0, 0, 0, 0))
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((10, 18, w + 10, h + 18), 30, fill=(0, 0, 0, 120))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 0, w, h), 30, fill=NEGRO + (238,))
    d.rounded_rectangle((0, 0, 18, h), 9, fill=LIMA + (255,))
    y = 30
    if label:
        d.text((54 - lb[0], y - lb[1]), label, font=fl, fill=LIMA)
        y += lb[3] - lb[1] + 22
    for b, bb in zip(bigs, bbs):
        d.text((54 - bb[0], y - fb.getbbox('Á')[1] + 6), b, font=fb, fill=BLANCO)
        y += bh
    assert img.width <= W - 60, (bigs, img.width)
    return img

BY = 760   # altura de las placas: debajo de la cara de Charly (que está arriba del cuadro)
badges = [  # (inicio, fin, imagen, y)
    (0.20, 2.10, badge_img('RUIDO TV PRESENTA', ['SÁBADO DE GLORIAS'], 80), BY),
    (8.20, 9.95, badge_img('EL CONDUCTOR', ['CHARLY MORENO'], 84), BY),
    (10.10, 13.50, badge_img('SON MÁS DE LAS 18 H', ['¡YA TERMINÓ!']), BY),
    (13.60, 17.30, badge_img('EL PROGRAMA ARRANCA', ['A LAS 14 H']), BY),
    (19.85, 23.40, badge_img('PRÓXIMO SÁBADO', ['DE 14 A 18 H']), BY),
    (25.67, 29.95, badge_img('DESDE', ['LV7 RADIO', 'TUCUMÁN']), BY),
    (30.05, 35.90, badge_img('CON CHARLY MORENO', ['SÁBADO DE', 'GLORIAS']), BY),
    (36.27, 38.40, badge_img('TODOS LOS SÁBADOS', ['DE 14 A 18 H']), BY),
]

def endcard_img():
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    g = np.zeros((H, W, 4), np.uint8)
    yy = np.arange(H)[:, None]
    g[..., 3] = (np.clip((yy - 1000) / 450, 0, 1) * 185).astype(np.uint8).repeat(W, 1)
    img.alpha_composite(Image.fromarray(g, 'RGBA'))
    d = ImageDraw.Draw(img)
    f1 = font(130)
    for txt, y, col in [('TE', 1230, BLANCO), ('ESPERAMOS', 1380, LIMA)]:
        b = f1.getbbox(txt)
        d.text(((W - (b[2] - b[0])) // 2 - b[0], y), txt, font=f1, fill=col, stroke_width=9, stroke_fill=(0, 0, 0))
    return img
endcard = endcard_img()

# ---------- logo y cierre ----------
OUTRO = 6.5
TOTAL = DUR + OUTRO
LOGO = Image.open('assets/logo.png').convert('RGBA')
LOGO = LOGO.crop(LOGO.getbbox())
def logo_sized(w):
    return LOGO.resize((w, round(LOGO.height * w / LOGO.width)), Image.LANCZOS)
_wm = logo_sized(200)
WM = Image.new('RGBA', (_wm.width + 36, _wm.height + 28), (0, 0, 0, 0))
ImageDraw.Draw(WM).rounded_rectangle((0, 0, WM.width - 1, WM.height - 1), 16, fill=(10, 10, 10, 170))
WM.alpha_composite(_wm, (18, 14))     # fondo oscuro: el logo es blanco y las paredes del patio también
LOGO_BIG = logo_sized(700)

def outro_layers():
    L = []
    def pill(text, f, bg, fg, pad=34):
        b = f.getbbox(text)
        w, h = b[2] - b[0] + 2 * pad, b[3] - b[1] + 34
        im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        dd = ImageDraw.Draw(im)
        dd.rounded_rectangle((0, 0, w - 1, h - 1), h // 2, fill=bg)
        dd.text((pad - b[0], 17 - b[1]), text, font=f, fill=fg)
        return im
    def line(text, f, fill, stroke=0):
        b = f.getbbox(text)
        im = Image.new('RGBA', (b[2] - b[0] + 2 * stroke + 4, b[3] - b[1] + 2 * stroke + 4), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((stroke + 2 - b[0], stroke + 2 - b[1]), text, font=f, fill=fill,
                                stroke_width=stroke, stroke_fill=(0, 0, 0))
        return im
    def add(im, y, dl):
        L.append((im, (W - im.width) // 2, y, dl)); return y + im.height
    y = 150
    y = add(LOGO_BIG, y, 0.0) + 26
    y = add(line('HACEMOS RUIDO.', font(44, FONT_B), LIMA), y, 0.15) + 70
    y = add(line('SÁBADO DE', font(118), BLANCO, 6), y, 0.3) + 18
    y = add(line('GLORIAS', font(118), BLANCO, 6), y, 0.38) + 30
    y = add(line('CON CHARLY MORENO', font(50, FONT_B), LIMA, 3), y, 0.5) + 80
    y = add(pill('TODOS LOS SÁBADOS', font(46, FONT_B), LIMA + (255,), NEGRO), y, 0.65) + 26
    y = add(line('DE 14 A 18 H', font(104), BLANCO, 6), y, 0.75) + 70
    y = add(pill('LV7 RADIO TUCUMÁN', font(46, FONT_B), LIMA + (255,), NEGRO), y, 0.9) + 26
    y = add(line('102.7 FM · AM 930', font(80), BLANCO, 5), y, 1.0) + 60
    # v2: también se transmite en streaming por las redes de RUIDO TV
    y = add(pill('TAMBIÉN EN STREAMING', font(46, FONT_B), BLANCO + (255,), NEGRO), y, 1.4) + 26
    y = add(line('EN TODAS LAS REDES', font(68), BLANCO, 5), y, 1.5) + 18
    y = add(line('COMO RUIDO TV', font(68), LIMA, 5), y, 1.6)
    print('fondo del cierre', y)
    assert y < 1800
    return L
OUTRO_L = outro_layers()

def compose_outro(base, t):
    img = base.copy()
    for im, x, y, dl in OUTRO_L:
        a = ease((t - dl) / 0.35)
        if a <= 0:
            continue
        im2 = im
        if a < 1:
            im2 = im.copy(); im2.putalpha(im.getchannel('A').point(lambda v: int(v * a)))
        img.alpha_composite(im2, (x, int(y + 40 * (1 - a))))
    ImageDraw.Draw(img).rectangle((0, 0, int(W * (DUR + t) / TOTAL), 12), fill=LIMA + (255,))
    return np.asarray(img.convert('RGB'))

# ---------- color ----------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
vig = (1 - 0.28 * np.clip(r - 0.55, 0, 1) ** 1.5)[..., None].astype(np.float32)

def grade(fr):
    f = fr.astype(np.float32)
    g = f.mean(axis=2, keepdims=True)
    f = g + (f - g) * 1.14
    f = (f - 128) * 1.07 + 128 + 2
    f *= vig
    return np.clip(f, 0, 255).astype(np.uint8)

cap_cache = {}

def compose(frame, t):
    z, since_cut, fy = zoom_at(t)
    cw, ch = W / z, H / z
    x0 = (W - cw) / 2
    y0 = fy * H * (1 - 1 / z)
    img = Image.fromarray(grade(frame)).resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch)).convert('RGBA')
    if t >= END_T:
        a = ease((t - END_T) / 0.3)
        ec = endcard.copy()
        if a < 1:
            ec.putalpha(ec.getchannel('A').point(lambda v: int(v * a)))
        img.alpha_composite(ec)
    for s, e, b, by in badges:
        if s <= t < e:
            p = min(ease((t - s) / 0.3), ease((e - t) / 0.2))
            img.alpha_composite(b, (int(-b.width + (b.width + 50) * p), by))
    for c in chunks:
        toks, c_end = c[:-1], c[-1]
        if toks[0][1] <= t < c_end:
            act = max([j for j, tk in enumerate(toks) if tk[1] <= t] or [0])
            key = (id(c), act)
            if key not in cap_cache:
                cap_cache[key] = caption_img(toks, act)
            ci = cap_cache[key]
            p = (t - toks[0][1]) / 0.12
            sc = 0.82 + 0.18 * ease(p) + 0.04 * math.sin(min(p, 1) * math.pi)
            ci2 = ci.resize((int(ci.width * sc), int(ci.height * sc)), Image.BILINEAR) if abs(sc - 1) > 0.005 else ci
            img.alpha_composite(ci2, ((W - ci2.width) // 2, 1390 - ci2.height // 2))
            break
    if since_cut < 0.13:
        img.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(150 * (1 - since_cut / 0.13)))))
    if t < END_T - 0.2:
        img.alpha_composite(WM, (W - WM.width - 24, 34))
    ImageDraw.Draw(img).rectangle((0, 0, int(W * t / TOTAL), 12), fill=LIMA + (255,))
    return np.asarray(img.convert('RGB'))

# ---------- proceso ----------
if __name__ == '__main__':
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', SRC, '-vf', f'fps={FPS},scale={W}:{H}',
                            '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                            '-r', str(FPS), '-i', '-', '-i', SRC, '-filter_complex',
                            '[1:a]loudnorm=I=-14:TP=-1.5:LRA=11,apad[a]', '-map', '0:v', '-map', '[a]',
                            '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p',
                            '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', '-movflags', '+faststart', OUT],
                           stdin=subprocess.PIPE)
    n, fsz, last = 0, W * H * 3, None
    while True:
        buf = dec.stdout.read(fsz)
        if len(buf) < fsz:
            break
        t = n / FPS
        n += 1
        frame = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
        enc.stdin.write(compose(frame, t).tobytes())
        last = frame
        if n % 300 == 0:
            print('cuadro', n, flush=True)
    bg = Image.fromarray(grade(last)).filter(ImageFilter.GaussianBlur(22)).convert('RGBA')
    bg.alpha_composite(Image.new('RGBA', (W, H), (8, 8, 8, 185)))
    for k in range(int(OUTRO * FPS)):
        enc.stdin.write(compose_outro(bg, k / FPS).tobytes())
    enc.stdin.close()
    enc.wait()
    print('listo', OUT)
