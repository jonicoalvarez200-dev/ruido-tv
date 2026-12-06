import json, subprocess, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SRC = 'src/v.mp4'
OUT = sys.argv[1] if len(sys.argv) > 1 else 'out.mp4'
W, H, FPS = 1080, 1920, 30
CUT_A, CUT_B = 11.4667, 11.4667        # v2: nothing removed (keeps the water jet)
SHIFT = CUT_B - CUT_A
SRC_DUR = 34.6
DUR = SRC_DUR - SHIFT
FONT = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
FONT_B = '/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf'
RED = (214, 40, 40)
YEL = (255, 214, 10)

def src2out(t):
    return t if t < CUT_A else t - SHIFT

def out2src(t):
    return t if t < CUT_A else t + SHIFT

# ---------- words / captions ----------
words = json.load(open('words_shots.json'))
fix_start = {11.47: 11.6, 16.2: 16.4, 20.4: 20.8, 25.43: 25.75, 28.3: 28.35, 30.23: 30.3, 32.57: 32.65}
fix_word = {'Genoa': 'YERBA BUENA', 'inscríbete': 'INSCRIBITE', 'tenes': 'TENÉS', 'Sí': 'SÍ', 'si': 'SÍ', 'si,': 'SÍ,'}
W2 = []
for a, b, t in words:
    a = fix_start.get(a, a)
    t = fix_word.get(t, t).upper().rstrip('.')
    W2.append([a, b, t])

def idx_of(seq, start):
    return [i for i, w in enumerate(W2) if abs(w[0] - start) < 0.02][0]

# chunks: lists of word indexes (consecutive). Uncertain verb at 15.07 ("a que te vuelvas") is skipped on screen.
groups_txt = [
    ['HEY', 'VOS,'], ['VENÍ,'], ['TE', 'TENGO', 'QUE'], ['CONTAR', 'ALGO'],
    ['SÍ', 'SÍ,'], ['A', 'VOS', 'TAMBIÉN'], ['TE', 'ESTOY', 'HABLANDO'],
    ['LOS', 'BOMBEROS'], ['DE', 'YERBA BUENA'], ['TENEMOS', 'ALGO'], ['PARA', 'CONTARTE'],
    ['LAS', 'INSCRIPCIONES'], ['DEL', 'CUARTEL'], ['ESTÁN', 'ABIERTAS'],
    ['SI', 'TENÉS', 'ENTRE'], ['14', 'Y', '17', 'AÑOS'], ['TE', 'INVITO'],
    ['SKIP', 'SKIP', 'SKIP', 'SKIP'], ['A', 'LA', 'ESCUELA'], ['DE', 'CADETES'],
    ['Y', 'SÍ', 'TENÉS'], ['MÁS', 'DE', '18', 'AÑOS,'], ['INSCRIBITE', 'COMO'], ['ASPIRANTE', 'A', 'BOMBERO'],
    ['SÍ', 'SOS', 'MUJER'], ['Y', 'QUERÉS', 'SER', 'BOMBERO,'], ['NO', 'LA', 'PENSÉS', 'TANTO,'], ['VENÍ,', 'SUMATE'],
    ['Y', 'SÍ'], ['ACÁ', 'TODOS'], ['HACEMOS', 'LO', 'MISMO'],
    ['Y', 'SÍ,'], ['ACÁ', 'TODOS'], ['HACEMOS', 'LO', 'MISMO'],
    ['NO', 'DUDES'], ['EN', 'INSCRIBIRTE,'], ['TE', 'ESPERAMOS'],
    ['SÍ,'], ['A', 'VOS'], ['TE', 'ESTAMOS', 'ESPERANDO'],
]
# Display text overrides (the conditional "si" must not get an accent)
display_fix = {(14, 0): 'SI', (20, 1): 'SI', (24, 0): 'SI'}
KEY = {'BOMBEROS', 'YERBA BUENA', 'ABIERTAS', '14', '17', '18', 'CADETES', 'ASPIRANTE', 'BOMBERO', 'BOMBERO,',
       'MUJER', 'SUMATE', 'TODOS', 'INSCRIBIRTE,', 'ESPERAMOS', 'ESPERANDO', 'VOS,', 'VOS'}

