#!/usr/bin/env python3
"""Arma el clip vertical (1080x1920) de Sandro para redes, a partir de las
grabaciones del vivo de Sábado de Glorias ("Sandro 1.mp4" y "Sandro 2.mp4",
que están en Google Drive, no en el repositorio).

Uso:
  python3 armar_video.py CARPETA_CON_LOS_VIDEOS CARPETA_DE_SALIDA

Necesita: ffmpeg (con libass), Pillow y faster-whisper (para los tiempos de
cada palabra de los subtítulos). La primera vez baja el modelo "small" de Whisper.
"""
import json, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
FUENTES = os.path.join(REPO, "assets", "fuentes")
LOGO = os.path.join(REPO, "marca", "02-logos", "v1", "logo-principal-transparente-para-fondo-oscuro.png")
ISO = os.path.join(REPO, "marca", "02-logos", "v1", "isotipo-lima.png")

NEGRO, BLANCO, LIMA, GRIS = "#0A0A0A", "#FFFFFF", "#D7FF1F", "#2A2A2A"
W, H, FPS = 1080, 1920, 30
CAM_Y, CAM_H = 470, 1028          # donde va la cámara en el vertical
ENDCARD_SEG = 5.0

# Recortes: (video, desde, hasta, cartel de arriba, recorte de cámara)
# Recorte de cámara = (x, y, ancho, alto) dentro del video original de 1092x614.
# Se alterna un plano más abierto y uno más cerrado para darle ritmo.
ABIERTO = (232, 82, 420, 400)
CERRADO = (262, 92, 360, 343)
TRAMOS = [
    ("s1", 0.00, 5.78,    ["LA HISTORIA DETRÁS", "DE ESTA CANCIÓN DE SANDRO"], ABIERTO),
    ("s1", 20.10, 45.00,  ["¿TE PASÓ ALGUNA VEZ?"], CERRADO),
    ("s2", 30.80, 45.86,  ["¿CUÁNDO NACIÓ", "ESTA CANCIÓN?"], ABIERTO),
    ("s2", 119.30, 136.12, ["¿QUÉ CUENTA", "LA CANCIÓN?"], CERRADO),
    ("s2", 168.80, 179.90, ["SANDRO,", "EL GITANO"], ABIERTO),
]
ARCHIVOS = {"s1": "Sandro 1.mp4", "s2": "Sandro 2.mp4"}

# Correcciones a la transcripción automática (clave: video y segundo de inicio de la palabra)
CORRECCIONES = {
    ("s1", 22.02): "conocés", ("s1", 24.80): "parece", ("s1", 27.10): "conocés,",
    ("s1", 28.86): "decís:", ("s1", 30.06): "sé,", ("s1", 40.74): "hecha a",
    ("s1", 5.28): "pecho.",
    ("s2", 178.64): "Sábado", ("s2", 179.10): "de", ("s2", 179.40): "Glorias.",
    ("s2", 136.10): None,
}


def sh(*cmd):
    subprocess.run(cmd, check=True)


def fuente(nombre, tam):
    return ImageFont.truetype(os.path.join(FUENTES, nombre), tam)


def texto_centrado(d, y, txt, f, color):
    w = d.textlength(txt, font=f)
    d.text(((W - w) / 2, y), txt, font=f, fill=color)


def logo(alto):
    im = Image.open(LOGO).convert("RGBA")
    bb = im.getbbox(); im = im.crop(bb)
    return im.resize((int(im.width * alto / im.height), alto), Image.LANCZOS)


def ondas(d, y0, alto, color, semilla=7):
    import random
    r = random.Random(semilla)
    x = 0
    while x < W:
        h = r.randint(int(alto * 0.15), alto)
        d.rectangle([x, y0 + alto - h, x + 6, y0 + alto], fill=color)
        x += 14


