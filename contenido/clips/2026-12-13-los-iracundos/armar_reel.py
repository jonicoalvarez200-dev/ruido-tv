import json, subprocess, sys, os
S = os.environ.get("TRABAJO", ".")  # carpeta con dl/iracundos.mp4, up/wa.mp4 (archivo) y transcript.json
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../.."))
SRC = f"{S}/dl/iracundos.mp4"
OUT = sys.argv[1] if len(sys.argv) > 1 else f"{S}/iracundos-reel.mp4"

# (src_start, src_end, headline_line1, headline_line2)
SEGS = [
    (237.60, 249.60, "¿LOS BEATLES", "SUDAMERICANOS?"),
    (70.05, 83.00, "LOS IRACUNDOS", "CONQUISTARON AMÉRICA"),
    (167.60, 170.30, "LOS HITS DE", "EDUARDO FRANCO"),
    (175.35, 186.30, "LOS HITS DE", "EDUARDO FRANCO"),
]
END_SRC = (249.90, 253.40)  # "Tú me diste amor, tú me diste fe" under end card

FIX = {"Rodillas": "rodillas", "a@178.70": "de"}
LIME_WORDS = {"BEATLES", "SUDAMERICANOS", "IRACUNDOS", "AMÉRICA", "LATINA",
              "PUERTO", "MONTT", "RODILLAS", "SOLA", "AMOR", "FE", "EDUARDO", "FRANCO", "URUGUAYO"}

words = [w for s in json.load(open(f"{S}/transcript.json")) for w in s["words"]]

def t(x):
    h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f"{h}:{m:02d}:{s:05.2f}"

# --- captions ---
caps = []
out = 0.0
bounds = []
for a, b, h1, h2 in SEGS:
    seg_w = []
    for w in words:
        if a - 0.05 <= w["s"] < b:
            txt = w["w"].strip()
            txt = FIX.get(f"{txt}@{w['s']:.2f}", FIX.get(txt, txt))
            seg_w.append((w["s"] - a + out, min(w["e"], b) - a + out, txt))
    # chunk: max 3 words, break after punctuation
    chunk = []
    for i, (ws, we, txt) in enumerate(seg_w):
        if chunk and ws - chunk[-1][1] > 0.6:
            caps.append(chunk); chunk = []
        chunk.append((ws, we, txt))
        if len(chunk) == 3 or txt[-1] in ",.?" or i == len(seg_w) - 1:
            caps.append(chunk); chunk = []
    bounds.append((out, out + b - a, h1, h2))
    out += b - a
END_START = out
END_LEN = END_SRC[1] - END_SRC[0]
TOTAL = out + END_LEN

def fmt_chunk(ch):
    parts = []
    for _, _, txt in ch:
        up = txt.upper().rstrip(",.")
        core = up.strip(",.?¿")
        if core in LIME_WORDS:
            parts.append(r"{\c&H1FFFD7&}" + up + r"{\c&HFFFFFF&}")
        else:
            parts.append(up)
    return " ".join(parts).rstrip(",.")

ev = []
for i, ch in enumerate(caps):
    st = ch[0][0]
    en = ch[-1][1] + 0.25
    if i + 1 < len(caps):
        en = min(en, caps[i + 1][0][0])
    seg_end = next(e for s, e, *_ in bounds if s - 0.01 <= st < e)
    en = min(en, seg_end)
    ev.append(f"Dialogue: 2,{t(st)},{t(en)},Cap,,0,0,0,,{{\\fscx85\\fscy85\\t(0,90,\\fscx100\\fscy100)}}{fmt_chunk(ch)}")

# headlines (merge consecutive identical)
merged = []
for s, e, h1, h2 in bounds:
    if merged and merged[-1][2:] == (h1, h2):
        merged[-1] = (merged[-1][0], e, h1, h2)
    else:
        merged.append((s, e, h1, h2))
for s, e, h1, h2 in merged:
    ev.append(f"Dialogue: 1,{t(s)},{t(e)},Head,,0,0,0,,{{\\fad(150,0)\\pos(540,470)}}{h1}\\N{{\\c&H1FFFD7&}}{h2}")

# fixed top texts
ev.append(f"Dialogue: 1,{t(0)},{t(TOTAL)},Prog,,0,0,0,,{{\\pos(540,232)}}SÁBADO DE GLORIAS")
ev.append(f"Dialogue: 1,{t(0)},{t(END_START)},Sub,,0,0,0,,{{\\pos(540,292)}}SÁBADOS DE 14 A 18 HS · LV7 RADIO TUCUMÁN")
ev.append(f"Dialogue: 1,{t(0)},{t(END_START)},Name,,0,0,0,,{{\\pos(540,1610)}}CHARLY MORENO {{\\c&H1FFFD7&}}· CONDUCCIÓN")

