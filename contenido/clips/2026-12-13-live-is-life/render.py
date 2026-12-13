#!/usr/bin/env python3
# Resumen "Live is Life" — RUIDO TV. Vertical 1080x1920, 30 fps.
import json, subprocess, sys, math, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

REPO = "/home/user/ruido-tv"
import os
S = os.environ.get("TRABAJO", "./trabajo")  # carpeta con src/live.mp4, wa/clip.mp4, src/tr.json, src/db.npy y out/
SRC = S + "/src/live.mp4"
OUT_V = S + "/out/video_only.mp4"
OUT_A = S + "/out/audio.wav"
PREVIEW = len(sys.argv) > 1 and sys.argv[1] == "preview"
FPS = 30
W, H = 1080, 1920
LIME = (215, 255, 31); BLACK = (10, 10, 10); WHITE = (255, 255, 255); GRAY = (42, 42, 42)
F_TIT = REPO + "/assets/fuentes/ArchivoBlack-Regular.ttf"
F_INT = REPO + "/assets/fuentes/Inter-ExtraBold.ttf"
F_INT_SB = REPO + "/assets/fuentes/Inter-SemiBold.ttf"

# ---- Edición: (entrada, salida, capítulo) en segundos del original ----
CHAPTERS = [
    ("LA CANCIÓN QUE MARADONA HIZO ETERNA", "LO QUE NADIE TE CONTÓ"),
    ("CÓMO NACIÓ «LIVE IS LIFE»", "CAPÍTULO 1"),
    ("1984 · AUSTRIA", "CAPÍTULO 2"),
    ("LA FALLA QUE LA HIZO HISTÓRICA", "CAPÍTULO 3"),
    ("1985 · ÉXITO MUNDIAL", "CAPÍTULO 4"),
    ("19 DE ABRIL DE 1989", "CAPÍTULO 5"),
    ("EL BAILE DE DIEGO", "CAPÍTULO 6"),
]
SEGS = [
    (99.20, 105.22, 0),
    (0.00, 1.42, 1), (3.00, 4.48, 1), (4.50, 9.88, 1),
    (24.70, 27.45, 2), (29.30, 35.55, 2),
    (35.62, 42.15, 3), (46.00, 55.12, 3),
    (66.25, 70.90, 4),
    (76.00, 82.15, 5), (82.48, 96.95, 5),
    (97.40, 107.65, 6), (108.75, 115.95, 6),
]
END_CARD = 4.5
CLIP_SRC = S + "/wa/clip.mp4"   # video de Diego (WhatsApp)
CLIP_IN = 55.0; CLIP_DUR = 10.5  # tramo sin créditos, con las marcas tapadas
HANDLE = 0.12   # material extra para el fundido entre cortes
XF = 0.20       # duración del fundido de video

db = np.load(S + "/src/db.npy")
def snap(t, rng=0.10):
    a, b = int((t - rng) * 100), int((t + rng) * 100)
    a = max(a, 0); i = a + int(np.argmin(db[a:b])); return i / 100
FIXED = {105.22, 55.12, 82.15, 115.95}
SEGS = [(snap(a) if a > 0 else a, b if b in FIXED else snap(b), c) for a, b, c in SEGS]
GAP = 1.3  # placa "empecemos por el principio" entre el adelanto y la historia

starts = []; t = 0
for a, b, c in SEGS:
    starts.append(t); t += b - a
    if len(starts) == 1: t += GAP
T_SPEECH = t
T_END0 = T_SPEECH + CLIP_DUR
T_TOTAL = T_END0 + END_CARD
NF = int(round(T_TOTAL * FPS))
print("duración", round(T_TOTAL, 2), "s", NF, "frames")
chap_start = {}
for k, (a, b, c) in enumerate(SEGS):
    chap_start.setdefault(c, starts[k])

# ---- Subtítulos palabra por palabra ----
FIX = {"agüefa.": "UEFA.", "cueva": "COPA"}
tr = json.load(open(S + "/src/tr.json"))
words = []
for s in tr:
    for ws, we, w in s["w"]:
        words.append([ws, we, w.strip()])
# Corrección: "la Cueva de Agüefa" -> "la Copa UEFA"; "el ritmo" -> "al ritmo"
clean = []
for i, (ws, we, w) in enumerate(words):
    lw = w.lower()
    if lw == "bueno" and abs(ws - 45.90) < 0.05:
        continue
    if lw == "de" and i + 1 < len(words) and words[i + 1][2].lower().startswith("agüefa"):
        continue
    if lw == "life" and i + 1 < len(words) and words[i + 1][2].lower().startswith("is"):
        w = "Live"
    if lw == "el" and i + 1 < len(words) and words[i + 1][2].lower() == "ritmo":
        w = "al"
    w = FIX.get(lw, w)
    clean.append((ws, we, w))
