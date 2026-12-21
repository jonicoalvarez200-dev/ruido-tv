#!/usr/bin/env python3
"""Arma el video vertical 9:16 de Charly hablando de 'San Francisco'."""
import json, subprocess, os
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
LIMA, NEGRO, BLANCO, GRIS = "#D7FF1F", "#0A0A0A", "#FFFFFF", "#2A2A2A"
REPO = "/home/user/ruido-tv"
FONTS = f"{REPO}/assets/fuentes"
D = os.path.dirname(os.path.abspath(__file__))
OUT = f"{D}/out"; os.makedirs(OUT, exist_ok=True)

# (archivo, inicio, fin) en segundos del original
SEGS = [
    ("sf2", 0.00, 8.50),     # gancho: himno de una generacion
    ("sf1", 16.60, 22.00),   # mas de uno se siente identificado
    ("sf2", 36.62, 43.12),   # la canto McKenzie, la escribio Phillips
    ("sf2", 54.42, 59.15),   # en 1967 Phillips organizaba
    ("sf2", 63.74, 66.30),   # el festival de Monterey
    ("sf2", 74.12, 80.78),   # preocupacion por los hippies
    ("sf2", 80.78, 106.55),  # la idea, 20 minutos, asi nacio
    ("sf2", 141.48, 167.30), # corona de flores + cierre
]

# Video: recorte de la camara dentro del marco horizontal (1092x614)
CAM_Y, CAM_H = 80, 402
VID_Y, VID_W, VID_H = 360, 1080, 1034  # donde va en el vertical

# ---------- 1. Fondo y graficos fijos ----------
def font(name, size): return ImageFont.truetype(f"{FONTS}/{name}", size)

bg = Image.new("RGBA", (W, H), NEGRO)
dr = ImageDraw.Draw(bg)
logo = Image.open(f"{REPO}/marca/02-logos/v1/logo-principal-transparente-para-fondo-oscuro.png").convert("RGBA")
logo = logo.crop(logo.getbbox()); lw = 230; logo = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS)
bg.alpha_composite(logo, (60, 62))
# etiqueta programa a la derecha
f_tag = font("Inter-ExtraBold.ttf", 30)
tag = "SÁBADO DE GLORIAS"
tw = dr.textlength(tag, font=f_tag)
dr.rounded_rectangle((W - 60 - tw - 40, 70, W - 60, 124), radius=27, fill=LIMA)
dr.text((W - 60 - tw - 20, 97), tag, font=f_tag, fill=NEGRO, anchor="lm")
# titulo
f_t1 = font("ArchivoBlack-Regular.ttf", 54); f_t2 = font("ArchivoBlack-Regular.ttf", 96)
dr.text((W/2, 200), "¿CÓMO NACIÓ", font=f_t1, fill=BLANCO, anchor="mm")
dr.text((W/2, 290), "SAN FRANCISCO?", font=f_t2, fill=LIMA, anchor="mm")
# marco del video
dr.rectangle((0, VID_Y - 6, W, VID_Y + VID_H + 5), fill=LIMA)
# zocalo abajo
f_n = font("ArchivoBlack-Regular.ttf", 44); f_s = font("Inter-SemiBold.ttf", 30)
zy = 1640
iso = Image.open(f"{REPO}/marca/02-logos/v1/isotipo-lima.png").convert("RGBA").resize((96, 96), Image.LANCZOS)
dr.rounded_rectangle((60, zy, W - 60, zy + 130), radius=22, fill=GRIS)
bg.alpha_composite(iso, (77, zy + 17))
dr.text((196, zy + 44), "CHARLY MORENO", font=f_n, fill=BLANCO, anchor="lm")
dr.text((196, zy + 94), "Sábado de Glorias · Sábados 14 a 18 h · LV7", font=f_s, fill=LIMA, anchor="lm")
dr.text((W/2, zy + 190), "Hacemos ruido.", font=font("Inter-SemiBold.ttf", 30), fill="#8A8A8A", anchor="mm")
bg.convert("RGB").save(f"{OUT}/fondo.png")

