#!/usr/bin/env python3
"""Arma el clip vertical "La ardillita" (Sábado de Glorias) para Reels/TikTok/Shorts.

Uso:
  python3 armar_clip.py VIDEO_ORIGINAL.mp4 TRANSCRIPCION.json CARPETA_SALIDA

- VIDEO_ORIGINAL: "La ardillita.mp4" del Drive (grabación del vivo con el marco v2, 1092x614).
- TRANSCRIPCION: JSON con palabras y tiempos (sacado con faster-whisper, modelo "small").
Necesita ffmpeg (con libass) y Pillow.
"""
import json, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

REPO = Path(__file__).resolve().parents[3]
FUENTES = REPO / "assets/fuentes"
LOGO = REPO / "marca/02-logos/v1/logo-principal-transparente-para-fondo-oscuro.png"
ISO = REPO / "marca/02-logos/v1/isotipo-lima.png"

NEGRO, BLANCO, LIMA, GRIS = "#0A0A0A", "#FFFFFF", "#D7FF1F", "#2A2A2A"
W, H = 1080, 1920

# Tramos del original que se usan (segundos). Se saltea la parte más larga del medio
# para que el clip quede en ~70 s y mantenga la historia completa.
TRAMOS = [(0.00, 30.50), (30.70, 64.30), (90.60, 95.20)]
FINAL = 12.0  # placa de cierre animada, muda: la canción se agrega desde la app

# Recorte de la cámara dentro del marco v2 (Charly está a la derecha del cuadro).
CROP = dict(w=440, h=400, x=428, y=82)
CAM = dict(x=45, y=560, w=990, h=900)

# Correcciones de la transcripción automática (índice de palabra -> texto, None = borrar)
def corregir(palabra):
    p = palabra.strip()
    reemplazos = {"destellos": "Destellos", "Destellos.": "Destellos."}
    return reemplazos.get(p, p)


def f(nombre, tam):
    return ImageFont.truetype(str(FUENTES / nombre), tam)


def fondo(out):
    im = Image.new("RGB", (W, H), NEGRO)
    d = ImageDraw.Draw(im)
    # barras tipo ecualizador abajo (como el marco del vivo), muy tenues
    import random
    random.seed(7)
    x = 0
    while x < W:
        h = random.randint(20, 120)
        d.rectangle([x, H - h, x + 8, H], fill="#1d2208")
        x += 18
    im.save(out)


def frente(out):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # logo arriba a la izquierda
    logo = Image.open(LOGO).convert("RGBA")
    lh = 78
    logo = logo.resize((int(logo.width * lh / logo.height), lh), Image.LANCZOS)
    im.alpha_composite(logo, (CAM["x"], 160))
    # etiqueta del programa arriba a la derecha
    t = "SÁBADO DE GLORIAS"
    ft = f("ArchivoBlack-Regular.ttf", 30)
    tw = d.textlength(t, font=ft)
    x1 = W - CAM["x"]
    d.rounded_rectangle([x1 - tw - 36, 172, x1, 226], 10, fill=LIMA)
    d.text((x1 - tw - 18, 178), t, font=ft, fill=NEGRO)
    # título gancho (fijo todo el video)
    f1 = f("ArchivoBlack-Regular.ttf", 84)
    y = 285
    for linea, color in (("¿DE DÓNDE SALIÓ", BLANCO), ("“LA ARDILLITA”?", LIMA)):
        lw = d.textlength(linea, font=f1)
        d.text(((W - lw) / 2, y), linea, font=f1, fill=color)
        y += 112
    # borde lima de la cámara
    c = CAM
    d.rounded_rectangle([c["x"] - 6, c["y"] - 6, c["x"] + c["w"] + 6, c["y"] + c["h"] + 6], 22, outline=LIMA, width=6)
    # zócalo de Charly (abajo de la cámara)
    zy = c["y"] + c["h"] + 30
    iso = Image.open(ISO).convert("RGBA").resize((88, 88), Image.LANCZOS)
    d.rounded_rectangle([c["x"], zy, c["x"] + 470, zy + 110], 14, fill=GRIS)
    im.alpha_composite(iso, (c["x"] + 11, zy + 11))
    d.text((c["x"] + 116, zy + 14), "CHARLY MORENO", font=f("Inter-ExtraBold.ttf", 40), fill=BLANCO)
    d.text((c["x"] + 116, zy + 62), "Conducción", font=f("Inter-SemiBold.ttf", 30), fill=LIMA)
    # horario a la derecha del zócalo
    fh = f("Inter-ExtraBold.ttf", 34)
    fs = f("Inter-SemiBold.ttf", 28)
    for i, (txt, fu, col) in enumerate((("SÁBADOS DE 14 A 18 HS", fh, BLANCO),
                                         ("Música del recuerdo", fs, LIMA),
                                         ("LV7 Radio Tucumán", fs, "#BBBBBB"))):
        tw = d.textlength(txt, font=fu)
        d.text((W - c["x"] - tw, zy + 2 + i * 38), txt, font=fu, fill=col)
    im.save(out)