cap_words = []  # (t0, t1, texto, seg)
for k, (a, b, c) in enumerate(SEGS):
    for ws, we, w in clean:
        mid = (ws + min(we, ws + 0.3)) / 2
        if a - 0.05 <= ws and mid < b:
            cap_words.append((starts[k] + ws - a, starts[k] + min(we, b) - a, w.upper(), k))
# Agrupar en bloques cortos
chunks = []; cur = []
for cw in cap_words:
    if cur and (cur[-1][3] != cw[3] and SEGS[cur[-1][3]][2] != SEGS[cw[3]][2]):
        chunks.append(cur); cur = []
    cur.append(cw)
    txt = " ".join(x[2] for x in cur)
    if len(cur) >= 3 or len(txt) >= 15 or cw[2][-1] in ".,?!":
        chunks.append(cur); cur = []
if cur: chunks.append(cur)
chunk_t = []
for i, ch in enumerate(chunks):
    t0 = ch[0][0]
    t1 = chunks[i + 1][0][0] if i + 1 < len(chunks) else ch[-1][1] + 0.4
    t1 = min(t1, ch[-1][1] + 0.6)
    chunk_t.append((t0, t1, ch))

# ---- Audio ----
def read_src_audio():
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", SRC, "-vn", "-ac", "2", "-ar", "48000", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2)
SR = 48000
src_a = read_src_audio()
voice = np.zeros((int(T_TOTAL * SR) + SR, 2), np.float32)
fade = int(0.012 * SR)
for k, (a, b, c) in enumerate(SEGS):
    seg = src_a[int(a * SR):int(b * SR)].copy()
    ramp = np.linspace(0, 1, fade)[:, None]
    seg[:fade] *= ramp; seg[-fade:] *= ramp[::-1]
    p = int(starts[k] * SR); voice[p:p + len(seg)] += seg
voice = voice[:int(T_TOTAL * SR)]
n = len(voice); tt = np.arange(n) / SR
# Colchón sonoro sintetizado (propio, sin derechos): acorde grave que crece
rng = np.random.default_rng(7)
freqs = [73.42, 110.0, 146.83, 174.61, 220.0, 293.66]
pad = np.zeros(n)
for f in freqs:
    for d in (-0.6, 0.6):
        pad += np.sin(2 * np.pi * (f + d) * tt + rng.uniform(0, 6)) / (1 + f / 150)
lfo = 0.75 + 0.25 * np.sin(2 * np.pi * 0.11 * tt)
env = np.clip(tt / 2.0, 0, 1) * np.clip((T_TOTAL - tt) / 1.5, 0, 1)
grow = 0.6 + 0.4 * np.clip((tt - chap_start[5]) / 10, 0, 1)
pad = pad / np.abs(pad).max() * 0.055 * lfo * env * grow
# Pulso tipo latido desde el capítulo 5 (tensión)
pulse = np.zeros(n)
bpm = 92; beat = 60 / bpm
t_from, t_to = chap_start[5], T_END0
kick_len = int(0.35 * SR); kt = np.arange(kick_len) / SR
kick = np.sin(2 * np.pi * (45 + 60 * np.exp(-kt * 30)) * kt) * np.exp(-kt * 9)
bt = t_from
while bt < t_to:
    p = int(bt * SR); m = min(kick_len, n - p)
    ramp_in = min(1, (bt - t_from) / 4)
    pulse[p:p + m] += kick[:m] * (0.10 if bt < T_SPEECH else 0.22) * ramp_in
    bt += beat
def boom(at, gain=0.5):
    L = int(2.2 * SR); x = np.arange(L) / SR
    b = np.sin(2 * np.pi * (32 + 70 * np.exp(-x * 6)) * x) * np.exp(-x * 2.2)
    nz = rng.standard_normal(L) * np.exp(-x * 14) * 0.25
    nz = np.convolve(nz, np.ones(40) / 40, "same")
    out = np.zeros(n); p = int(at * SR); m = min(L, n - p)
    out[p:p + m] = (b + nz)[:m] * gain; return out
def whoosh(at, gain=0.08):
    L = int(0.6 * SR); x = np.arange(L) / SR
    nz = rng.standard_normal(L)
    k = 1
    out = np.zeros(n)
    env = np.sin(np.pi * x / x[-1]) ** 2
    sm = np.convolve(nz, np.ones(25) / 25, "same") * env
    p = int((at - 0.45) * SR); p = max(p, 0); m = min(L, n - p)
    out[p:p + m] = sm[:m] * gain * 4; return out
fx = boom(0.0, 0.45) + boom(T_SPEECH - 0.05, 0.6) + boom(T_END0 + 0.15, 0.5) + boom(starts[1] - 0.05, 0.55)
for c in range(1, len(CHAPTERS)):
    fx += whoosh(chap_start[c], 0.06)
