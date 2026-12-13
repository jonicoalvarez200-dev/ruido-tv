# Arma el reel vertical (1080x1920) "La historia de Quinceañera" (Grupo Karicia).
# v3: sin el cartel del estribillo ni el crédito. v2: sin el ruido del 0:19, imágenes del show de Karicia entre medio, cierre con el estribillo y placa de RUIDO TV.
# Uso: python3 armar.py <caricia1.mp4> <video_show_karicia.mp4> <carpeta_salida>
#   caricia1.mp4 = Drive, carpeta "Sábados de Gloria" · video del show = el que mandó el dueño por WhatsApp.
# Necesita: ffmpeg con libass, Pillow y transcript.json (hecho con tr.py / faster-whisper).
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

SRC, SHOW, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "../../.."))
FONTS = os.path.join(REPO, "assets/fuentes")
LOGO = os.path.join(REPO, "marca/02-logos/v1/logo-principal-transparente-para-fondo-oscuro.png")
NEGRO, BLANCO, LIMA, GRIS = "#0A0A0A", "#FFFFFF", "#D7FF1F", "#2A2A2A"
W, H, FPS = 1080, 1920, 30

# Tramos de Charly (segundos del original), cartel de capítulo y si se ve el show en lugar de la cámara.
SEGS = [
    (40.55, 55.90, "NO NACIÓ COMO VALS", False),
    (63.75, 67.10, "1990 · LLEGAN DESDE PERÚ", True),   # corta antes del ruido (era el 0:19 de la v1)
    (75.10, 80.55, "1990 · LLEGAN DESDE PERÚ", True),
    (118.42, 127.62, "DISCO DE ORO Y PLATINO", True),
    (153.05, 165.42, "EL DETALLE DE LOS RULEROS", False),
    (198.80, 205.90, "SÁBADO DE GLORIAS", False),
]
BROLL_FROM = 12.0                 # desde dónde se toman imágenes del show para los tramos con True
CORO = (46.40, 67.00)             # estribillo en el video del show
COLA = 3.5                        # el estribillo sigue sonando (y se apaga) durante la placa final
CREDITO = "Imágenes: VDj Cristian Ruiz · Tucumán"
CROP = (440, 400, 310, 82)        # cámara dentro del marco del original (1092x614)
SHOW_CROP = (544, 494, 240, 0)    # centro del video del show (deja afuera las marcas de agua de las esquinas)
CAM_W, CAM_H, CAM_Y = 1000, 909, 470
CAM_X = (W - CAM_W) // 2

def font(name, size): return ImageFont.truetype(os.path.join(FONTS, name), size)
def centered(d, y, text, f, fill, w=W):
    tw = d.textlength(text, font=f); d.text(((w - tw) / 2, y), text, font=f, fill=fill)

