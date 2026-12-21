#!/usr/bin/env python3
"""Arma el video vertical 9:16 de Charly hablando de 'San Francisco'."""
import json, subprocess, os
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
LIMA, NEGRO, BLANCO, GRIS = "#D7FF1F", "#0A0A0A", "#FFFFFF", "#2A2A2A"
REPO = "/home/user/ruido-tv"
FONTS = f"{REPO}/assets/fuentes"
D = os.path.dirname(os.path.abspath(__file__))
OUT = f"{D}/out2"; os.makedirs(OUT, exist_ok=True)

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

# ======================= v2: videoclip + placa final =======================
VC = f"{D}/clip/vc.mp4"
SONG0 = 0.5            # donde arranca la musica en el clip
MUSIC_AT = 57.6        # entra justo en "Sí, así nació San Francisco"
OFF = MUSIC_AT - SONG0 # tiempo_salida = tiempo_cancion + OFF
END_T = 41.9 + OFF     # fin de la musica = fin del video (~99 s)
CARD_AT = 37.3 + OFF   # placa despues de "...gentle people there"
TAIL = END_T - TOTAL   # tramo final con la cancion a pleno

# Imagenes de 1967 que tapan la camara mientras Charly sigue hablando:
# (desde, hasta en el video final, desde en el clip)
BROLL = [
    (2.8, 8.3, 8.5),     # "el himno de una generacion..."
    (24.3, 27.6, 14.2),  # "Monterey Internacional Festival Pop"
    (31.0, 34.3, 23.0),  # "la llegada masiva de los hippies"
    (38.5, 45.0, 0.4),   # "viajar a California" (ruta, autos, moto)
    (66.4, 72.8, 16.5),  # flores silvestres y la corona
    (74.6, 79.3, 35.4),  # "toda una epoca"
]

# subtitulos extra para el final (letra traducida + credito)
ass += f"Style: Letra,Archivo Black,66,&H001FFFD7,&H00FFFFFF,&H000A0A0A,&H990A0A0A,0,0,0,0,100,100,0,0,1,6,3,2,70,70,560\n"
ass += f"Style: Ingles,Inter SemiBold,40,&H00FFFFFF,&H00FFFFFF,&H000A0A0A,&H990A0A0A,0,0,0,0,100,100,0,0,1,4,2,2,70,70,700\n"
ass += f"Style: Cred,Archivo Black,46,&H00FFFFFF,&H00FFFFFF,&H000A0A0A,&H990A0A0A,0,0,0,0,100,100,0,0,1,5,2,8,60,60,170\n"
# los estilos tienen que ir antes de [Events]
_st = [l for l in ass.splitlines() if l.startswith(("Style: Letra", "Style: Ingles", "Style: Cred"))]
ass = "\n".join(l for l in ass.splitlines() if l not in _st) + "\n"
ass = ass.replace("\n\n[Events]", "\n" + "\n".join(_st) + "\n\n[Events]")
ass += f"Dialogue: 0,{ts(TOTAL + 0.2)},{ts(CARD_AT)},Cred,,0,0,0,,{{\\fad(300,300)}}SCOTT McKENZIE\\N{{\\c&H1FFFD7&\\fs40}}SAN FRANCISCO · 1967\n"
ass += f"Dialogue: 0,{ts(30.3 + OFF)},{ts(CARD_AT)},Letra,,0,0,0,,{{\\fad(250,250)}}VAS A CONOCER\\NGENTE AMABLE ALLÁ\n"
ass += f"Dialogue: 0,{ts(30.3 + OFF)},{ts(CARD_AT)},Ingles,,0,0,0,,{{\\fad(250,250)}}“You're gonna meet some gentle people there”\n"
open(f"{OUT}/subs.ass", "w").write(ass)

