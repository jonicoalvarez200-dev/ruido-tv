"""Arma shorts verticales y el video largo de YouTube a partir de los clips de Sábado de Glorias.

Qué hace con cada tramo elegido:
  1. Usa la transcripción (palabras con tiempo) para quedarse SOLO con los momentos
     en que habla Charly. Los silencios largos (donde suena solo la canción) se cortan.
  2. Usa la pista de VOZ separada con Demucs, así la canción original no queda debajo.
  3. Recorta la cámara del marco v2 (sin "EN VIVO" ni paneles vacíos) y la pone sobre
     el fondo de marca. En los shorts agrega subtítulos grandes palabra por palabra.

Uso: python3 render.py plan.json <carpeta_trabajo>
La carpeta de trabajo tiene: dl/<clip>.mp4, work/tr/<clip>.json, sep/htdemucs/<clip>/vocals.wav, render/fondo-*.png
"""
import json, os, subprocess, sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
FUENTES = os.path.join(RAIZ, "assets/fuentes")
plan = json.load(open(sys.argv[1]))
T = sys.argv[2]
TMP = os.path.join(T, "render", "tmp")
os.makedirs(TMP, exist_ok=True)

# Zona de la cámara dentro del marco v2 (captura de 1092x614)
CAM = dict(x=222, y=80, w=646, h=402)
GAP = 0.9    # silencio máximo que se deja sin cortar (segundos)
PAD = 0.12   # aire antes y después de cada frase


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(" ".join(cmd)); print(r.stderr[-3000:]); sys.exit(1)


# Nombres que la transcripción automática escribe mal: (palabras como salen) -> (como van)
CORRECCIONES = [
    (["caricia"], ["Karicia"]),
    (["camilos", "esto"], ["Camilo", "Sesto"]),
    (["charli"], ["Charly"]), (["charlie"], ["Charly"]),
    (["el", "biz"], ["Elvis"]), (["biz"], ["Elvis"]),
    (["seis", "pais", "shows", "minds"], ["Suspicious", "Minds"]),
    (["se", "espáis", "shows", "minds"], ["Suspicious", "Minds"]),
    (["runi", "seinborn"], ["Rodney", "Zambon"]),
    (["cuerpa", "de", "agüefa"], ["Copa", "de", "la", "UEFA"]),
    (["país", "andú"], ["Paysandú"]),
    (["benny", "king"], ["Ben", "E.", "King"]),
    (["sul"], ["soul"]),
    (["lb", "7"], ["LV7"]),
]


def _norm(w):
    return w.lower().strip(".,;:¿?¡!\"'")


def corregir(ws):
    out, i = [], 0
    while i < len(ws):
        for mal, bien in CORRECCIONES:
            n = len(mal)
            if [_norm(w[2]) for w in ws[i:i + n]] == mal:
                s, e = ws[i][0], ws[i + n - 1][1]
                cola = ws[i + n - 1][2][len(ws[i + n - 1][2].rstrip(".,;:?!")):]
                paso = (e - s) / len(bien)
                for k, b in enumerate(bien):
                    out.append((s + k * paso, s + (k + 1) * paso, b + (cola if k == len(bien) - 1 else "")))
                i += n
                break
        else:
            out.append(ws[i]); i += 1
    return out


def palabras(clip):
    d = json.load(open(f"{T}/work/tr/{clip}.json"))
    return corregir([(w[0], w[1], w[2].strip()) for s in d for w in s["w"]])


def tramos_con_voz(clip, ini, fin, quitar=()):
    ws = [w for w in palabras(clip) if w[0] >= ini and w[1] <= fin
          and not any(a <= w[0] < b for a, b in quitar)]
    spans = []
    for w in ws:
        # palabras con duración absurda (> 1.5 s) suelen ser canción mal transcripta: se recortan
        s, e = w[0], min(w[1], w[0] + 1.5)
        if spans and s - spans[-1][1] <= GAP:
            spans[-1][1] = e; spans[-1][2].append(w)
        else:
            spans.append([s, e, [w]])
    out = []
    for s, e, wl in spans:
        out.append((max(ini, s - PAD), min(fin, e + PAD), wl))
    return out


def ass_tiempo(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


# Imágenes que se muestran mientras Charly habla, en segundos del clip ORIGINAL:
# {"clip": [[inicio, fin, "imagen.jpg"], ...]}. Las imágenes están en <trabajo>/img/.
RUTA_INSERTOS = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "inserts.json")
INSERTOS = json.load(open(RUTA_INSERTOS)) if os.path.exists(RUTA_INSERTOS) else {}


