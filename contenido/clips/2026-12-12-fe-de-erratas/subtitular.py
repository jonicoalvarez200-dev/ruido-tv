"""Arma subtítulos .ass (palabra activa en lima) a partir de palabras-*.txt.
Uso: python3 subtitular.py palabras.txt salida.ass"""
import sys
LIMA = "&H001FFFD7&"  # #D7FF1F en formato ASS (BGR)
def t(s):
    h = int(s // 3600); m = int(s % 3600 // 60); sec = s % 60
    return f"{h}:{m:02d}:{sec:05.2f}"
renglones, actual = [], []
for linea in open(sys.argv[1], encoding="utf-8"):
    linea = linea.strip()
    if not linea or linea.startswith("#"):
        continue
    partes = linea.split()
    actual.append((partes[0], float(partes[1]), float(partes[2])))
    if len(partes) > 3 and partes[3] == "|":
        renglones.append(actual); actual = []
if actual:
    renglones.append(actual)
cab = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Archivo Black,74,&H00FFFFFF,&H00FFFFFF,&H000A0A0A,&H80000000,0,0,0,0,100,100,0,0,1,6,2,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev = []
for r in renglones:
    for i, (pal, ini, fin) in enumerate(r):
        hasta = r[i + 1][1] if i + 1 < len(r) else fin
        txt = " ".join((("{\\c" + LIMA + "}" + p + "{\\c&H00FFFFFF&}") if j == i else p) for j, (p, _, _) in enumerate(r))
        ev.append(f"Dialogue: 0,{t(ini)},{t(hasta)},Sub,,0,0,0,,{{\\pos(540,1560)}}{txt}")
open(sys.argv[2], "w", encoding="utf-8").write(cab + "\n".join(ev) + "\n")
print(f"{len(renglones)} renglones, {len(ev)} eventos")
