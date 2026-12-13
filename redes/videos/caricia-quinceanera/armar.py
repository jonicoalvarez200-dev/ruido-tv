# Arma el clip vertical (1080x1920) "La historia de Quinceañera" a partir de caricia1.mp4 (Drive).
# Uso: python3 armar.py <caricia1.mp4> <carpeta_salida>
# Necesita: ffmpeg con libass, Pillow, transcript.json (hecho con tr.py / faster-whisper).
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "../../.."))
FONTS = os.path.join(REPO, "assets/fuentes")
LOGO = os.path.join(REPO, "marca/02-logos/v1/logo-principal-transparente-para-fondo-oscuro.png")
NEGRO, BLANCO, LIMA, GRIS = "#0A0A0A", "#FFFFFF", "#D7FF1F", "#2A2A2A"
W, H = 1080, 1920

# Tramos elegidos del original (segundos) y el cartel de "capítulo" de cada uno.
SEGS = [
    (40.55, 55.90, "NO NACIÓ COMO VALS"),
    (63.75, 68.25, "1990 · LLEGAN DESDE PERÚ"),
    (75.10, 80.55, "1990 · LLEGAN DESDE PERÚ"),
    (118.42, 127.62, "DISCO DE ORO Y PLATINO"),
    (153.05, 165.42, "EL DETALLE DE LOS RULEROS"),
    (198.80, 205.90, "SÁBADO DE GLORIAS"),
]
# Cámara dentro del marco del original (1092x614)
CROP = (440, 400, 310, 82)  # ancho, alto, x, y
CAM_W, CAM_H, CAM_Y = 1000, 909, 470
CAM_X = (W - CAM_W) // 2

def font(name, size): return ImageFont.truetype(os.path.join(FONTS, name), size)

def centered(d, y, text, f, fill):
    w = d.textlength(text, font=f); d.text(((W - w) / 2, y), text, font=f, fill=fill)