# ---------- 2. Subtitulos (ASS, palabra activa en lima) ----------
FIX = {"Monterrey": "Monterey", "sábados": "Sábado", "glorias.": "Glorias.", "20": "20"}
words_by = {f: [w for s in json.load(open(f"{D}/{f}.json")) for w in s["w"]] for f in ("sf1", "sf2")}

def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

events, t0 = [], 0.0
for f, a, b in SEGS:
    ws = [w for w in words_by[f] if w[0] >= a - 0.05 and w[0] < b - 0.05]
    out = []
    for i, (s, e, txt) in enumerate(ws):
        txt = txt.strip(); txt = FIX.get(txt, txt)
        nxt = ws[i + 1][0] if i + 1 < len(ws) else b
        e = min(max(e, s + 0.15), nxt, b)
        out.append([t0 + s - a, t0 + e - a, txt])
    # agrupar en bloques de hasta 3 palabras, cortando en puntuacion
    chunks, cur = [], []
    for w in out:
        cur.append(w)
        if len(cur) == 3 or w[2][-1] in ".,?!" or len(" ".join(x[2] for x in cur)) > 16:
            chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    for ch in chunks:
        for j, w in enumerate(ch):
            st = w[0]; en = ch[j + 1][0] if j + 1 < len(ch) else w[1] + 0.25
            en = min(en, t0 + (b - a))
            parts = []
            for k, x in enumerate(ch):
                t = x[2].upper()
                parts.append("{\\c&H1FFFD7&}" + t + "{\\c&HFFFFFF&}" if k == j else t)
            events.append((st, en, " ".join(parts)))
    t0 += b - a
TOTAL = t0

ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Archivo Black,74,&H00FFFFFF,&H00FFFFFF,&H000A0A0A,&H990A0A0A,0,0,0,0,100,100,0,0,1,7,3,2,60,60,{H - 1560}

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
for st, en, txt in events:
    if en > st:
        ass += f"Dialogue: 0,{ts(st)},{ts(en)},Sub,,0,0,0,,{txt}\n"
open(f"{OUT}/subs.ass", "w").write(ass)

# ---------- 3. Video ----------
# alterna encuadre abierto / cerrado entre cortes para disimular los saltos
CROPS = [(420, 330), (360, 370)]  # (ancho, x) ; alto proporcional
inputs, fc, cat = [], [], ""
for i, (f, a, b) in enumerate(SEGS):
    inputs += ["-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", f"{D}/src/{f}.mp4"]
    cw, cx = CROPS[i % 2]
    ch = round(cw * VID_H / VID_W); cy = CAM_Y + (CAM_H - ch) // 2 if ch < CAM_H else CAM_Y
    ch = min(ch, CAM_H)
    d = b - a
    fc.append(f"[{i}:v]crop={cw}:{ch}:{cx}:{cy},scale={VID_W}:{VID_H}:flags=lanczos,unsharp=5:5:0.6,setsar=1,fps=30[v{i}]")
    fc.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d=0.04,afade=t=out:st={d - 0.06:.3f}:d=0.06[a{i}]")
    cat += f"[v{i}][a{i}]"
n = len(SEGS)
bgi = n
inputs += ["-loop", "1", "-framerate", "30", "-i", f"{OUT}/fondo.png"]
fc.append(f"{cat}concat=n={n}:v=1:a=1[cv][ca]")
fc.append(f"[{bgi}:v][cv]overlay=0:{VID_Y}:shortest=1,format=yuv420p,subtitles={OUT}/subs.ass:fontsdir={FONTS}[vo]")
fc.append("[ca]loudnorm=I=-14:TP=-1.5:LRA=11[ao]")
cmd = ["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc),
       "-map", "[vo]", "-map", "[ao]", "-t", f"{TOTAL:.3f}",
       "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-profile:v", "high", "-pix_fmt", "yuv420p",
       "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart",
       f"{OUT}/charly-san-francisco-vertical.mp4"]
subprocess.run(cmd, check=True)
print(f"OK {TOTAL:.1f}s")