def clip_imagen(img, dur, W, H):
    """Convierte una foto en video: fondo desenfocado + foto entera + zoom lento."""
    out = f"{TMP}/ins_{os.path.splitext(img)[0]}_{W}x{H}_{dur:.2f}.mp4"
    if os.path.exists(out): return out
    fg_w, fg_h = int(W * 0.94) // 2 * 2, int(H * 0.94) // 2 * 2
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", f"{dur:.3f}", "-i", f"{T}/img/{img}", "-filter_complex",
         f"[0]split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:5,eq=brightness=-0.25[bg];"
         f"[b]scale={fg_w}:{fg_h}:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,"
         f"scale={2 * W}:{2 * H},zoompan=z='min(1+0.0012*on,1.10)':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={W}x{H}:fps=30,setsar=1",
         "-t", f"{dur:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", out])
    return out


def cortar(clip, spans, formato, nombre):
    """Corta y une los tramos. Devuelve (mp4 de cámara+voz, palabras con tiempo nuevo, duración)."""
    voz = f"{T}/sep/htdemucs/{clip}/vocals.wav"
    vid = f"{T}/dl/{clip}.mp4"
    if formato == "short":   # recorte 4:3 centrado en la cámara -> 1080x810
        W, H = 1080, 810
        cw = 536; crop = f"crop={cw}:{CAM['h']}:{CAM['x'] + (CAM['w'] - cw) // 2}:{CAM['y']},scale=1080:810:flags=lanczos"
    else:                    # cámara completa -> 1344x836
        W, H = 1344, 836
        crop = f"crop={CAM['w']}:{CAM['h']}:{CAM['x']}:{CAM['y']},scale=1344:836:flags=lanczos"
    parts, nuevas, t = [], [], 0.0
    for i, (s, e, wl) in enumerate(spans):
        p = f"{TMP}/{nombre}_{i:03d}.mp4"
        d = e - s
        entradas = ["-ss", f"{s:.3f}", "-t", f"{d:.3f}", "-i", vid, "-ss", f"{s:.3f}", "-t", f"{d:.3f}", "-i", voz]
        filtro = f"[0:v]{crop},setsar=1,fps=30[v0]"
        ult, k = "v0", 2
        for a, b, img in INSERTOS.get(clip, []):
            o1, o2 = max(a, s), min(b, e)
            if o2 - o1 < 0.3: continue
            ic = clip_imagen(img, b - a, W, H)
            entradas += ["-ss", f"{o1 - a:.3f}", "-t", f"{o2 - o1:.3f}", "-i", ic]
            filtro += f";[{k}:v]setpts=PTS-STARTPTS+{o1 - s:.3f}/TB[i{k}];[{ult}][i{k}]overlay=eof_action=pass[v{k}]"
            ult, k = f"v{k}", k + 1
        run(["ffmpeg", "-v", "error", "-y", *entradas, "-filter_complex", filtro,
             "-map", f"[{ult}]", "-map", "1:a",
             "-af", f"afade=t=in:d=0.03,afade=t=out:st={max(0, d - 0.04):.3f}:d=0.04",
             "-t", f"{d:.3f}", "-r", "30",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", p])
        parts.append(p)
        for w in wl:
            nuevas.append((t + w[0] - s, t + min(w[1], w[0] + 1.5) - s, w[2]))
        t += d
    lst = f"{TMP}/{nombre}.txt"
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    out = f"{TMP}/{nombre}_cam.mkv"
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out])
    return out, nuevas, t


ESTILOS_SHORT = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Pre,Archivo Black,40,&H001FFFD7,&H00FFFFFF,&H000A0A0A,&H00000000,0,0,0,0,100,100,2,0,1,0,0,8,40,40,262,1
Style: Titulo,Archivo Black,78,&H00FFFFFF,&H00FFFFFF,&H000A0A0A,&H00000000,0,0,0,0,100,100,0,0,1,0,0,8,40,40,318,1
Style: Sub,Archivo Black,80,&H00FFFFFF,&H001FFFD7,&H000A0A0A,&H00000000,0,0,0,0,100,100,0,0,1,5,0,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