# ---------- Fondo fijo ----------
bg = Image.new("RGB", (W, H), NEGRO); d = ImageDraw.Draw(bg)
logo = Image.open(LOGO).convert("RGBA"); lh = 64
logo = logo.resize((int(logo.width * lh / logo.height), lh), Image.LANCZOS)
bg.paste(logo, ((W - logo.width) // 2, 150), logo)
centered(d, 250, "LA HISTORIA DE", font("ArchivoBlack-Regular.ttf", 54), BLANCO)
centered(d, 312, "QUINCEAÑERA", font("ArchivoBlack-Regular.ttf", 104), LIMA)
# marco de cámara
d.rounded_rectangle([CAM_X - 8, CAM_Y - 8, CAM_X + CAM_W + 7, CAM_Y + CAM_H + 7], 22, fill=LIMA)
# ficha del programa debajo de la cámara
y0 = CAM_Y + CAM_H + 48
d.rounded_rectangle([CAM_X, y0, CAM_X + CAM_W, y0 + 150], 18, fill=GRIS)
d.rounded_rectangle([CAM_X + 24, y0 + 27, CAM_X + 120, y0 + 123], 16, fill=LIMA)
fr = font("ArchivoBlack-Regular.ttf", 62); rw = d.textlength("R", font=fr)
d.text((CAM_X + 72 - rw / 2, y0 + 33), "R", font=fr, fill=NEGRO)
d.text((CAM_X + 150, y0 + 26), "SÁBADO DE GLORIAS · CHARLY MORENO", font=font("ArchivoBlack-Regular.ttf", 36), fill=BLANCO)
d.text((CAM_X + 150, y0 + 82), "Sábados de 14 a 18 HS · LV7 Radio Tucumán", font=font("Inter-SemiBold.ttf", 34), fill=LIMA)
bg.save(os.path.join(OUT, "fondo.png"))

# ---------- Carteles de capítulo ----------
fc = font("ArchivoBlack-Regular.ttf", 40)
chips, t = [], 0.0
for i, (a, b, label) in enumerate(SEGS):
    if chips and chips[-1][2] == label:
        chips[-1][1] = t + (b - a)
    else:
        chips.append([t, t + (b - a), label])
    t += b - a
TOTAL = t
for i, (a, b, label) in enumerate(chips):
    im = Image.new("RGBA", (W, 90), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    tw = dd.textlength(label, font=fc); x0 = (W - tw) / 2 - 28
    dd.rounded_rectangle([x0, 4, x0 + tw + 56, 84], 40, fill=LIMA)
    dd.text((x0 + 28, 14), label, font=fc, fill=NEGRO)
    im.save(os.path.join(OUT, f"chip{i}.png"))

# ---------- Subtítulos (ASS, palabra actual en lima) ----------
FIX = {"quinceañera": "QUINCEAÑERA", "perú": "PERÚ"}
words = []
for s in json.load(open(os.path.join(HERE, "transcript.json"))):
    for w in s["words"]: words.append((w["s"], w["e"], w["w"].strip()))
out_words, off = [], 0.0
for a, b, _ in SEGS:
    for ws, we, txt in words:
        if ws >= a - 0.05 and ws < b - 0.05:
            out_words.append([off + ws - a, off + min(we, b) - a, txt.upper().strip(",.")])
    off += b - a
# arreglos: "15 añera" -> QUINCEAÑERA ; "sábados de gloria" -> SÁBADO DE GLORIAS
fixed = []
for w in out_words:
    if w[2] == "AÑERA" and fixed and fixed[-1][2] == "15":
        fixed[-1][1] = w[1]; fixed[-1][2] = "QUINCEAÑERA"; continue
    if w[2] == "GLORIA": w[2] = "GLORIAS"
    if w[2] == "SÁBADOS" and fixed and fixed[-1][2] == "EN": w[2] = "SÁBADO"
    fixed.append(w)
# grupos de hasta 3 palabras, sin cruzar cortes
groups, cur = [], []
for w in fixed:
    if cur and (len(cur) == 3 or w[0] - cur[-1][1] > 0.6 or len(" ".join(x[2] for x in cur + [w])) > 22):
        groups.append(cur); cur = []
    cur.append(w)
if cur: groups.append(cur)

def ts(x):
    h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f"{h}:{m:02d}:{s:05.2f}"

ev = []
for g in groups:
    for i, w in enumerate(g):
        st = w[0]
        en = g[i + 1][0] if i + 1 < len(g) else w[1] + 0.25
        txt = " ".join(("{\\c&H1FFFD7&}" + x[2] + "{\\c&HFFFFFF&}") if j == i else x[2] for j, x in enumerate(g))
        ev.append(f"Dialogue: 0,{ts(st)},{ts(en)},Cap,,0,0,0,,{txt}")
ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Archivo Black,82,&H00FFFFFF,&H00FFFFFF,&H000A0A0A,&H80000000,0,0,0,0,100,100,0,0,1,7,3,2,60,60,{H - (CAM_Y + CAM_H) + 40},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "\n".join(ev) + "\n"
open(os.path.join(OUT, "subs.ass"), "w").write(ass)

# ---------- ffmpeg ----------
cw, ch, cx, cy = CROP
fc_parts, vlabels = [], []
for i, (a, b, _) in enumerate(SEGS):
    fc_parts.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}]")
    fc_parts.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={b-a-0.04:.2f}:d=0.04[a{i}]")
    vlabels.append(f"[v{i}][a{i}]")
n = len(SEGS)
fc_parts.append("".join(vlabels) + f"concat=n={n}:v=1:a=1[vc][ac]")
fc_parts.append(f"[vc]crop={cw}:{ch}:{cx}:{cy},scale={CAM_W}:{CAM_H}:flags=lanczos,unsharp=5:5:0.6,eq=contrast=1.05:saturation=1.1,fps=30[cam]")
fc_parts.append(f"[1:v][cam]overlay={CAM_X}:{CAM_Y}[b0]")
last = "b0"
for i, (a, b, _) in enumerate(chips):
    fc_parts.append(f"[{last}][{i+2}:v]overlay=0:{CAM_Y + 22}:enable='between(t,{a:.2f},{b:.2f})'[c{i}]")
    last = f"c{i}"
# barra de progreso en el borde inferior de la cámara
fc_parts.append(f"color=c=0xD7FF1F:s={W}x8:r=30[bar]")
fc_parts.append(f"[{last}][bar]overlay=x='-{W}+{W}*t/{TOTAL:.2f}':y={CAM_Y + CAM_H + 16}[pb]")
fc_parts.append(f"[pb]crop={W}:{H}:0:0,ass={os.path.join(OUT,'subs.ass')}:fontsdir={FONTS},format=yuv420p[vout]")
fc_parts.append("[ac]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]")

cmd = ["ffmpeg", "-y", "-v", "error", "-i", SRC, "-loop", "1", "-framerate", "30", "-i", os.path.join(OUT, "fondo.png")]
for i in range(len(chips)): cmd += ["-loop", "1", "-framerate", "30", "-i", os.path.join(OUT, f"chip{i}.png")]
cmd += ["-filter_complex", ";".join(fc_parts), "-map", "[vout]", "-map", "[aout]", "-t", f"{TOTAL:.2f}",
        "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-profile:v", "high", "-c:a", "aac", "-b:a", "192k",
        "-movflags", "+faststart", os.path.join(OUT, "ruidotv-quinceanera-caricia-v1.mp4")]
subprocess.run(cmd, check=True)
print("listo", TOTAL)