def nota(d, x, y, s, col):
    """Dibuja una nota musical doble (corchea) de alto s con esquina sup. izq. en (x, y)."""
    r = s * 0.22
    for cx in (x + r, x + s * 0.75 + r):
        d.ellipse([cx - r, y + s - 2 * r, cx + r, y + s], fill=col)
        d.rectangle([cx + r - s * 0.09, y + s * 0.12, cx + r, y + s - r], fill=col)
    d.polygon([(x + 2 * r - s * 0.09, y + s * 0.12), (x + s * 0.75 + 2 * r, y),
               (x + s * 0.75 + 2 * r, y + s * 0.2), (x + 2 * r - s * 0.09, y + s * 0.32)], fill=col)


def placa_final(out):
    """Placa de cierre ANIMADA (FINAL segundos): 'Ahora suena La ardillita · Hugo Blanco'
    + datos del programa. Queda muda para agregarle la canción desde la app (Instagram/TikTok)."""
    import math, subprocess as sp
    base = Image.new("RGB", (W, H), NEGRO)
    d = ImageDraw.Draw(base)
    logo = Image.open(LOGO).convert("RGBA")
    lw = 380
    logo = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
    base.paste(logo, ((W - lw) // 2, 170), logo)

    def centrado(txt, fu, col, y, pastilla=False):
        tw = d.textlength(txt, font=fu)
        if pastilla:
            d.rounded_rectangle([(W - tw) / 2 - 34, y - 12, (W + tw) / 2 + 34, y + fu.size + 26], 16, fill=LIMA)
        d.text(((W - tw) / 2, y), txt, font=fu, fill=col)

    fa = f("Inter-ExtraBold.ttf", 46)
    t = "AHORA SUENA"
    tw = d.textlength(t, font=fa)
    nota(d, (W - tw) / 2 - 80, 418, 52, LIMA)
    d.text(((W - tw) / 2 + 10, 420), t, font=fa, fill=LIMA)
    centrado("LA ARDILLITA", f("ArchivoBlack-Regular.ttf", 112), BLANCO, 500)
    centrado("HUGO BLANCO", f("ArchivoBlack-Regular.ttf", 72), LIMA, 650)
    y = 1090
    centrado("SÁBADO DE GLORIAS", f("ArchivoBlack-Regular.ttf", 64), BLANCO, y)
    centrado("Música del recuerdo", f("Inter-SemiBold.ttf", 40), LIMA, y + 92)
    centrado("SÁBADOS DE 14 A 18 HS", f("ArchivoBlack-Regular.ttf", 62), NEGRO, y + 190, pastilla=True)
    centrado("En vivo por RUIDO TV y LV7 Radio Tucumán", f("Inter-SemiBold.ttf", 38), "#CCCCCC", y + 320)
    centrado("Hacemos ruido.", f("Inter-ExtraBold.ttf", 42), LIMA, y + 385)

    # barras de ecualizador que se mueven (zona entre el título y los datos)
    n, ancho, sep = 25, 22, 14
    x0 = (W - (n * ancho + (n - 1) * sep)) // 2
    yc, amp = 900, 120
    p = sp.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                  "-r", "30", "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "18",
                  "-pix_fmt", "yuv420p", str(out)], stdin=sp.PIPE)
    for k in range(int(FINAL * 30)):
        t = k / 30
        im = base.copy()
        dd = ImageDraw.Draw(im)
        for i in range(n):
            env = math.sin(math.pi * (i + 0.5) / n) ** 0.7
            v = (0.55 + 0.25 * math.sin(t * 7.1 + i * 0.9) + 0.2 * math.sin(t * 11.3 + i * 2.3)) * env
            h = max(10, amp * v)
            x = x0 + i * (ancho + sep)
            dd.rounded_rectangle([x, yc - h, x + ancho, yc + h], 8, fill=LIMA)
        p.stdin.write(im.tobytes())
    p.stdin.close()
    p.wait()


def ass_time(t):
    t = max(t, 0)
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"