# ---------- placa final ----------
card = Image.new("RGBA", (W, H), NEGRO); cd = ImageDraw.Draw(card)
lg = Image.open(f"{REPO}/marca/02-logos/v1/logo-principal-transparente-para-fondo-oscuro.png").convert("RGBA")
lg = lg.crop(lg.getbbox()); lgw = 760; lg = lg.resize((lgw, round(lg.height * lgw / lg.width)), Image.LANCZOS)
card.alpha_composite(lg, ((W - lgw) // 2, 560))
cd.text((W/2, 560 + lg.height + 90), "Hacemos ruido.", font=font("ArchivoBlack-Regular.ttf", 64), fill=LIMA, anchor="mm")
cd.rectangle((W/2 - 60, 920, W/2 + 60, 926), fill=LIMA)
cd.text((W/2, 1010), "SÁBADO DE GLORIAS", font=font("ArchivoBlack-Regular.ttf", 70), fill=BLANCO, anchor="mm")
cd.text((W/2, 1085), "Música del recuerdo con Charly Moreno", font=font("Inter-SemiBold.ttf", 38), fill=BLANCO, anchor="mm")
cd.rounded_rectangle((W/2 - 290, 1140, W/2 + 290, 1220), radius=40, fill=LIMA)
cd.text((W/2, 1180), "SÁBADOS 14 A 18 H", font=font("Inter-ExtraBold.ttf", 40), fill=NEGRO, anchor="mm")
cd.text((W/2, 1280), "También en LV7 Radio Tucumán", font=font("Inter-SemiBold.ttf", 36), fill="#BDBDBD", anchor="mm")
cd.text((W/2, 1420), "Seguinos para más historias", font=font("Inter-ExtraBold.ttf", 40), fill=BLANCO, anchor="mm")
card.save(f"{OUT}/placa.png")

# ---------- video ----------
CROPS = [(420, 330), (360, 370)]
inputs, fc, cat = [], [], ""
for i, (f, a, b) in enumerate(SEGS):
    inputs += ["-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", f"{D}/src/{f}.mp4"]
    cw, cx = CROPS[i % 2]; ch = min(round(cw * VID_H / VID_W), CAM_H); cy = CAM_Y + (CAM_H - ch) // 2
    d = b - a
    fc.append(f"[{i}:v]crop={cw}:{ch}:{cx}:{cy},scale={VID_W}:{VID_H}:flags=lanczos,unsharp=5:5:0.6,setsar=1,fps=30,settb=1/30[v{i}]")
    fc.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d=0.04,afade=t=out:st={d - 0.06:.3f}:d=0.06[a{i}]")
    cat += f"[v{i}][a{i}]"
n = len(SEGS); k = n
fc.append(f"{cat}concat=n={n}:v=1:a=1[win0][voz]")
# insertos de archivo dentro de la ventana, con fundido corto
last = "win0"
for j, (o1, o2, c1) in enumerate(BROLL):
    d = o2 - o1
    inputs += ["-ss", f"{c1:.3f}", "-t", f"{d:.3f}", "-i", VC]
    fc.append(f"[{k}:v]fps=30,scale=1080:1920,crop={VID_W}:{VID_H}:0:{(1920 - VID_H)//2},setsar=1,format=yuva420p,"
              f"fade=t=in:st=0:d=0.25:alpha=1,fade=t=out:st={d - 0.25:.3f}:d=0.25:alpha=1,setpts=PTS-STARTPTS+{o1}/TB[b{j}]")
    fc.append(f"[{last}][b{j}]overlay=0:0:eof_action=pass[w{j}]"); last = f"w{j}"; k += 1
# parte 1: fondo + ventana
inputs += ["-loop", "1", "-framerate", "30", "-i", f"{OUT}/fondo.png"]; BG = k; k += 1
fc.append(f"[{BG}:v][{last}]overlay=0:{VID_Y}:shortest=1,setsar=1,format=yuv420p[p1]")
# parte 2: videoclip a pantalla completa con la cancion a pleno
inputs += ["-ss", f"{TOTAL - OFF:.3f}", "-t", f"{TAIL:.3f}", "-i", VC]; P2 = k; k += 1
fc.append(f"[{P2}:v]fps=30,scale={W}:{H},setsar=1,format=yuv420p[p2]")
fc.append("[p1][p2]concat=n=2:v=1:a=0[vid]")
# placa final
inputs += ["-loop", "1", "-framerate", "30", "-t", f"{END_T - CARD_AT + 0.1:.3f}", "-i", f"{OUT}/placa.png"]; CARD = k; k += 1
fc.append(f"[{CARD}:v]format=yuva420p,fade=t=in:st=0:d=0.5:alpha=1,setpts=PTS-STARTPTS+{CARD_AT:.3f}/TB[cardv]")
fc.append(f"[vid]subtitles={OUT}/subs.ass:fontsdir={FONTS}[vs]")
fc.append(f"[vs][cardv]overlay=0:0:eof_action=pass,fade=t=out:st={END_T - 0.6:.3f}:d=0.6,format=yuv420p[vo]")
# audio: voz + cancion (baja bajo la voz, sube a pleno cuando Charly termina)
inputs += ["-ss", f"{SONG0:.3f}", "-i", VC]; MUS = k; k += 1
tc = TOTAL - MUSIC_AT  # segundos de musica bajo la voz
env = (f"if(lt(t,2.5),0.16*t/2.5,if(lt(t,{tc:.3f}),0.16,if(lt(t,{tc + 0.7:.3f}),0.16+0.54*(t-{tc:.3f})/0.7,0.70)))")
fc.append(f"[voz]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,apad[vz]")
fc.append(f"[{MUS}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{41.9 - SONG0:.3f},volume='{env}':eval=frame,"
          f"afade=t=out:st={41.9 - SONG0 - 2.0:.3f}:d=2.0,adelay={int(MUSIC_AT * 1000)}|{int(MUSIC_AT * 1000)}[mz]")
fc.append(f"[vz][mz]amix=inputs=2:normalize=0:duration=longest,atrim=0:{END_T:.3f},alimiter=limit=0.89[ao]")
cmd = ["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc),
       "-map", "[vo]", "-map", "[ao]", "-t", f"{END_T:.3f}",
       "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-profile:v", "high", "-pix_fmt", "yuv420p",
       "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart",
       f"{OUT}/charly-san-francisco-vertical-v2.mp4"]
subprocess.run(cmd, check=True)
print(f"OK {END_T:.1f}s (Charly hasta {TOTAL:.1f}s, musica desde {MUSIC_AT}s, placa desde {CARD_AT:.1f}s)")