chunks = []
i = 0
for gi, g in enumerate(groups_txt):
    ws = W2[i:i + len(g)]
    i += len(g)
    if g[0] == 'SKIP':
        continue
    toks = []
    for k, w in enumerate(ws):
        toks.append([display_fix.get((gi, k), g[k]), src2out(w[0]), src2out(w[1])])
    chunks.append(toks)
assert i == len(W2), (i, len(W2))
for n, c in enumerate(chunks):
    nxt = chunks[n + 1][0][1] if n + 1 < len(chunks) else DUR
    c_end = min(nxt, c[-1][2] + 0.6, c[-1][1] + 0.8)
    for t in c:
        pass
    c.append(c_end)

# ---------- shots ----------
cuts_src = [0, 3.0667, 5.1667, 7.8667, 11.4667, 16.2, 20.4, 25.4333, 28.3, 30.2333, 32.5667]
cuts_out = [src2out(c) for c in cuts_src] + [DUR]
emph = [src2out(x) for x in [0.56, 12.81, 17.68, 21.56, 24.7, 31.97, 33.93]]
# vertical position of the face in each shot (fraction of height): zoom keeps it fixed
FOCUS = [0.40, 0.36, 0.08, 0.42, 0.44, 0.18, 0.27, 0.28, 0.22, 0.27, 0.42]

def ease(x):
    x = min(max(x, 0), 1)
    return 1 - (1 - x) ** 3

def zoom_at(t):
    k = max(j for j in range(len(cuts_out) - 1) if cuts_out[j] <= t)
    s, e = cuts_out[k], cuts_out[k + 1]
    z = 1.0 + 0.07 * (t - s) / (e - s)                  # slow push-in
    z += 0.14 * (1 - ease((t - s) / 0.35))              # punch on each cut
    for p in emph:                                      # emphasis punch on key words
        if p <= t < p + 0.9:
            z += 0.06 * ease((t - p) / 0.12)
    return z, t - s, FOCUS[k]

# ---------- drawing helpers ----------
_font_cache = {}
def font(size, path=FONT):
    key = (size, path)
    if key not in _font_cache:
        _font_cache[key] = ImageFont.truetype(path, size)
    return _font_cache[key]

def caption_img(toks, active):
    f = font(104)
    space = 26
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
        x = (1080 - lw) // 2
        y = 30 + li * lh
        for j in line:
            txt = toks[j][0]
            if j == active:
                col = YEL
            elif txt in KEY:
                col = (255, 255, 255)
            else:
                col = (255, 255, 255)
            d.text((x - sizes[j][0], y), txt, font=f, fill=col, stroke_width=11, stroke_fill=(0, 0, 0))
            x += widths[j] + space
    shadow = Image.new('RGBA', img.size, (0, 0, 0, 0))
    shadow.putalpha(img.getchannel('A').point(lambda v: int(v * 0.55)))
    shadow = shadow.filter(ImageFilter.GaussianBlur(10))
    base = Image.new('RGBA', img.size, (0, 0, 0, 0))
    base.alpha_composite(shadow, (0, 8))
    base.alpha_composite(img)
    return base

def badge_img(label, big):
    fl, fb = font(46, FONT_B), font(96)
    lb, bb = fl.getbbox(label), fb.getbbox(big)
    w = max(lb[2] - lb[0], bb[2] - bb[0]) + 90
    h = (lb[3] - lb[1]) + (bb[3] - bb[1]) + 100 if label else (bb[3] - bb[1]) + 70
    img = Image.new('RGBA', (w + 30, h + 30), (0, 0, 0, 0))
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((10, 18, w + 10, h + 18), 34, fill=(0, 0, 0, 120))
    sh = sh.filter(ImageFilter.GaussianBlur(8))
    img.alpha_composite(sh)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 0, w, h), 34, fill=RED + (255,))
    d.rounded_rectangle((0, 0, 18, h), 9, fill=YEL + (255,))
    y = 32
    if label:
        d.text((52 - lb[0], y - lb[1]), label, font=fl, fill=YEL)
        y += (lb[3] - lb[1]) + 22
    d.text((52 - bb[0], y - bb[1]), big, font=fb, fill=(255, 255, 255))
    return img