bed = (pad + pulse + fx)[:, None] * np.ones((1, 2))
def rewind(at, dur=0.9, gain=0.10):
    L = int(dur * SR); x = np.arange(L) / SR
    fr = 1400 * np.exp(-x * 2.6) + 120
    ph = 2 * np.pi * np.cumsum(fr) / SR
    sig = (np.sign(np.sin(ph)) * 0.4 + np.sin(ph * 2.01) * 0.3) * np.sin(np.pi * x / dur) ** 1.5
    sig += np.convolve(rng.standard_normal(L), np.ones(12) / 12, "same") * 0.5 * np.sin(np.pi * x / dur)
    out = np.zeros(n); p = int(at * SR); m = min(L, n - p); out[p:p + m] = sig[:m] * gain; return out
HOOK_END = starts[1] - GAP
fx += rewind(HOOK_END + 0.05)
bed = (pad + pulse + fx)[:, None] * np.ones((1, 2))
mix_base = np.clip(voice + bed, -1, 1)
# versión TikTok: en el video de Diego suena el audio original (la canción), sin el latido
raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(CLIP_IN), "-i", CLIP_SRC, "-t", str(CLIP_DUR + END_CARD),
                      "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
song = np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
p0 = int(T_SPEECH * SR); m = min(len(song), n - p0); song = song[:m]
ts = np.arange(m) / SR
genv = np.clip(ts / 0.12, 0, 1) * np.clip((m / SR - ts) / 2.5, 0, 1)
song = song / (np.abs(song).max() + 1e-6) * 0.85 * genv[:, None]
pulse_tt = pulse.copy(); pulse_tt[p0:] = 0
bed_tt = (pad * np.where(tt >= T_SPEECH, 0.3, 1.0) + pulse_tt + fx)[:, None] * np.ones((1, 2))
mix_tt = voice + bed_tt; mix_tt[p0:p0 + m] += song
mix_tt = np.clip(mix_tt, -1, 1)
for path, mx in ((OUT_A, mix_base), (OUT_A.replace(".wav", "_tiktok.wav"), mix_tt)):
    with wave.open(path, "wb") as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR)
        wf.writeframes((mx * 32767).astype(np.int16).tobytes())

# Espectro real de la voz para las barras
NB = 30
mono = mix_base.mean(1)
bands = np.zeros((NF, NB))
edges = np.geomspace(90, 6000, NB + 1)
fftf = np.fft.rfftfreq(2048, 1 / SR)
win = np.hanning(2048)
for f in range(NF):
    c = int(f / FPS * SR); seg = mono[max(c - 1024, 0):c + 1024]
    if len(seg) < 2048: seg = np.pad(seg, (0, 2048 - len(seg)))
    sp = np.abs(np.fft.rfft(seg * win))
    for i in range(NB):
        sel = (fftf >= edges[i]) & (fftf < edges[i + 1])
        bands[f, i] = sp[sel].mean() if sel.any() else 0
bands = 20 * np.log10(bands + 1e-4)
bands = np.clip((bands - np.percentile(bands, 20)) / (np.percentile(bands, 99) - np.percentile(bands, 20)), 0, 1)
for f in range(1, NF):  # suavizado de caída
    bands[f] = np.maximum(bands[f], bands[f - 1] * 0.82)

# ---- Gráficos fijos ----
def font(p, s): return ImageFont.truetype(p, s)
def ease(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3
def ease_back(x):
    x = min(max(x, 0), 1); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2

# Fondo: lima con degradé suave + viñeta + "HACEMOS RUIDO" en movimiento
yy, xx = np.mgrid[0:H, 0:W]
g = (yy / H)[..., None]
base = (np.array(LIME) * (1 - 0.10 * g)).astype(np.float32)
r = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H * 0.45) / H) ** 2)[..., None]
base = base * (1 - 0.22 * np.clip(r - 0.25, 0, 1) * 1.6)
BASE = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))
MQ_F = font(F_TIT, 150)
MQ_TXT = "HACEMOS RUIDO ✦ " * 2
MQ_TXT = "HACEMOS RUIDO • HACEMOS RUIDO • "
mq_w = int(MQ_F.getlength(MQ_TXT)); mq_h = 170
MQ = Image.new("RGBA", (mq_w * 2, mq_h), (0, 0, 0, 0))
d = ImageDraw.Draw(MQ)
for k in range(2):
    d.text((k * mq_w, 0), MQ_TXT, font=MQ_F, fill=(10, 10, 10, 22))
MQ_ROWS = [(-40 + i * 205, 1 if i % 2 else -1) for i in range(10)]

logo = Image.open(REPO + "/marca/02-logos/v1/logo-principal-transparente-para-fondo-claro.png")
logo = logo.crop(logo.getbbox())
LOGO_TOP = logo.resize((int(logo.width * 96 / logo.height), 96), Image.LANCZOS)
LOGO_END = logo.resize((int(logo.width * 210 / logo.height), 210), Image.LANCZOS)