ESTILOS_LARGO = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Placa,Archivo Black,96,&H00FFFFFF,&H00FFFFFF,&H000A0A0A,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,300,300,0,1
Style: PlacaSub,Inter ExtraBold,40,&H001FFFD7,&H00FFFFFF,&H000A0A0A,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,300,300,0,1
Style: Zocalo,Archivo Black,46,&H00FFFFFF,&H00FFFFFF,&H002A2A2A,&H002A2A2A,0,0,0,0,100,100,0,0,3,16,0,1,0,0,0,1
Style: Cierre,Inter SemiBold,34,&H00FFFFFF,&H00FFFFFF,&H000A0A0A,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,300,300,0,1
Style: ZocaloSub,Inter SemiBold,30,&H001FFFD7,&H00FFFFFF,&H002A2A2A,&H002A2A2A,0,0,0,0,100,100,0,0,3,16,0,1,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def subs_short(ws):
    """Subtítulos en bloques de hasta 3 palabras; la palabra que suena va en lima.
    Nunca hay dos subtítulos a la vez: cada uno termina cuando empieza el siguiente."""
    ws = sorted(ws)
    tramos, bloque = [], []
    def cerrar():
        if not bloque: return
        for i, (s, e, _) in enumerate(bloque):
            fin = bloque[i + 1][0] if i + 1 < len(bloque) else e + 0.25
            txt = " ".join(("{\\c&H1FFFD7&}" + w.upper() + "{\\c&HFFFFFF&}") if j == i else w.upper()
                           for j, (_, _, w) in enumerate(bloque))
            tramos.append([s, fin, txt])
    for w in ws:
        if bloque and (len(bloque) >= 3 or w[0] - bloque[-1][1] > 0.6 or bloque[-1][2][-1:] in ".,?!"):
            cerrar(); bloque = []
        bloque.append(w)
    cerrar()
    for i in range(len(tramos) - 1):
        tramos[i][1] = min(tramos[i][1], tramos[i + 1][0])
    return [f"Dialogue: 1,{ass_tiempo(s)},{ass_tiempo(e)},Sub,,0,0,0,,{{\\pos(540,1440)}}{t}"
            for s, e, t in tramos if e - s >= 0.02]


def short(item):
    nombre = item["archivo"]
    todos_spans, partes = [], []
    cams, ws_total, t0 = [], [], 0.0
    for k, (clip, ini, fin, *rest) in enumerate(item["tramos"]):
        quitar = rest[0] if rest else ()
        spans = tramos_con_voz(clip, ini, fin, quitar)
        cam, ws, d = cortar(clip, spans, "short", f"{nombre}_{k}")
        cams.append(cam); ws_total += [(a + t0, b + t0, w) for a, b, w in ws]; t0 += d
    lst = f"{TMP}/{nombre}_all.txt"
    open(lst, "w").write("".join(f"file '{c}'\n" for c in cams))
    cam = f"{TMP}/{nombre}_cam_all.mkv"
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", cam])
    ass = f"{TMP}/{nombre}.ass"
    ev = [f"Dialogue: 0,0:00:00.00,{ass_tiempo(t0)},Pre,,0,0,0,,{item['pre']}",
          f"Dialogue: 0,0:00:00.00,{ass_tiempo(t0)},Titulo,,0,0,0,,{item['titulo']}"] + subs_short(ws_total)
    open(ass, "w").write(ESTILOS_SHORT + "\n".join(ev) + "\n")
    out = f"{T}/render/{nombre}.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", f"{T}/render/fondo-short.png", "-i", cam,
         "-filter_complex",
         f"[0:v][1:v]overlay=0:470:shortest=1,ass={ass}:fontsdir={FUENTES}[v];"
         "[1:a]highpass=f=80,loudnorm=I=-14:TP=-1.5:LRA=9[a]",
         "-map", "[v]", "-map", "[a]", "-r", "30", "-c:v", "libx264", "-preset", "medium", "-crf", "19",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", out])
    print(f"{nombre}: {t0:.1f} s")
    return t0