# ---------- Fondo fijo ----------
bg = Image.new("RGB", (W, H), NEGRO); d = ImageDraw.Draw(bg)
logo_src = Image.open(LOGO).convert("RGBA")
def logo_h(h): return logo_src.resize((int(logo_src.width * h / logo_src.height), h), Image.LANCZOS)
lg = logo_h(64); bg.paste(lg, ((W - lg.width) // 2, 150), lg)
centered(d, 250, "LA HISTORIA DE", font("ArchivoBlack-Regular.ttf", 54), BLANCO)
centered(d, 312, "QUINCEAÑERA", font("ArchivoBlack-Regular.ttf", 104), LIMA)
d.rounded_rectangle([CAM_X - 8, CAM_Y - 8, CAM_X + CAM_W + 7, CAM_Y + CAM_H + 7], 22, fill=LIMA)
y0 = CAM_Y + CAM_H + 48
d.rounded_rectangle([CAM_X, y0, CAM_X + CAM_W, y0 + 150], 18, fill=GRIS)
d.rounded_rectangle([CAM_X + 24, y0 + 27, CAM_X + 120, y0 + 123], 16, fill=LIMA)
fr = font("ArchivoBlack-Regular.ttf", 62); rw = d.textlength("R", font=fr)
d.text((CAM_X + 72 - rw / 2, y0 + 33), "R", font=fr, fill=NEGRO)
d.text((CAM_X + 150, y0 + 26), "SÁBADO DE GLORIAS · CHARLY MORENO", font=font("ArchivoBlack-Regular.ttf", 36), fill=BLANCO)
d.text((CAM_X + 150, y0 + 82), "Sábados de 14 a 18 HS · LV7 Radio Tucumán", font=font("Inter-SemiBold.ttf", 34), fill=LIMA)
bg.save(os.path.join(OUT, "fondo.png"))

# ---------- Línea de tiempo ----------
VOZ = sum(b - a for a, b, _, _ in SEGS)
CORO_D = CORO[1] - CORO[0]
MAIN = VOZ + CORO_D
TOTAL = MAIN + COLA

def chip_png(label, path):
    fc = font("ArchivoBlack-Regular.ttf", 40)
    im = Image.new("RGBA", (W, 90), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    tw = dd.textlength(label, font=fc); x0 = (W - tw) / 2 - 28
    dd.rounded_rectangle([x0, 4, x0 + tw + 56, 84], 40, fill=LIMA)
    dd.text((x0 + 28, 14), label, font=fc, fill=NEGRO)
    im.save(path)

chips, t = [], 0.0
for a, b, label, _ in SEGS:
    if chips and chips[-1][2] == label: chips[-1][1] = t + (b - a)
    else: chips.append([t, t + (b - a), label])
    t += b - a
for i, (_, _, label) in enumerate(chips): chip_png(label, os.path.join(OUT, f"chip{i}.png"))

# crédito de las imágenes del show (se muestra cuando se ven)
cr = Image.new("RGBA", (W, 60), (0, 0, 0, 0)); dc = ImageDraw.Draw(cr)
fcr = font("Inter-SemiBold.ttf", 26); tw = dc.textlength(CREDITO, font=fcr)
dc.rounded_rectangle([(W - tw) / 2 - 16, 8, (W + tw) / 2 + 16, 52], 12, fill=(10, 10, 10, 170))
dc.text(((W - tw) / 2, 13), CREDITO, font=fcr, fill=BLANCO)
cr.save(os.path.join(OUT, "credito.png"))
broll_win, t = [], 0.0
for a, b, _, broll in SEGS:
    if broll: broll_win.append((t, t + b - a))
    t += b - a
broll_win.append((VOZ, MAIN))

# ---------- Placa final RUIDO TV (cuadros animados) ----------
pdir = os.path.join(OUT, "placa"); os.makedirs(pdir, exist_ok=True)
nfr = int(round(COLA * FPS))
f_slog = font("ArchivoBlack-Regular.ttf", 64); f_prog = font("ArchivoBlack-Regular.ttf", 44); f_hora = font("Inter-SemiBold.ttf", 40)
def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
for n in range(nfr):
    tt = n / FPS
    im = Image.new("RGB", (W, H), NEGRO); dd = ImageDraw.Draw(im)
    # barra lima que barre de izquierda a derecha
    bw = int(W * ease(tt / 0.45)); dd.rectangle([0, 0, bw, 14], fill=LIMA); dd.rectangle([W - bw, H - 14, W, H], fill=LIMA)
    s = 0.6 + 0.4 * ease(tt / 0.5) + (0.04 * (1 - ease((tt - 0.5) / 0.3)) if tt > 0.5 else 0)
    lgx = logo_h(max(10, int(200 * s)))
    alpha = ease(tt / 0.3)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    layer.paste(lgx, ((W - lgx.width) // 2, 820 - lgx.height // 2), lgx)
    if alpha < 1: layer.putalpha(layer.getchannel("A").point(lambda v: int(v * alpha)))
    im.paste(layer, (0, 0), layer); dd = ImageDraw.Draw(im)
    def fade_text(y, text, f, color, start):
        a = ease((tt - start) / 0.35)
        if a <= 0: return
        c = tuple(int(int(color[i:i + 2], 16) * a + 10 * (1 - a)) for i in (1, 3, 5))
        centered(dd, y + int(30 * (1 - a)), text, f, c)
    fade_text(1000, "Hacemos ruido.", f_slog, LIMA, 0.55)
    fade_text(1200, "SÁBADO DE GLORIAS", f_prog, BLANCO, 0.9)
    fade_text(1265, "Sábados de 14 a 18 HS", f_hora, BLANCO, 1.05)
    fade_text(1320, "En vivo por RUIDO TV y LV7 Radio Tucumán", f_hora, "#BFBFBF", 1.2)
    im.save(os.path.join(pdir, f"p{n:03d}.png"))

# ---------- Subtítulos (ASS, palabra actual en lima) ----------
words = []
for s in json.load(open(os.path.join(HERE, "transcript.json"))):
    for w in s["words"]: words.append((w["s"], w["e"], w["w"].strip()))
out_words, off = [], 0.0
for a, b, _, _ in SEGS:
    for ws, we, txt in words:
        if a - 0.05 <= ws < b - 0.05:
            out_words.append([off + ws - a, off + min(we, b) - a, txt.upper().strip(",.")])
    off += b - a
fixed = []
for w in out_words:
    if w[2] == "AÑERA" and fixed and fixed[-1][2] == "15":
        fixed[-1][1] = w[1]; fixed[-1][2] = "QUINCEAÑERA"; continue
    if w[2] == "CARICIA": w[2] = "KARICIA"
    if w[2] == "GLORIA": w[2] = "GLORIAS"
    if w[2] == "SÁBADOS" and fixed and fixed[-1][2] == "EN": w[2] = "SÁBADO"
    fixed.append(w)
groups, cur = [], []
for w in fixed:
    if cur and (len(cur) == 3 or w[0] - cur[-1][1] > 0.6 or len(" ".join(x[2] for x in cur + [w])) > 22):
        groups.append(cur); cur = []
    cur.append(w)
if cur: groups.append(cur)
def ts(x): return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"
ev = []
for g in groups:
    for i, w in enumerate(g):
        en = g[i + 1][0] if i + 1 < len(g) else min(w[1] + 0.25, VOZ)
        txt = " ".join(("{\\c&H1FFFD7&}" + x[2] + "{\\c&HFFFFFF&}") if j == i else x[2] for j, x in enumerate(g))
        ev.append(f"Dialogue: 0,{ts(w[0])},{ts(en)},Cap,,0,0,0,,{txt}")
ev.append(f"Dialogue: 0,{ts(VOZ + 0.3)},{ts(MAIN)},Coro,,0,0,0,,QUINCEAÑERA\\N{{\\fs44\\c&HFFFFFF&}}GRUPO KARICIA")
ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Archivo Black,82,&H00FFFFFF,&H00FFFFFF,&H000A0A0A,&H80000000,0,0,0,0,100,100,0,0,1,7,3,2,60,60,{H - (CAM_Y + CAM_H) + 40},1
Style: Coro,Archivo Black,96,&H001FFFD7,&H00FFFFFF,&H000A0A0A,&H80000000,0,0,0,0,100,100,0,0,1,8,3,2,60,60,{H - (CAM_Y + CAM_H) + 40},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "\n".join(ev) + "\n"
open(os.path.join(OUT, "subs.ass"), "w").write(ass)

# ---------- ffmpeg ----------
cw, ch, cx, cy = CROP; sw, sh, sx, sy = SHOW_CROP
look = f"scale={CAM_W}:{CAM_H}:flags=lanczos,unsharp=5:5:0.6,eq=contrast=1.05:saturation=1.1,fps={FPS},setsar=1,format=yuv420p"
fc, cams, voces, bpos = [], [], [], BROLL_FROM
for i, (a, b, _, broll) in enumerate(SEGS):
    if broll:
        fc.append(f"[1:v]trim={bpos}:{bpos + b - a},setpts=PTS-STARTPTS,crop={sw}:{sh}:{sx}:{sy},{look}[cam{i}]"); bpos += b - a
    else:
        fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,crop={cw}:{ch}:{cx}:{cy},{look}[cam{i}]")
    fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={b - a - 0.04:.2f}:d=0.04[voz{i}]")
    cams.append(f"[cam{i}]"); voces.append(f"[voz{i}]")
n = len(SEGS)
fc.append(f"[1:v]trim={CORO[0]}:{CORO[1]},setpts=PTS-STARTPTS,crop={sw}:{sh}:{sx}:{sy},{look}[camc]")
fc.append("".join(cams) + f"[camc]concat=n={n + 1}:v=1:a=0[cam]")
fc.append("".join(voces) + f"concat=n={n}:v=0:a=1,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,aformat=channel_layouts=stereo[voz]")
fc.append(f"[1:a]atrim={CORO[0]}:{CORO[1] + COLA},asetpts=PTS-STARTPTS,afade=t=in:d=0.12,afade=t=out:st={CORO_D + 0.3:.2f}:d={COLA - 0.3:.2f},"
          f"loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000,aformat=channel_layouts=stereo[mus]")
fc.append("[voz][mus]concat=n=2:v=0:a=1[aout]")
fc.append(f"[2:v][cam]overlay={CAM_X}:{CAM_Y}:shortest=1[b0]")
last = "b0"
for i, (a, b, _) in enumerate(chips):
    fc.append(f"[{last}][{i + 4}:v]overlay=0:{CAM_Y + 22}:enable='between(t,{a:.2f},{b:.2f})'[c{i}]"); last = f"c{i}"
en = "+".join(f"between(t,{a:.2f},{b:.2f})" for a, b in broll_win)
fc.append(f"[{last}]null[cr]")  # v3: sin crédito en pantalla (pedido del dueño)
fc.append(f"color=c=0xD7FF1F:s={W}x8:r={FPS}[bar]")
fc.append(f"[cr][bar]overlay=x='-{W}+{W}*t/{MAIN:.2f}':y={CAM_Y + CAM_H + 16}[pb]")
fc.append(f"[pb]ass={os.path.join(OUT, 'subs.ass')}:fontsdir={FONTS},trim=0:{MAIN:.3f},setpts=PTS-STARTPTS,format=yuv420p[main]")
fc.append(f"[{len(chips) + 4}:v]fps={FPS},setsar=1,format=yuv420p[placa]")
fc.append("[main][placa]concat=n=2:v=1:a=0[vout]")

cmd = ["ffmpeg", "-y", "-v", "error", "-i", SRC, "-i", SHOW,
       "-loop", "1", "-framerate", str(FPS), "-t", f"{MAIN:.3f}", "-i", os.path.join(OUT, "fondo.png"),
       "-loop", "1", "-framerate", str(FPS), "-i", os.path.join(OUT, "credito.png")]
for i in range(len(chips)): cmd += ["-loop", "1", "-framerate", str(FPS), "-i", os.path.join(OUT, f"chip{i}.png")]
cmd += ["-framerate", str(FPS), "-i", os.path.join(pdir, "p%03d.png")]
cmd += ["-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "[aout]", "-t", f"{TOTAL:.3f}",
        "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-profile:v", "high", "-r", str(FPS),
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
        os.path.join(OUT, "ruidotv-quinceanera-karicia-v2.mp4")]
subprocess.run(cmd, check=True)
print(f"listo: voz {VOZ:.1f}s + estribillo {CORO_D:.1f}s + placa {COLA}s = {TOTAL:.1f}s")