def pill(text, f, fg, bg, padx=26, pady=12, rad=999):
    tw = int(f.getlength(text)); asc, desc = f.getmetrics()
    im = Image.new("RGBA", (tw + padx * 2, asc + desc + pady * 2), (0, 0, 0, 0))
    dd = ImageDraw.Draw(im)
    dd.rounded_rectangle([0, 0, im.width - 1, im.height - 1], radius=min(rad, im.height // 2), fill=bg)
    dd.text((padx, pady), text, font=f, fill=fg)
    return im
TOP_PILL = pill("SÁBADO DE GLORIAS · LV7 RADIO TUCUMÁN", font(F_INT, 30), LIME, BLACK)

# Zócalo del conductor
def name_tag():
    fN = font(F_TIT, 44); fR = font(F_INT, 28)
    w = 110 + int(fN.getlength("CHARLY MORENO")) + 40
    im = Image.new("RGBA", (w + 14, 118 + 14), (0, 0, 0, 0))
    dd = ImageDraw.Draw(im)
    dd.rounded_rectangle([14, 14, w + 13, 131], 18, fill=(10, 10, 10, 255))
    dd.rounded_rectangle([0, 0, w - 1, 117], 18, fill=WHITE, outline=BLACK, width=6)
    iso = Image.open(REPO + "/marca/02-logos/v1/isotipo-negro.png").resize((78, 78), Image.LANCZOS)
    m = Image.new("L", (78, 78), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, 77, 77], 14, fill=255)
    im.paste(iso, (20, 20), m)
    dd.text((114, 14), "CHARLY MORENO", font=fN, fill=BLACK)
    dd.text((116, 70), "Conducción · Sábado de Glorias", font=fR, fill=(60, 60, 60))
    return im
NAME = name_tag()

# Encabezado de capítulo (pre-render)
def wrap(text, f, maxw):
    ws = text.split(); lines = []; cur = ""
    for w in ws:
        t2 = (cur + " " + w).strip()
        if f.getlength(t2) <= maxw: cur = t2
        else: lines.append(cur); cur = w
    lines.append(cur); return lines
def headline(title, label):
    fL = font(F_INT, 30)
    for size in (84, 78, 72, 66):
        fT = font(F_TIT, size); lines = wrap(title, fT, 1000)
        if len(lines) <= 2: break
    lab = pill(label, fL, BLACK, WHITE, padx=20, pady=8)
    hgt = lab.height + 18 + len(lines) * 100
    im = Image.new("RGBA", (W, hgt + 10), (0, 0, 0, 0))
    # etiqueta con borde negro
    im.paste(lab, ((W - lab.width) // 2, 0), lab)
    dd = ImageDraw.Draw(im)
    dd.rounded_rectangle([(W - lab.width) // 2, 0, (W + lab.width) // 2 - 1, lab.height - 1], radius=lab.height // 2, outline=BLACK, width=4)
    y = lab.height + 14
    for ln in lines:
        lw = fT.getlength(ln); dd.text(((W - lw) / 2, y), ln, font=fT, fill=BLACK); y += int(size * 1.14)
    return im
HEADS = [headline(t, l) for t, l in CHAPTERS]

# ---- Video de Diego: capa de marca que tapa las marcas de agua ----
LOGO_W = Image.open(REPO + "/marca/02-logos/v1/logo-principal-transparente-para-fondo-oscuro.png")
LOGO_W = LOGO_W.crop(LOGO_W.getbbox()); LOGO_W = LOGO_W.resize((int(LOGO_W.width * 84 / LOGO_W.height), 84), Image.LANCZOS)
def make_clip_overlay():
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    a = np.zeros((H, W), np.float32)
    a[:420] = np.linspace(150, 0, 420)[:, None]
    a[H - 380:] = np.linspace(0, 190, 380)[:, None]
    ov = Image.fromarray(np.dstack([np.full((H, W, 3), 10, np.uint8), a.astype(np.uint8)]), "RGBA")
    d = ImageDraw.Draw(ov)
    ov.paste(LOGO_W, (50, 60), LOGO_W)
    # sticker arriba a la derecha (tapa el logo de AFA: x 742-985, y 262-428)
    x0, y0, w, h = 708, 232, 318, 232
    d.rounded_rectangle([x0 + 12, y0 + 12, x0 + w + 12, y0 + h + 12], 26, fill=BLACK)
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], 26, fill=LIME, outline=BLACK, width=6)
    fb = font(F_TIT, 78); fs = font(F_INT, 28)
    for i, tx in enumerate(["19.04", "1989"]):
        d.text((x0 + (w - fb.getlength(tx)) / 2, y0 + 8 + i * 84), tx, font=fb, fill=BLACK)
    tx = "NAPOLI vs. BAYERN"; d.text((x0 + (w - fs.getlength(tx)) / 2, y0 + 182), tx, font=fs, fill=BLACK)
    # sticker abajo a la derecha (tapa TikTok: x 819-1069, y 1443-1624)
    x0, y0, w, h = 790, 1410, 276, 250
    d.rounded_rectangle([x0 - 10, y0 + 10, x0 + w - 10, y0 + h + 10], 26, fill=LIME)
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], 26, fill=BLACK)
    fl = font(F_TIT, 66)
    for i, tx in enumerate(["LIVE", "IS", "LIFE"]):
        d.text((x0 + (w - fl.getlength(tx)) / 2, y0 + 14 + i * 74), tx, font=fl, fill=LIME if tx != "IS" else WHITE)
    # texto abajo a la izquierda
    p1 = pill("EL BAILE DE DIEGO", font(F_TIT, 44), BLACK, LIME, padx=28, pady=14)
    ov.paste(p1, (44, 1700), p1)
    d.text((50, 1800), "Precalentamiento del Napoli · Copa UEFA 1989", font=font(F_INT, 32), fill=WHITE)
    # marco lima
    d.rectangle([0, 0, W - 1, H - 1], outline=LIME, width=14)
    return ov
CLIP_OV = make_clip_overlay()
class ClipReader:
    def __init__(self, start, dur): self.start, self.dur, self.p, self.i, self.cur = start, dur, None, -1, None
    def get(self, i):
        if self.p is None:
            self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(self.start), "-i", CLIP_SRC, "-t", str(self.dur + 0.5),
                "-vf", "fps=30,scale=1080:1920:flags=lanczos,eq=contrast=1.05:saturation=1.12,unsharp=5:5:0.5",
                "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        while self.i < i:
            buf = self.p.stdout.read(W * H * 3)
            if len(buf) == W * H * 3: self.cur = buf
            self.i += 1
        return Image.frombytes("RGB", (W, H), self.cur)
END_CLIP = ClipReader(CLIP_IN, CLIP_DUR)
def clip_frame(i): return END_CLIP.get(i)
# Adelanto: imágenes que coinciden con lo que dice Charly (pelota en la cabeza, después los cordones desatados)
HOOK_LEN = SEGS[0][1] - SEGS[0][0]
HOOK_A = ClipReader(17.0, 4.3); HOOK_B = ClipReader(14.0, HOOK_LEN - 4.3)
def hook_frame(t):
    return HOOK_A.get(int(round(t * FPS))) if t < 4.3 else HOOK_B.get(int(round((t - 4.3) * FPS)))
def make_hook_overlay():
    a = np.zeros((H, W), np.float32)
    a[:420] = np.linspace(150, 0, 420)[:, None]
    a[H - 760:] = np.linspace(0, 200, 760)[:, None]
    ov = Image.fromarray(np.dstack([np.full((H, W, 3), 10, np.uint8), a.astype(np.uint8)]), "RGBA")
    d = ImageDraw.Draw(ov)
    ov.paste(LOGO_W, (50, 60), LOGO_W)
    # sticker ADELANTO (tapa el logo de AFA)
    x0, y0, w, h = 708, 232, 318, 232
    d.rounded_rectangle([x0 + 12, y0 + 12, x0 + w + 12, y0 + h + 12], 26, fill=LIME)
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], 26, fill=BLACK)
    fa = font(F_TIT, 48); fs = font(F_INT, 28)
    tx = "ADELANTO"; d.text((x0 + (w - fa.getlength(tx)) / 2, y0 + 22), tx, font=fa, fill=LIME)
    tx = "DEL FINAL"; d.text((x0 + (w - fa.getlength(tx)) / 2, y0 + 88), tx, font=fa, fill=WHITE)
    tx = "miralo completo"; tw = fs.getlength(tx) + 30; tx0 = x0 + (w - tw) / 2
    d.text((tx0, y0 + 166), tx, font=fs, fill=LIME)
    ax = tx0 + tw - 18; d.polygon([(ax - 11, y0 + 180), (ax + 11, y0 + 180), (ax, y0 + 196)], fill=LIME)
    # sticker LIVE IS LIFE (tapa TikTok)
    x0, y0, w, h = 790, 1410, 276, 250
    d.rounded_rectangle([x0 - 10, y0 + 10, x0 + w - 10, y0 + h + 10], 26, fill=LIME)
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], 26, fill=BLACK)
    fl = font(F_TIT, 66)
    for i, tx in enumerate(["LIVE", "IS", "LIFE"]):
        d.text((x0 + (w - fl.getlength(tx)) / 2, y0 + 14 + i * 74), tx, font=fl, fill=LIME if tx != "IS" else WHITE)
    # título del video
    ft = font(F_TIT, 64); lines = ["LA CANCIÓN QUE", "MARADONA HIZO ETERNA"]
    bw = int(max(ft.getlength(x) for x in lines)) + 60
    bx = (W - bw) // 2; by = 1700
    d.rounded_rectangle([bx + 10, by + 10, bx + bw + 10, by + 170 + 10], 22, fill=BLACK)
    d.rounded_rectangle([bx, by, bx + bw, by + 170], 22, fill=LIME, outline=BLACK, width=5)
    for i, ln in enumerate(lines):
        d.text(((W - ft.getlength(ln)) / 2, by + 14 + i * 76), ln, font=ft, fill=BLACK)
    d.rectangle([0, 0, W - 1, H - 1], outline=LIME, width=14)
    return ov