def endcard_img():
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    g = np.zeros((H, W, 4), np.uint8)
    yy = np.arange(H)[:, None]
    top = np.clip((560 - yy) / 560, 0, 1) * 170
    bot = np.clip((yy - 1150) / 500, 0, 1) * 190
    g[..., 3] = np.maximum(top, bot).astype(np.uint8).repeat(W, 1)
    img.alpha_composite(Image.fromarray(g, 'RGBA'))
    d = ImageDraw.Draw(img)
    f1, f2, f3 = font(130), font(60, FONT_B), font(44, FONT_B)
    def center(txt, f, y, fill, stroke=0):
        b = f.getbbox(txt)
        d.text(((W - (b[2] - b[0])) // 2 - b[0], y), txt, font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0))
    center('TE', f1, 110, (255, 255, 255), 9)
    center('ESPERAMOS', f1, 260, YEL, 9)
    f2 = font(50, FONT_B)
    b = f2.getbbox('BOMBEROS VOLUNTARIOS YERBA BUENA')
    bw = b[2] - b[0] + 70
    d.rounded_rectangle(((W - bw) // 2, 1535, (W + bw) // 2, 1630), 30, fill=RED + (255,))
    center('BOMBEROS VOLUNTARIOS YERBA BUENA', f2, 1555, (255, 255, 255))
    center('INSCRIPCIONES ABIERTAS EN EL CUARTEL', f3, 1665, (255, 255, 255), 6)
    return img

badges = [  # (start_out, end_out, image, y) - y chosen per shot so no face is covered
    (src2out(5.47), src2out(7.87), badge_img('LOS BOMBEROS DE', 'YERBA BUENA'), 930),
    (src2out(8.25), src2out(10.2), badge_img('INSCRIPCIONES', '¡ABIERTAS!'), 230),
    (src2out(12.0), src2out(16.2), badge_img('ESCUELA DE CADETES', 'DE 14 A 17 AÑOS'), 230),
    (src2out(16.9), src2out(20.4), badge_img('ASPIRANTE A BOMBERO', '+18 AÑOS'), 930),
    (src2out(21.3), src2out(25.43), badge_img('¿SOS MUJER?', '¡SUMATE!'), 930),
]
endcard = endcard_img()

# ---------- logo + outro (v3) ----------
OUTRO = 5.5
TOTAL = DUR + OUTRO
LOGO = Image.open('assets/logo.png').convert('RGBA')
def logo_sized(w):
    return LOGO.resize((w, round(LOGO.height * w / LOGO.width)), Image.LANCZOS)
WM = logo_sized(150)
WM_SH = Image.new('RGBA', (WM.width + 30, WM.height + 30), (0, 0, 0, 0))
WM_SH.alpha_composite(Image.new('RGBA', WM.size, (0, 0, 0, 0)), (0, 0))
_sh = Image.new('RGBA', WM.size, (0, 0, 0, 0)); _sh.putalpha(WM.getchannel('A').point(lambda v: int(v * 0.5)))
WM_SH.alpha_composite(_sh, (15, 22)); WM_SH = WM_SH.filter(ImageFilter.GaussianBlur(7)); WM_SH.alpha_composite(WM, (15, 15))
LOGO_BIG = logo_sized(340)

def outro_layers():
    """list of (image, x, y, delay) drawn over the blurred last frame"""
    L = []
    L.append((LOGO_BIG, (W - LOGO_BIG.width) // 2, 110, 0.0))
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
    y = 110 + LOGO_BIG.height + 40
    p = pill('INSCRIPCIONES ASPIRANTES', font(46, FONT_B), YEL + (255,), (20, 20, 20)); L.append((p, (W - p.width) // 2, y, 0.25)); y += p.height + 30
    for k, num in enumerate(['381 606 2683', '381 613 0443']):
        t = line(num, font(104), (255, 255, 255), 6); L.append((t, (W - t.width) // 2, y, 0.4 + 0.12 * k)); y += t.height + 20
    y += 30
    p = pill('INSCRIPCIONES CADETES', font(46, FONT_B), YEL + (255,), (20, 20, 20)); L.append((p, (W - p.width) // 2, y, 0.65)); y += p.height + 30
    t = line('+54 381 633 9695', font(104), (255, 255, 255), 6); L.append((t, (W - t.width) // 2, y, 0.75)); y += t.height + 20
    y += 30
    p = pill('WHATSAPP DEL CUARTEL', font(40, FONT_B), (37, 211, 102, 255), (10, 40, 20)); L.append((p, (W - p.width) // 2, y, 0.9)); y += p.height + 24
    t = line('+54 9 381 202-1800', font(80), (255, 255, 255), 5); L.append((t, (W - t.width) // 2, y, 1.0)); y += t.height + 50
    t = line('BOMBEROS VOLUNTARIOS DE YERBA BUENA', font(40, FONT_B), (255, 255, 255), 4); L.append((t, (W - t.width) // 2, y, 1.1))
    print('outro bottom', y + t.height)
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
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, int(W * (DUR + t) / TOTAL), 12), fill=RED + (255,))
    return np.asarray(img.convert('RGB'))
END_T = src2out(32.5667)

# vignette + grade
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
vig = (1 - 0.28 * np.clip(r - 0.55, 0, 1) ** 1.5)[..., None].astype(np.float32)

def grade(fr):
    f = fr.astype(np.float32)
    g = f.mean(axis=2, keepdims=True)
    f = g + (f - g) * 1.14                  # saturation
    f = (f - 128) * 1.07 + 128 + 2          # contrast
    f *= vig
    return np.clip(f, 0, 255).astype(np.uint8)

cap_cache = {}

def compose(frame, t):
    z, since_cut, fy = zoom_at(t)
    cw, ch = W / z, H / z
    x0 = (W - cw) / 2
    y0 = fy * H * (1 - 1 / z)          # the face stays where it is while zooming
    box = (x0, y0, x0 + cw, y0 + ch)
    img = Image.fromarray(grade(frame)).resize((W, H), Image.BILINEAR, box=box).convert('RGBA')
    # end card: darken
    if t >= END_T:
        a = ease((t - END_T) / 0.3)
        ec2 = endcard.copy()
        if a < 1:
            ec2.putalpha(ec2.getchannel('A').point(lambda v: int(v * a)))
        img.alpha_composite(ec2)
    # badges (slide in from left)
    for s, e, b, by in badges:
        if s <= t < e:
            p = ease((t - s) / 0.3)
            q = ease((e - t) / 0.2)
            x = int(-b.width + (b.width + 60) * min(p, q))
            img.alpha_composite(b, (x, by))
    # captions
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
            yc = 1390 if t < END_T else 1330
            img.alpha_composite(ci2, ((W - ci2.width) // 2, yc - ci2.height // 2))
            break
    # flash on cuts
    if since_cut < 0.13 and t > 0.1:
        fl = Image.new('RGBA', (W, H), (255, 255, 255, int(150 * (1 - since_cut / 0.13))))
        img.alpha_composite(fl)
    # logo watermark (top right), hidden during the end card
    if t < END_T - 0.2:
        img.alpha_composite(WM_SH, (W - WM_SH.width - 12, 26))
    # progress bar
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, int(W * t / TOTAL), 12), fill=RED + (255,))
    return np.asarray(img.convert('RGB'))

# ---------- pipeline ----------
dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', SRC, '-vf', f'fps={FPS},scale={W}:{H}',
                        '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
af = (f"[1:a]atrim=0:{CUT_A},asetpts=PTS-STARTPTS,afade=t=out:st={CUT_A-0.03}:d=0.03[a1];"
      f"[1:a]atrim={CUT_B},asetpts=PTS-STARTPTS,afade=t=in:d=0.03[a2];"
      f"[a1][a2]concat=n=2:v=0:a=1,loudnorm=I=-14:TP=-1.5:LRA=11,apad[a]")
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                        '-r', str(FPS), '-i', '-', '-i', SRC, '-filter_complex', af, '-map', '0:v', '-map', '[a]',
                        '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p',
                        '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', '-movflags', '+faststart', OUT],
                       stdin=subprocess.PIPE)
n = 0
fsz = W * H * 3
while True:
    buf = dec.stdout.read(fsz)
    if len(buf) < fsz:
        break
    ts = n / FPS
    n += 1
    if CUT_A <= ts < CUT_B:
        continue
    to = src2out(ts)
    frame = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
    enc.stdin.write(compose(frame, to).tobytes())
    last = frame
    if n % 150 == 0:
        print('frame', n, flush=True)
bg = Image.fromarray(grade(last)).filter(ImageFilter.GaussianBlur(22)).convert('RGBA')
bg.alpha_composite(Image.new('RGBA', (W, H), (12, 6, 8, 175)))
for k in range(int(OUTRO * FPS)):
    enc.stdin.write(compose_outro(bg, k / FPS).tobytes())
enc.stdin.close()
enc.wait()
print('done', OUT)