def graficos(out):
    # Fondo fijo
    bg = Image.new("RGBA", (W, H), NEGRO)
    d = ImageDraw.Draw(bg)
    ondas(d, 1800, 120, "#1d2208")
    lg = logo(64)
    bg.alpha_composite(lg, ((W - lg.width) // 2, 120))
    # marco lima alrededor de la cámara
    d.rectangle([0, CAM_Y - 8, W, CAM_Y - 1], fill=LIMA)
    d.rectangle([0, CAM_Y + CAM_H, W, CAM_Y + CAM_H + 7], fill=LIMA)
    f = fuente("Inter-ExtraBold.ttf", 30)
    texto_centrado(d, 1745, "SÁBADO DE GLORIAS  ·  SÁBADOS DE 14 A 18 H", f, LIMA)
    bg.save(os.path.join(out, "fondo.png"))

    # Carteles de arriba (uno por tramo)
    ft = fuente("ArchivoBlack-Regular.ttf", 58)
    for i, t in enumerate(TRAMOS):
        im = Image.new("RGBA", (W, 230), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        lineas = t[3]
        y = 115 - len(lineas) * 36
        for j, ln in enumerate(lineas):
            tw = d.textlength(ln, font=ft)
            x = (W - tw) / 2
            if j == len(lineas) - 1:  # última línea sobre banda lima
                d.rectangle([x - 18, y - 12, x + tw + 18, y + 74], fill=LIMA)
                d.text((x, y - 2), ln, font=ft, fill=NEGRO)
            else:
                d.text((x, y - 2), ln, font=ft, fill=BLANCO)
            y += 76
        im.save(os.path.join(out, f"cartel{i}.png"))

    # Zócalo del conductor
    z = Image.new("RGBA", (560, 110), (0, 0, 0, 0))
    d = ImageDraw.Draw(z)
    d.rounded_rectangle([0, 0, 559, 109], 14, fill=(10, 10, 10, 230))
    iso = Image.open(ISO).convert("RGBA").resize((74, 74), Image.LANCZOS)
    z.alpha_composite(iso, (18, 18))
    d.text((110, 16), "CHARLY MORENO", font=fuente("Inter-ExtraBold.ttf", 40), fill=BLANCO)
    d.text((112, 64), "Conducción · Sábado de Glorias", font=fuente("Inter-SemiBold.ttf", 26), fill=LIMA)
    z.save(os.path.join(out, "zocalo.png"))

    # Placa final
    pf = Image.new("RGBA", (W, H), NEGRO)
    d = ImageDraw.Draw(pf)
    ondas(d, 1640, 200, "#1d2208", 3)
    lg = logo(190)
    pf.alpha_composite(lg, ((W - lg.width) // 2, 430))
    texto_centrado(d, 660, "Hacemos ruido.", fuente("Inter-SemiBold.ttf", 52), BLANCO)
    d.rectangle([140, 790, W - 140, 796], fill=LIMA)
    texto_centrado(d, 850, "SÁBADO DE GLORIAS", fuente("ArchivoBlack-Regular.ttf", 76), LIMA)
    texto_centrado(d, 950, "con Charly Moreno", fuente("Inter-SemiBold.ttf", 44), BLANCO)
    texto_centrado(d, 1060, "SÁBADOS DE 14 A 18 H", fuente("Inter-ExtraBold.ttf", 54), BLANCO)
    texto_centrado(d, 1135, "Música del recuerdo, en vivo y en video", fuente("Inter-Regular.ttf", 38), "#BBBBBB")
    texto_centrado(d, 1190, "También en LV7 Radio Tucumán", fuente("Inter-Regular.ttf", 38), "#BBBBBB")
    bx0, by0 = 250, 1320
    d.rounded_rectangle([bx0, by0, W - bx0, by0 + 100], 50, fill=LIMA)
    texto_centrado(d, by0 + 24, "SEGUÍ A RUIDO TV", fuente("ArchivoBlack-Regular.ttf", 44), NEGRO)
    pf.save(os.path.join(out, "placa_final.png"))


def palabras(src_dir, out):
    cache = os.path.join(out, "palabras.json")
    if os.path.exists(cache):
        return json.load(open(cache))
    from faster_whisper import WhisperModel
    import numpy as np
    m = WhisperModel("small", device="cpu", compute_type="int8")
    res = {}
    for k, nombre in ARCHIVOS.items():
        wav = os.path.join(out, k + ".wav")
        sh("ffmpeg", "-v", "error", "-y", "-i", os.path.join(src_dir, nombre), "-ac", "1", "-ar", "16000", wav)
        audio = np.frombuffer(open(wav, "rb").read()[44:], dtype="int16").astype("float32") / 32768
        segs, _ = m.transcribe(audio, language="es", word_timestamps=True)
        res[k] = [(w.start, w.end, w.word.strip()) for s in segs for w in s.words]
    json.dump(res, open(cache, "w"))
    return res


def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def subtitulos(pal, out):
    cab = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: S,Inter ExtraBold,76,&H00FFFFFF,&H00FFFFFF,&H000A0A0A,&H00000000,0,0,0,0,100,100,0,0,1,6,0,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    t0 = 0.0
    for (k, a, b, *_r) in TRAMOS:
        ws = []
        for (s, e, w) in pal[k]:
            if s >= a - 0.05 and s < b - 0.05:
                key = (k, round(s, 2))
                if key in CORRECCIONES:
                    w = CORRECCIONES[key]
                    if w is None:
                        continue
                ws.append((max(s, a) - a + t0, min(e, b) - a + t0, w))
        # grupos de hasta 3 palabras / 16 letras; cortar en puntuación
        grupos, g = [], []
        for x in ws:
            g.append(x)
            largo = sum(len(y[2]) + 1 for y in g)
            if len(g) >= 3 or largo >= 16 or re.search(r"[.,:?!]$", x[2]):
                grupos.append(g); g = []
        if g:
            grupos.append(g)
        for gi, g in enumerate(grupos):
            fin_grupo = grupos[gi + 1][0][0] if gi + 1 < len(grupos) else g[-1][1] + 0.3
            fin_grupo = min(fin_grupo, g[-1][1] + 0.6, b - a + t0)
            for wi, (s, e, w) in enumerate(g):
                fin = g[wi + 1][0] if wi + 1 < len(g) else fin_grupo
                partes = []
                for wj, (_, _, w2) in enumerate(g):
                    w2 = w2.upper()
                    partes.append("{\\c&H1FFFD7&}" + w2 + "{\\c&HFFFFFF&}" if wj == wi else w2)
                pop = "{\\fscx108\\fscy108\\t(0,90,\\fscx100\\fscy100)}" if wi == 0 else ""
                ev.append(f"Dialogue: 0,{ts(s)},{ts(fin)},S,,0,0,0,,{{\\pos(540,1610)}}{pop}" + " ".join(partes))
        t0 += b - a
    open(os.path.join(out, "subs.ass"), "w").write(cab + "\n".join(ev) + "\n")
    return t0


def tramos_video(src_dir, out):
    lista = []
    for i, (k, a, b, _c, (cx, cy, cw, ch)) in enumerate(TRAMOS):
        dur = b - a
        f = os.path.join(out, f"tramo{i}.mp4")
        vf = (f"crop={cw}:{ch}:{cx}:{cy},scale={W}:{CAM_H}:flags=lanczos,unsharp=5:5:0.6,"
              f"setsar=1,fps={FPS}")
        af = f"afade=t=in:d=0.04,afade=t=out:st={dur-0.06:.2f}:d=0.06,aresample=48000"
        sh("ffmpeg", "-v", "error", "-y", "-ss", f"{a}", "-t", f"{dur}", "-i", os.path.join(src_dir, ARCHIVOS[k]),
           "-vf", vf, "-af", af, "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-c:a", "pcm_s16le", f.replace(".mp4", ".mov"))
        lista.append(f.replace(".mp4", ".mov"))
    with open(os.path.join(out, "lista.txt"), "w") as fh:
        for x in lista:
            fh.write(f"file '{x}'\n")
    sh("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(out, "lista.txt"),
       "-c", "copy", os.path.join(out, "camara.mov"))


def componer(out, dur):
    total = dur + ENDCARD_SEG
    # momentos de cada cartel
    cortes, t = [], 0.0
    for (k, a, b, *_r) in TRAMOS:
        cortes.append((t, t + b - a)); t += b - a
    ins = ["-loop", "1", "-i", os.path.join(out, "fondo.png"),
           "-i", os.path.join(out, "camara.mov"),
           "-loop", "1", "-i", os.path.join(out, "zocalo.png"),
           "-loop", "1", "-i", os.path.join(out, "placa_final.png")]
    for i in range(len(TRAMOS)):
        ins += ["-loop", "1", "-i", os.path.join(out, f"cartel{i}.png")]
    fc = [f"[0:v]trim=duration={total},setsar=1,format=yuv420p[bg]",
          f"[1:v]setpts=PTS-STARTPTS[cam]",
          f"[bg][cam]overlay=0:{CAM_Y}:eof_action=pass[v0]",
          f"[v0][2:v]overlay=30:{CAM_Y + CAM_H - 140}:enable='between(t,1.5,{dur - 0.01})'[v1]"]
    last = "v1"
    for i, (s, e) in enumerate(cortes):
        # el cartel entra deslizándose desde arriba
        fc.append(f"[{4 + i}:v]format=rgba,fade=t=in:st={s}:d=0.25:alpha=1[c{i}]")
        fc.append(f"[{last}][c{i}]overlay=0:'215-40*max(0,1-(t-{s})/0.25)':enable='between(t,{s},{e - 0.001})'[w{i}]")
        last = f"w{i}"
    # barra de progreso lima abajo
    fc.append(f"color=c=0xD7FF1F:s={W}x10:r={FPS}[pb]")
    fc.append(f"[{last}][pb]overlay=x='-{W}+{W}*t/{dur}':y={H - 10}:enable='lt(t,{dur})'[vp]")
    subs = os.path.join(out, "subs.ass").replace(":", "\\:")
    fc.append(f"[vp]subtitles='{subs}':fontsdir='{FUENTES}'[vs]")
    # placa final con zoom suave y fundido
    fc.append(f"[3:v]trim=duration={ENDCARD_SEG},setpts=PTS-STARTPTS,format=yuv420p,"
              f"scale=w='{W}*(1.06-0.06*min(t/{ENDCARD_SEG},1))':h=-2:eval=frame,crop={W}:{H},"
              f"fade=t=in:d=0.35,setpts=PTS+{dur}/TB[pf]")
    fc.append(f"[vs][pf]overlay=0:0:enable='gte(t,{dur})',fade=t=out:st={total - 0.4}:d=0.4,fps={FPS}[vout]")
    fc.append(f"[1:a]apad=whole_dur={total},loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[aout]")
    final = os.path.join(out, "RUIDO-TV_Sandro_reel_v1.mp4")
    sh("ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fc),
       "-map", "[vout]", "-map", "[aout]", "-t", f"{total}",
       "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-profile:v", "high", "-pix_fmt", "yuv420p",
       "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", final)
    return final


if __name__ == "__main__":
    src, out = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
    os.makedirs(out, exist_ok=True)
    graficos(out)
    pal = palabras(src, out)
    dur = subtitulos(pal, out)
    tramos_video(src, out)
    print(componer(out, dur))