HOOK_OV = make_hook_overlay()
def rewind_icon(d, cx, cy, sz, fill):
    for k in (0, 1):
        x = cx - k * sz * 0.9 + sz * 0.45
        d.polygon([(x, cy - sz / 2), (x, cy + sz / 2), (x - sz * 0.9, cy)], fill=fill)

# ---- Cámara ----
CROP = (224, 84, 866, 480)   # zona de cámara dentro del original
CW, CH = CROP[2] - CROP[0], CROP[3] - CROP[1]
CAM_W = 1000; CAM_H = int(CAM_W * CH / CW)
CAM_X = (W - CAM_W) // 2; CAM_Y = 600
ZOOMS = [1.30, 1.00, 1.12, 1.00, 1.15, 1.04, 1.18, 1.0, 1.12, 1.03, 1.16, 1.22, 1.06]
FOCUS = (0.58, 0.36)
cam_mask = Image.new("L", (CAM_W, CAM_H), 0)
ImageDraw.Draw(cam_mask).rounded_rectangle([0, 0, CAM_W - 1, CAM_H - 1], 26, fill=255)

seg_cache = {}
def load_seg(k):
    if k in seg_cache: return seg_cache[k]
    for kk in list(seg_cache):
        if kk < k - 1: del seg_cache[kk]
    a, b, c = SEGS[k]
    t0 = max(a - HANDLE, 0); dur = (b + HANDLE) - t0
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t0:.3f}", "-i", SRC, "-t", f"{dur:.3f}",
                          "-vf", f"crop={CW}:{CH}:{CROP[0]}:{CROP[1]},eq=contrast=1.06:saturation=1.12,unsharp=5:5:0.6",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, CH, CW, 3)
    seg_cache[k] = (t0, fr); return seg_cache[k]