def largo(item):
    nombre = item["archivo"]
    cams, ev, srt, t0 = [], [], [], 0.0
    capitulos = []
    for k, bloque in enumerate(item["bloques"]):
        # placa de 2.5 s con el nombre del tema (sin audio de canción, solo silencio)
        placa = f"{TMP}/{nombre}_placa{k}.mkv"
        run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=0x0A0A0A:s=1344x836:r=30:d=2.5",
             "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", "2.5",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-c:a", "pcm_s16le", placa])
        cams.append(placa)
        capitulos.append((t0, bloque["capitulo"]))
        ev.append(f"Dialogue: 0,{ass_tiempo(t0)},{ass_tiempo(t0 + 2.5)},Placa,,0,0,0,,{{\\pos(960,500)\\fad(250,250)}}{bloque['titulo']}")
        ev.append(f"Dialogue: 0,{ass_tiempo(t0)},{ass_tiempo(t0 + 2.5)},PlacaSub,,0,0,0,,{{\\pos(960,590)\\fad(250,250)}}{bloque['sub']}")
        t0 += 2.5
        ini_bloque = t0
        for j, (clip, ini, fin, *rest) in enumerate(bloque["tramos"]):
            quitar = rest[0] if rest else ()
            spans = tramos_con_voz(clip, ini, fin, quitar)
            cam, ws, d = cortar(clip, spans, "largo", f"{nombre}_{k}_{j}")
            cams.append(cam)
            srt += [(a + t0, b + t0, w) for a, b, w in ws]
            t0 += d
        ev.append(f"Dialogue: 0,{ass_tiempo(ini_bloque)},{ass_tiempo(ini_bloque + 7)},Zocalo,,0,0,0,,{{\\an1\\pos(336,872)\\fad(300,300)}}{bloque['titulo']}")
        ev.append(f"Dialogue: 0,{ass_tiempo(ini_bloque)},{ass_tiempo(ini_bloque + 7)},ZocaloSub,,0,0,0,,{{\\an1\\pos(336,918)\\fad(300,300)}}{bloque['sub']}")
    if item.get("cierre"):
        # placa final (sin música): logo de fondo, líneas de cierre
        c = item["cierre"]; dur = c.get("duracion", 8)
        placa = f"{TMP}/{nombre}_cierre.mkv"
        run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=0x0A0A0A:s=1344x836:r=30:d={dur}",
             "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", str(dur),
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-c:a", "pcm_s16le", placa])
        cams.append(placa)
        estilos = ["Placa", "PlacaSub", "Cierre", "Cierre"]
        ys = [430, 520, 600, 650]
        for i, linea in enumerate(c["lineas"][:4]):
            ev.append(f"Dialogue: 0,{ass_tiempo(t0 + 0.2 + i * 0.4)},{ass_tiempo(t0 + dur)},{estilos[i]},,0,0,0,,{{\\pos(960,{ys[i]})\\fad(400,600)}}{linea}")
        capitulos_fin = t0
        t0 += dur
    lst = f"{TMP}/{nombre}_all.txt"
    open(lst, "w").write("".join(f"file '{c}'\n" for c in cams))
    cam = f"{TMP}/{nombre}_cam_all.mkv"
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", cam])
    ass = f"{TMP}/{nombre}.ass"
    open(ass, "w").write(ESTILOS_LARGO + "\n".join(ev) + "\n")
    out = f"{T}/render/{nombre}.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", f"{T}/render/fondo-largo.png", "-i", cam,
         "-filter_complex",
         f"[0:v][1:v]overlay=288:118:shortest=1,ass={ass}:fontsdir={FUENTES}[v];"
         "[1:a]highpass=f=80,loudnorm=I=-14:TP=-1.5:LRA=9[a]",
         "-map", "[v]", "-map", "[a]", "-r", "30", "-c:v", "libx264", "-preset", "medium", "-crf", "19",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", out])
    # subtítulos .srt (frases de hasta ~8 palabras) y capítulos para la descripción
    lineas, cur = [], []
    for w in srt:
        if cur and (len(cur) >= 8 or w[0] - cur[-1][1] > 0.8):
            lineas.append(cur); cur = []
        cur.append(w)
    if cur: lineas.append(cur)
    def st(t):
        ms = int(round(t * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    with open(f"{T}/render/{nombre}.srt", "w") as f:
        for i, l in enumerate(lineas, 1):
            f.write(f"{i}\n{st(l[0][0])} --> {st(l[-1][1])}\n{' '.join(w for _, _, w in l)}\n\n")
    with open(f"{T}/render/{nombre}-capitulos.txt", "w") as f:
        for t, c in capitulos:
            f.write(f"{int(t // 60)}:{int(t % 60):02d} {c}\n")
    print(f"{nombre}: {t0 / 60:.1f} min")


solo = sys.argv[3:] if len(sys.argv) > 3 else None
for it in plan:
    if solo and it["archivo"] not in solo: continue
    (largo if "bloques" in it else short)(it)
