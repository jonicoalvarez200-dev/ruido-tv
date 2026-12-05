#!/usr/bin/env python3
"""Edición del clip corto de Charly Moreno, estilo títulos 'cinematográficos'.
Uso: python3 -I build_short.py <dir_trabajo>
"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

W = sys.argv[1]
SRC = os.path.join(W, "live", "Charly_invitacion_corto.mp4")
FONTS = os.path.join(W, "fonts")
OUT = os.path.join(W, "out")
os.makedirs(OUT, exist_ok=True)
FPS = 30
W_, H_ = 1080, 1920

# --- Cortes (tiempos del clip corto original) -------------------------------
KEEP = [(0.0, 28.80), (33.45, 39.33), (39.80, 52.20)]


def remap(t):
    acc = 0.0
    for a, b in KEEP:
        if t < a:
            return acc
        if t <= b:
            return acc + (t - a)
        acc += b - a
    return acc


CUT_DUR = sum(b - a for a, b in KEEP)
CARD = 3.6  # placa final
TOTAL = CUT_DUR + CARD

# --- Grupos de títulos: (inicio, fin, [(estilo, texto, aparece)]) -----------
# s = serif cursiva blanca, B = condensada roja gigante. Tiempos del original.
G = [
    (0.00, 2.70, [("s", "Por eso volvemos más", 0.00), ("B", "RENOVADOS", 1.62), ("s", "que nunca", 2.12)]),
    (2.70, 4.20, [("s", "Quien les habla", 2.72), ("B", "CHARLY MORENO", 3.34)]),
    (4.20, 6.70, [("s", "tiene el placer de", 4.22), ("B", "INVITARLOS", 5.06), ("s", "a todos ustedes", 5.58)]),
    (6.70, 8.80, [("s", "a aquellas personas", 6.78), ("s", "que, por supuesto,", 7.60)]),
    (8.80, 11.90, [("s", "siempre estuvieron allí", 8.86), ("s", "con un", 10.30), ("B", "MENSAJITO", 10.78)]),
    (11.90, 14.65, [("s", "siempre estuvieron con un", 11.96), ("B", "SALUDO", 13.24), ("s", "y preguntando...", 13.62)]),
    (14.65, 17.05, [("s", "che,", 14.70), ("B", "¿CUÁNDO VUELVE?", 15.00), ("s", "¿Qué es de la vida de Charly?", 15.80)]),
    (17.05, 18.85, [("s", "¿Cuándo vuelve Charly", 17.12), ("B", "A LA RADIO?", 18.14)]),
    (18.85, 21.38, [("s", "Bueno, yo", 18.88), ("B", "NUNCA ME FUI", 19.68), ("s", "gente querida", 20.52)]),
    (21.38, 24.00, [("s", "nunca me fui.", 21.42), ("s", "Mi", 22.10), ("B", "CORAZÓN", 22.24), ("s", "siempre estuvo acá", 22.78)]),
    (24.00, 28.00, [("s", "en esta emisora maravillosa", 24.10), ("B", "LV7", 26.82), ("s", "Radio Tucumán", 27.32)]),
    (28.00, 28.80, [("s", "Y ahora sí...", 28.12)]),
    (33.45, 36.06, [("B", "SÁBADO 5", 33.50), ("s", "de diciembre", 35.00)]),
    (36.06, 39.33, [("s", "es la gran", 36.06), ("B", "INVITACIÓN", 37.10), ("s", "para todos ustedes", 37.80)]),
    (39.80, 44.10, [("s", "a partir de las 2 de la tarde", 39.85), ("B", "DE 14 A 18 HS", 41.94)]),
    (44.10, 46.45, [("s", "vamos a hacer", 44.16), ("B", "SÁBADO DE GLORIAS", 44.82)]),
    (46.45, 48.05, [("s", "Sí, escuchaste bien", 46.50)]),
    (48.05, 52.20, [("B", "SÁBADO DE GLORIAS", 48.10), ("s", "por LV7 Radio Tucumán", 49.16)]),
]

# --- Medición de tipografías -------------------------------------------------
ANTON = os.path.join(FONTS, "Anton-Regular.ttf")
PLAY = os.path.join(FONTS, "PlayfairDisplay-Italic.ttf")
_fa = ImageFont.truetype(ANTON, 100)
_fp = ImageFont.truetype(PLAY, 100)


def width(font, text):
    return font.getlength(text)


MAXW = 960
SERIF_E = 78
K_ANTON = sum(_fa.getmetrics()) / 100.0   # fs ASS = em * K
K_PLAY = sum(_fp.getmetrics()) / 100.0
CAP_TOP_A = 32 / 151.0                    # tope de mayúsculas dentro de la caja ASS (Anton)
TOP_P = 15 / 135.0                        # tope de ascendentes (Playfair)


def big_layout(text, cap=300):
    one = min(cap, MAXW * 100 / width(_fa, text))
    words = text.split()
    if one >= 190 or len(words) == 1 or cap < 190:
        return [text], one
    best = None
    for i in range(1, len(words)):
        a, b = " ".join(words[:i]), " ".join(words[i:])
        if len(words[i - 1]) <= 2:  # no dejar "DE", "A" colgando al final
            continue
        e = min(cap, MAXW * 100 / max(width(_fa, a), width(_fa, b)))
        if best is None or e > best[1]:
            best = ([a, b], e)
    return best


def ts(t):
    t = max(0, t)
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


RED = "&H002A1FE0&"   # #E01F2A
WHITE = "&H00FFFFFF&"


def layout(items, s0, s1, center, top_min, bottom_max, timefn, gap=30):
    """items: (kind, text, at). kind s=serif, B=roja gigante, W=blanca condensada."""
    blocks = []
    for kind, text, at in items:
        if kind == "s":
            e = min(SERIF_E, MAXW * 100 / width(_fp, text))
            blocks.append((kind, [text], e, e * 1.12, at))
        else:
            lines, e = big_layout(text, 300 if kind == "B" else 120)
            blocks.append((kind, lines, e, e * 0.87 * len(lines) + e * 0.10 * (len(lines) - 1), at))
    total = sum(b[3] for b in blocks) + gap * (len(blocks) - 1)
    y = max(top_min, center - total / 2)
    if y + total > bottom_max:
        y = bottom_max - total
    out = []
    for kind, lines, e, h, at in blocks:
        t0 = max(s0, timefn(at))
        if kind == "s":
            fs = e * K_PLAY
            py = y - TOP_P * fs
            out.append(("Serif", t0, s1, f"{{\\an8\\pos(540,{py:.0f})\\fs{fs:.0f}\\fad(160,90)"
                        f"\\move(540,{py+16:.0f},540,{py:.0f},0,220)}}" + lines[0]))
        else:
            fs = e * K_ANTON
            ly = y
            col = "" if kind == "B" else f"\\1c{WHITE}"
            for ln in lines:
                py = ly - CAP_TOP_A * fs
                out.append(("Big", t0, s1, f"{{\\an8\\pos(540,{py:.0f})\\fs{fs:.0f}{col}\\fad(60,90)"
                            f"\\fscx116\\fscy116\\t(0,140,\\fscx100\\fscy100)}}" + ln))
                ly += e * 0.97
        y += h + gap
    return out


ev = []
for g0, g1, items in G:
    ev += layout(items, remap(g0), remap(g1), 1430, 1000, 1840, remap)

# --- Placa final ---------------------------------------------------------------
c0, c1 = CUT_DUR, TOTAL
card = [("s", "Charly Moreno vuelve con", 0.00), ("B", "SÁBADO DE GLORIAS", 0.15),
        ("s", "Sábado 5 de diciembre · de 14 a 18 h", 0.50), ("W", "LV7 RADIO TUCUMÁN", 0.75),
        ("s", "102.7 FM · AM 930", 1.00)]
ev += layout(card, c0, c1, 1000, 300, 1800, lambda d: c0 + d, gap=55)

ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W_}
PlayResY: {H_}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Serif,Playfair Display,84,{WHITE},{WHITE},&H00000000&,&H90000000&,0,1,0,0,100,100,0,0,1,0,4,8,20,20,20,1
Style: Big,Anton,300,{RED},{RED},&H00000000&,&H80000000&,0,0,0,0,100,100,0,0,1,0,6,8,20,20,20,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
for st, a, b, txt in ev:
    ass += f"Dialogue: 0,{ts(a)},{ts(b)},{st},,0,0,0,,{txt}\n"
ASS = os.path.join(OUT, "titulos.ass")
open(ASS, "w").write(ass)

# --- Degradado inferior para legibilidad -------------------------------------
grad = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
d = ImageDraw.Draw(grad)
for yy in range(H_):
    if yy > 820:
        a = min(1.0, (yy - 820) / 900) ** 1.3 * 175
        d.line([(0, yy), (W_, yy)], fill=(8, 4, 2, int(a)))
GRAD = os.path.join(OUT, "degradado.png")
grad.save(GRAD)

# --- Zooms: alternan plano abierto / acercado en cada grupo ------------------
# Zoom solo en los cortes (para disimular el salto), el resto plano fijo
bounds = sorted(set([0.0] + [remap(a) for a, b in KEEP[1:]] + [CUT_DUR]))
segs = [(bounds[i], bounds[i + 1]) for i in range(len(bounds) - 1)]
ZOOMS = [1.00, 1.08]


def run(cmd):
    print(" ".join(cmd[:6]), "...", flush=True)
    subprocess.run(cmd, check=True)


# Paso 1: cortes + escalado a 1080x1920 30 fps (intermedio de alta calidad)
CUT = os.path.join(OUT, "_cortado.mp4")
fc, vl, al = [], [], []
for i, (a, b) in enumerate(KEEP):
    fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}]")
    dur = b - a
    fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={dur-0.04:.3f}:d=0.04[a{i}]")
    vl.append(f"[v{i}][a{i}]")
fc.append("".join(vl) + f"concat=n={len(KEEP)}:v=1:a=1[vc][ac]")
fc.append(f"[vc]fps={FPS},scale={W_}:{H_}:flags=lanczos[vo]")
if not os.path.exists(CUT.replace(".mp4", ".mov")):
  run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-filter_complex", ";".join(fc),
     "-map", "[vo]", "-map", "[ac]", "-c:v", "libx264", "-crf", "12", "-preset", "fast",
     "-c:a", "pcm_s16le", CUT.replace(".mp4", ".mov")])
CUT = CUT.replace(".mp4", ".mov")

# Paso 2: zooms por segmento + color + degradado + títulos + placa final
fc = []
names = []
for i, (a, b) in enumerate(segs):
    z = ZOOMS[i % len(ZOOMS)]
    cw, ch = int(W_ / z) // 2 * 2, int(H_ / z) // 2 * 2
    cx, cy = (W_ - cw) // 2, int((H_ - ch) * 0.28)
    fc.append(f"[0:v]trim={a:.4f}:{b:.4f},setpts=PTS-STARTPTS,crop={cw}:{ch}:{cx}:{cy},scale={W_}:{H_}:flags=lanczos,setsar=1[z{i}]")
    names.append(f"[z{i}]")
fc.append("".join(names) + f"concat=n={len(segs)}:v=1:a=0[zc]")
grade = ("colorbalance=rs=0.06:gs=0.01:bs=-0.06:rm=0.04:bm=-0.04:rh=0.02:bh=-0.03,"
         "eq=contrast=1.10:saturation=1.08:gamma=0.97,"
         "vignette=angle=PI/4.5,noise=alls=5:allf=t")
fc.append(f"[zc]{grade},tpad=stop_mode=clone:stop_duration={CARD}[g]")
fc.append(f"[g]boxblur=40:3:enable='gte(t,{CUT_DUR})',"
          f"eq=brightness=-0.30:saturation=0.7:enable='gte(t,{CUT_DUR})'[gb]")
fc.append("[gb][1:v]overlay=0:0[go]")
fc.append(f"[go]ass={ASS}:fontsdir={FONTS}[vout]")
fc.append(f"[0:a]apad=pad_dur={CARD},afade=t=out:st={CUT_DUR-0.25:.3f}:d=0.25[aout]")
FINAL = os.path.join(OUT, "Charly_invitacion_editado_v1.mp4")
run(["ffmpeg", "-v", "error", "-y", "-i", CUT, "-loop", "1", "-i", GRAD,
     "-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "[aout]",
     "-t", f"{TOTAL:.3f}", "-c:v", "libx264", "-crf", "19", "-preset", "medium",
     "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "aac", "-b:a", "192k",
     "-movflags", "+faststart", FINAL])
print("OK", FINAL, f"{TOTAL:.2f}s")