def cam_frame(k, t_out):
    a, b, c = SEGS[k]
    src_t = a + (t_out - starts[k])
    t0, fr = load_seg(k)
    i = int(round((src_t - t0) * FPS)); i = min(max(i, 0), len(fr) - 1)
    im = Image.fromarray(fr[i])
    z = ZOOMS[k % len(ZOOMS)] * (1 + 0.012 * (t_out - starts[k]))
    if k == 0: z = 1.30 - 0.20 * ease((t_out) / (SEGS[0][1] - SEGS[0][0]))  # el gancho abre
    z = max(z, 1.0)
    cw, ch = CW / z, CH / z
    cx = min(max(FOCUS[0] * CW, cw / 2), CW - cw / 2); cy = min(max(FOCUS[1] * CH, ch / 2), CH - ch / 2)
    return im.resize((CAM_W, CAM_H), Image.BICUBIC, box=(cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2))

def seg_at(t):
    k = 0
    for i, s0 in enumerate(starts):
        if t >= s0: k = i
    return k

# ---- Subtítulos ----
CAP_F = font(F_TIT, 76)
def draw_caption(img, t, alpha=1.0, on_video=False, y0=1290):
    ch = None
    for t0, t1, c in chunk_t:
        if t0 <= t < t1: ch = c; ct0 = t0; break
    if ch is None: return
    d = ImageDraw.Draw(img)
    texts = [w[2] for w in ch]
    sp = CAP_F.getlength(" ")
    widths = [CAP_F.getlength(x) for x in texts]
    # partir en líneas de hasta 960 px
    lines = []; cur = []; cw = 0
    for i, wdt in enumerate(widths):
        if cur and cw + sp + wdt > 940: lines.append(cur); cur = []; cw = 0
        cw = cw + (sp if cur else 0) + wdt; cur.append(i)
    lines.append(cur)
    pop = ease_back((t - ct0) / 0.18)
    y = y0 + (1 - pop) * 30
    for ln in lines:
        tot = sum(widths[i] for i in ln) + sp * (len(ln) - 1)
        x = (W - tot) / 2
        for i in ln:
            active = ch[i][0] <= t < max(ch[i][1], ch[i][0] + 0.12) or (i + 1 < len(ch) and ch[i][1] <= t < ch[i + 1][0])
            if active:
                d.rounded_rectangle([x - 14, y - 4, x + widths[i] + 14, y + 96], 16, fill=BLACK)
                d.text((x, y), texts[i], font=CAP_F, fill=LIME)
            else:
                if on_video: d.text((x, y), texts[i], font=CAP_F, fill=WHITE, stroke_width=7, stroke_fill=BLACK)
                else: d.text((x, y), texts[i], font=CAP_F, fill=BLACK)
            x += widths[i] + sp
        y += 104