ev.append(f"Dialogue: 2,{t(19.11)},{t(24.95)},Arch,,0,0,0,,{{\\fad(120,120)\\pos(60,668)}}● IMÁGENES DE ARCHIVO")
# end card
E = END_START
ev += [
    f"Dialogue: 3,{t(E)},{t(TOTAL)},EndBig,,0,0,0,,{{\\fad(250,0)\\pos(540,760)}}TÚ ME DISTE AMOR,\\NTÚ ME DISTE FE",
    f"Dialogue: 3,{t(E+0.3)},{t(TOTAL)},EndMid,,0,0,0,,{{\\fad(250,0)\\pos(540,960)}}LOS IRACUNDOS · EDUARDO FRANCO",
    f"Dialogue: 3,{t(E+0.6)},{t(TOTAL)},EndHS,,0,0,0,,{{\\fad(250,0)\\pos(540,1130)}}SÁBADOS DE 14 A 18 HS",
    f"Dialogue: 3,{t(E+0.6)},{t(TOTAL)},EndMid,,0,0,0,,{{\\fad(250,0)\\pos(540,1215)}}LV7 Radio Tucumán y en vivo en RUIDO TV",
    f"Dialogue: 3,{t(E+0.9)},{t(TOTAL)},EndSmall,,0,0,0,,{{\\fad(250,0)\\pos(540,1330)}}Hacemos ruido.",
]

ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Arch,Inter SemiBold,30,&H001FFFD7,&H00FFFFFF,&H000A0A0A,&HA0000000,0,0,0,0,100,100,2,0,3,8,0,7,0,0,0,1
Style: Cap,Archivo Black,74,&H00FFFFFF,&H00FFFFFF,&H000A0A0A,&H80000000,0,0,0,0,100,100,0,0,1,7,3,2,60,60,470,1
Style: Head,Archivo Black,84,&H00FFFFFF,&H00FFFFFF,&H000A0A0A,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,40,40,0,1
Style: Prog,Archivo Black,52,&H00FFFFFF,&H00FFFFFF,&H000A0A0A,&H00000000,0,0,0,0,100,100,2,0,1,0,0,5,0,0,0,1
Style: Sub,Inter SemiBold,32,&H001FFFD7,&H00FFFFFF,&H000A0A0A,&H00000000,0,0,0,0,100,100,1,0,1,0,0,5,0,0,0,1
Style: Name,Inter ExtraBold,38,&H00FFFFFF,&H00FFFFFF,&H000A0A0A,&H00000000,0,0,0,0,100,100,1,0,1,0,0,5,0,0,0,1
Style: EndBig,Archivo Black,82,&H00FFFFFF,&H00FFFFFF,&H000A0A0A,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,40,40,0,1
Style: EndMid,Inter SemiBold,40,&H00FFFFFF,&H00FFFFFF,&H000A0A0A,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,40,40,0,1
Style: EndHS,Archivo Black,78,&H001FFFD7,&H00FFFFFF,&H000A0A0A,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,40,40,0,1
Style: EndSmall,Inter Regular,38,&H00AAAAAA,&H00FFFFFF,&H000A0A0A,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "\n".join(ev) + "\n"
open(f"{S}/caps.ass", "w").write(ass)

# --- video ---
fc = []
n = len(SEGS)
for i, (a, b, *_) in enumerate(SEGS):
    fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,crop=480:402:240:80,scale=1080:904:flags=lanczos,setsar=1[v{i}]")
    fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st={b-a-0.05}:d=0.05[a{i}]")
a, b = END_SRC
fc.append(f"color=c=0x0A0A0A:s=1080x904:r=30:d={END_LEN},setsar=1[v{n}]")
fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=out:st={END_LEN-1.0}:d=1.0[a{n}]")
fc.append("".join(f"[v{i}][a{i}]" for i in range(n + 1)) + f"concat=n={n+1}:v=1:a=1[cv0][ca]")
# --- b-roll de archivo (sin marca de TikTok: recorte que la deja afuera) ---
BR_AT = 19.11  # "Ellos, solamente ellos..."
BR = [(137.0, 138.6, 150), (23.5, 27.74, 330)]  # (inicio, fin, x del recorte 621x520)
look = ("scale=w='1080*(1+0.05*t/3)':h=-2:eval=frame,crop=1080:904,"
        "eq=contrast=1.08:saturation=0.8:gamma=0.97,"
        "colorbalance=rs=0.06:gs=0.02:bs=-0.06:rh=0.04:bh=-0.04,"
        "noise=alls=10:allf=t,vignette=PI/4.5,setsar=1,fps=30")
for j, (a2, b2, x2) in enumerate(BR):
    fc.append(f"[2:v]trim={a2}:{b2},setpts=PTS-STARTPTS,crop=621:520:{x2}:0,{look}" + (",fade=t=in:d=0.12:color=white" if j == 0 else "") + f"[br{j}]")
fc.append("".join(f"[br{j}]" for j in range(len(BR))) + f"concat=n={len(BR)}:v=1:a=0,setpts=PTS+{BR_AT}/TB[brall]")
fc.append("[cv0][brall]overlay=0:0:eof_action=pass[cv]")

fc.append(f"color=c=0x0A0A0A:s=1080x1920:r=30:d={TOTAL}[bg]")
# lime frame around video
fc.append("[cv]pad=1092:916:6:6:color=0xD7FF1F[cvb]")
fc.append(f"[bg][cvb]overlay=-6:629:enable='lt(t,{END_START})'[b1]")
fc.append("[1:v]scale=300:-1[logo]")
fc.append("[b1][logo]overlay=(W-w)/2:62[b2]")
fc.append(f"[b2]ass={S}/caps.ass:fontsdir={REPO}/assets/fuentes,format=yuv420p[vout]")
fc.append("[ca]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]")

cmd = ["ffmpeg", "-v", "error", "-y", "-i", SRC,
       "-i", f"{REPO}/marca/02-logos/v1/logo-principal-transparente-para-fondo-oscuro.png",
       "-i", f"{S}/up/wa.mp4",
       "-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "[aout]",
       "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-profile:v", "high", "-r", "30",
       "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", f"{TOTAL}", OUT]
subprocess.run(cmd, check=True)
print("total", round(TOTAL, 2), "->", OUT)