def subtitulos(transcripcion, out):
    palabras = [w for s in json.load(open(transcripcion)) for w in s["words"]]
    # pasa palabras al tiempo del clip editado
    clip, off = [], 0.0
    for a, b in TRAMOS:
        for w in palabras:
            if w["s"] >= a and w["e"] <= b + 0.05:
                txt = corregir(w["w"])
                if txt == "a" and abs(w["s"] - 6.9) < 0.05:  # "a agrupación" -> "agrupación"
                    continue
                clip.append(dict(s=w["s"] - a + off, e=min(w["e"], b) - a + off, w=txt))
        off += b - a
    # grupos de hasta 3 palabras, cortando en puntuación
    grupos, g = [], []
    for w in clip:
        g.append(w)
        if len(g) == 3 or w["w"][-1] in ".,?!" or len(" ".join(x["w"] for x in g)) > 16:
            grupos.append(g); g = []
    if g: grupos.append(g)
    lim = "&H1FFFD7&"  # lima en BGR
    ev = []
    for gi, g in enumerate(grupos):
        fin_g = grupos[gi + 1][0]["s"] if gi + 1 < len(grupos) else g[-1]["e"] + 0.4
        fin_g = min(fin_g, g[-1]["e"] + 0.6)
        for i, w in enumerate(g):
            ini = w["s"] if i else g[0]["s"]
            fin = g[i + 1]["s"] if i + 1 < len(g) else fin_g
            partes = []
            for j, x in enumerate(g):
                t = x["w"].upper()
                partes.append("{\\c" + lim + "}" + t + "{\\c&HFFFFFF&}" if j == i else t)
            pop = "{\\fscx112\\fscy112\\t(0,90,\\fscx100\\fscy100)}" if i == 0 else ""
            ev.append(f"Dialogue: 0,{ass_time(ini)},{ass_time(fin)},Sub,,0,0,0,,{pop}{' '.join(partes)}")
    cab = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Archivo Black,78,&H00FFFFFF,&H00FFFFFF,&H000A0A0A,&H80000000,0,0,0,0,100,100,0,0,1,7,3,2,70,70,{H - 1400},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    Path(out).write_text(cab + "\n".join(ev) + "\n", encoding="utf-8")


def main(video, transcripcion, salida):
    sal = Path(salida); sal.mkdir(parents=True, exist_ok=True)
    fondo(sal / "fondo.png"); frente(sal / "frente.png"); placa_final(sal / "placa_final.mp4")
    subtitulos(transcripcion, sal / "subs.ass")
    c, k = CROP, CAM
    fc = []
    for i, (a, b) in enumerate(TRAMOS):
        z = 1.0 if i % 2 == 0 else 1.10  # "golpe" de zoom en cada corte
        zw, zh = int(k["w"] * z) // 2 * 2, int(k["h"] * z) // 2 * 2
        fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,crop={c['w']}:{c['h']}:{c['x']}:{c['y']},"
                  f"scale={zw}:{zh}:flags=lanczos,crop={k['w']}:{k['h']}:(in_w-out_w)/2:0,unsharp=5:5:0.6,setsar=1[v{i}];")
        fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,"
                  f"afade=t=out:st={b - a - 0.05:.2f}:d=0.05[a{i}];")
    n = len(TRAMOS)
    fc.append("".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[cv][ca];")
    fc.append(f"[1:v][cv]overlay={k['x']}:{k['y']}:shortest=1[b1];[b1][2:v]overlay=0:0:shortest=1,"
              f"ass={sal / 'subs.ass'}:fontsdir={FUENTES},fps=30,format=yuv420p[cuerpo];")
    fc.append(f"[3:v]fps=30,format=yuv420p,fade=t=in:d=0.3[pf];")
    fc.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{FINAL}[sil];[ca]aresample=48000,aformat=channel_layouts=stereo[ca2];")
    fc.append(f"[cuerpo][ca2][pf][sil]concat=n=2:v=1:a=1[vo][ao0];[ao0]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[ao]")
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", video,
           "-loop", "1", "-i", str(sal / "fondo.png"),
           "-loop", "1", "-i", str(sal / "frente.png"),
           "-i", str(sal / "placa_final.mp4"),
           "-filter_complex", "".join(fc), "-map", "[vo]", "-map", "[ao]",
           "-c:v", "libx264", "-preset", "slow", "-crf", "19", "-profile:v", "high",
           "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
           str(sal / "ruido-tv_la-ardillita_vertical_v1.mp4")]
    subprocess.run(cmd, check=True)


if __name__ == "__main__":
    main(*sys.argv[1:4])