def kick_pill():
    fk = font(F_TIT, 46); fu = font(F_INT, 40)
    a, b = "KICK", "kick.com/RadioTV_ok"
    wa, wb = fk.getlength(a), fu.getlength(b)
    im = Image.new("RGBA", (int(wa + wb + 34 * 2 + 24), 86), (0, 0, 0, 0))
    dd = ImageDraw.Draw(im)
    dd.rounded_rectangle([0, 0, im.width - 1, 85], 43, fill=BLACK)
    dd.text((34, 14), a, font=fk, fill=LIME)
    dd.text((34 + wa + 24, 18), b, font=fu, fill=WHITE)
    return im
KICK_PILL = kick_pill()
END_F1 = font(F_TIT, 74); END_F2 = font(F_INT, 36); END_F3 = font(F_INT_SB, 32)

# ---- Render ----
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                        "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", OUT_V],
                       stdin=subprocess.PIPE)
frames = range(NF)
if PREVIEW:
    frames = [int(x * FPS) for x in [0.3, 2.5, 5.0, 6.8, 15, T_SPEECH - 0.1, T_SPEECH + 0.3, T_SPEECH + 5.0, T_SPEECH + 10.0, T_END0 + 0.15, T_END0 + 3.5]]
for f in frames:
    t = f / FPS
    img = BASE.copy()
    # marquesina de fondo
    for i, (y0, dirn) in enumerate(MQ_ROWS):
        off = int((t * 60 * (1 + 0.15 * (i % 3))) * dirn) % mq_w
        img.paste(MQ, (-off, y0), MQ)
    d = ImageDraw.Draw(img)
    end_p = 0
    # barras de audio reales (abajo)
    bw = W / NB
    for i in range(NB):
        v = bands[min(f, NF - 1), i]
        hgt = 20 + v * 230
        x0 = i * bw + 7
        d.rounded_rectangle([x0, 1880 - hgt, x0 + bw - 14, 1880], 8, fill=BLACK)
    # barra de progreso
    pr = min(t / T_END0, 1)
    d.rectangle([0, 1904, W, 1920], fill=(10, 10, 10))
    d.rectangle([0, 1906, int(W * pr), 1918], fill=WHITE)
    # logo + pastilla
    intro = ease(t / 0.5)
    img.paste(LOGO_TOP, ((W - LOGO_TOP.width) // 2, int(60 - 40 * (1 - intro))), LOGO_TOP)
    img.paste(TOP_PILL, ((W - TOP_PILL.width) // 2, 180), TOP_PILL)
    if t < T_SPEECH:
        a_out = 1 - end_p
        k = seg_at(min(t, T_SPEECH - 1e-3))
        c = SEGS[k][2]
        # encabezado de capítulo animado
        hp = ease_back((t - chap_start[c]) / 0.35)
        hd = HEADS[c]
        if a_out < 1:
            hd = hd.copy(); hd.putalpha(hd.getchannel("A").point(lambda v: int(v * a_out)))
        if hp > 0:
            hy = int(280 + (1 - hp) * 60)
            if hp < 1 and c > 0:
                hd2 = hd.copy(); hd2.putalpha(hd2.getchannel("A").point(lambda v, q=min(hp, 1): int(v * q))); hd = hd2
            img.paste(hd, (0, hy), hd)
        # cámara con fundido entre cortes
        tc = min(t, T_SPEECH - 1e-3)
        cam = cam_frame(k, tc)
        nb = starts[k + 1] if k + 1 < len(SEGS) else None
        if nb is not None and tc > nb - XF / 2:
            al = (tc - (nb - XF / 2)) / XF
            cam = Image.blend(cam, cam_frame(k + 1, tc), al)
        elif k > 0 and tc < starts[k] + XF / 2:
            al = 0.5 + (tc - starts[k]) / XF
            cam = Image.blend(cam_frame(k - 1, tc), cam, min(al, 1))
        # gancho: entra con escala
        sc = 1.0
        if t < 0.45: sc = 0.86 + 0.14 * ease_back(t / 0.45)
        if end_p > 0: sc = 1 - 0.25 * end_p
        cx, cy, cw2, ch2 = CAM_X, CAM_Y, CAM_W, CAM_H
        if sc != 1.0:
            cw2, ch2 = int(CAM_W * sc), int(CAM_H * sc)
            cam = cam.resize((cw2, ch2), Image.BICUBIC)
            cx, cy = (W - cw2) // 2, CAM_Y + (CAM_H - ch2) // 2
        if a_out > 0:
            sh = 16
            box = Image.new("RGBA", (cw2 + 16 + sh, ch2 + 16 + sh), (0, 0, 0, 0))
            bd = ImageDraw.Draw(box)
            bd.rounded_rectangle([sh, sh, cw2 + 15 + sh, ch2 + 15 + sh], 32, fill=(10, 10, 10, int(255 * a_out)))
            bd.rounded_rectangle([0, 0, cw2 + 15, ch2 + 15], 32, fill=(10, 10, 10, int(255 * a_out)))
            img.paste(box, (cx - 8, cy - 8), box)
            m = cam_mask if (cw2, ch2) == (CAM_W, CAM_H) else cam_mask.resize((cw2, ch2))
            if a_out < 1: m = m.point(lambda v: int(v * a_out))
            img.paste(cam, (cx, cy), m)
            # zócalo del conductor (entra después del gancho)
            np_ = ease_back((t - chap_start[1] - 0.3) / 0.4)
            if np_ > 0.01 and a_out > 0.5:
                img.paste(NAME, (int(CAM_X - 20 - (1 - np_) * 500), CAM_Y + CAM_H - 70), NAME)
            draw_caption(img, t)
    if T_SPEECH <= t < T_END0:
        img = clip_frame(int(round((t - T_SPEECH) * FPS))).convert("RGBA")
        img.alpha_composite(CLIP_OV)
        d = ImageDraw.Draw(img)
        d.rectangle([0, 1904, W, 1920], fill=(10, 10, 10))
        d.rectangle([0, 1906, int(W * pr), 1918], fill=WHITE)
    if t >= T_END0:
        p = ease_back((t - T_END0 - 0.2) / 0.5)
        if p > 0:
            lg = LOGO_END.resize((max(1, int(LOGO_END.width * p)), max(1, int(LOGO_END.height * p))), Image.LANCZOS)
            img.paste(lg, ((W - lg.width) // 2, 700 - lg.height // 2), lg)
        q = ease((t - T_END0 - 0.6) / 0.4)
        if q > 0:
            d = ImageDraw.Draw(img)
            s1 = "HACEMOS RUIDO."
            d.text(((W - END_F1.getlength(s1)) / 2, 860 + (1 - q) * 30), s1, font=END_F1, fill=BLACK)
        q2 = ease((t - T_END0 - 0.9) / 0.4)
        if q2 > 0:
            p1 = pill("SÁBADO DE GLORIAS", font(F_TIT, 46), LIME, BLACK, padx=34, pady=16)
            img.paste(p1, ((W - p1.width) // 2, int(1010 + (1 - q2) * 30)), p1)
            d = ImageDraw.Draw(img)
            s2 = "Sábados de 14 a 18 h"
            s3 = "LV7 Radio Tucumán · con Charly Moreno"
            d.text(((W - END_F2.getlength(s2)) / 2, 1130), s2, font=END_F2, fill=BLACK)
            d.text(((W - END_F3.getlength(s3)) / 2, 1182), s3, font=END_F3, fill=BLACK)
        q3 = ease_back((t - T_END0 - 1.3) / 0.45)
        if q3 > 0.01:
            img.paste(KICK_PILL, ((W - KICK_PILL.width) // 2, int(1270 + (1 - q3) * 40)), KICK_PILL)
    if t < HOOK_END:
        fr = hook_frame(t)
        z = 1.08 - 0.06 * t / HOOK_LEN   # leve movimiento (no corre las marcas: se recorta desde el centro y se tapa con margen)
        img = fr.convert("RGBA")
        img.alpha_composite(HOOK_OV)
        d = ImageDraw.Draw(img)
        # punto que titila + "ADELANTO" arriba
        if int(t * 2.5) % 2 == 0:
            d.ellipse([60, 178, 84, 202], fill=LIME)
        d.text((96, 170), "ADELANTO", font=font(F_TIT, 34), fill=WHITE)
        draw_caption(img, t, on_video=True, y0=1180)
    elif t < starts[1]:
        img = BASE.copy()
        for i, (yq, dirn) in enumerate(MQ_ROWS):
            off = int((t * 400 * (1 + 0.15 * (i % 3))) * -1) % mq_w   # la marquesina "rebobina" rápido
            img.paste(MQ, (-off, yq), MQ)
        d = ImageDraw.Draw(img)
        q = ease_back((t - HOOK_END - 0.1) / 0.35)
        if q > 0.01:
            rewind_icon(d, W / 2, 700, 170 * q, BLACK)
            f1 = font(F_TIT, 92)
            for i, ln in enumerate(["EMPECEMOS", "POR EL", "PRINCIPIO"]):
                d.text(((W - f1.getlength(ln)) / 2, 840 + i * 108 + (1 - q) * 40), ln, font=f1, fill=BLACK)
        img.paste(LOGO_TOP, ((W - LOGO_TOP.width) // 2, 60), LOGO_TOP)
    for tb in (HOOK_END, starts[1], T_SPEECH, T_END0):
        if tb - 0.25 < t < tb + 0.3:
            fl = max(0.0, 1 - abs(t - tb) / 0.28) ** 1.3
            img = Image.blend(img.convert("RGB"), Image.new("RGB", (W, H), WHITE), min(fl, 1) * 0.95)
    frame = img.convert("RGB")
    if PREVIEW:
        frame.save(f"{S}/out/prev_{f:05d}.png")
    else:
        enc.stdin.write(frame.tobytes())
        if f % 150 == 0: print("frame", f, "/", NF, flush=True)
enc.stdin.close(); enc.wait()
print("listo")
