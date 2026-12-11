# Arma placa vertical + subtítulos ASS para un clip
import json,sys
from PIL import Image,ImageDraw,ImageFont
R='/home/user/ruido-tv/'
F=R+'assets/fuentes/'
LIME=(215,255,31,255); W,H=1080,1920
words_file,title,out=sys.argv[1],sys.argv[2],sys.argv[3]
# --- placa (fondo negro, huecos para cámaras en y=160..964 y 964..1768)
im=Image.new('RGBA',(W,H),(10,10,10,255)); d=ImageDraw.Draw(im)
import os
SINGLE=os.environ.get('LAYOUT')=='single'
if SINGLE: d.rectangle([0,160,W-1,1767],fill=(0,0,0,0))
else:
  for y0 in (160,964): d.rectangle([0,y0,W-1,y0+803],fill=(0,0,0,0))
logo=Image.open(R+'marca/02-logos/v1/logo-principal-transparente-para-fondo-oscuro.png')
logo=logo.resize((300,int(300*logo.height/logo.width))); im.alpha_composite(logo,(40,(160-logo.height)//2))
ft=ImageFont.truetype(F+'ArchivoBlack-Regular.ttf',40); fs=ImageFont.truetype(F+'Inter-SemiBold.ttf',26)
d.text((W-40,62),'SÁBADO DE GLORIAS',font=ft,fill=(255,255,255),anchor='rs')
d.text((W-40,104),'Música del recuerdo',font=fs,fill=LIME,anchor='rs')
if not SINGLE: d.line([0,963,W,963],fill=LIME,width=4)
# barra inferior
d.rounded_rectangle([40,1790,470,1880],radius=14,fill=LIME)
d.text((255,1835),'CHARLY MORENO',font=ImageFont.truetype(F+'ArchivoBlack-Regular.ttf',36),fill=(10,10,10),anchor='mm')
d.text((W-40,1828),'Sábados 14 a 18 h',font=ImageFont.truetype(F+'Inter-ExtraBold.ttf',30),fill=(255,255,255),anchor='rs')
d.text((W-40,1866),'LV7 Radio Tucumán · Kick · TikTok',font=fs,fill=(200,200,200),anchor='rs')
im.save(out+'_placa.png')
# --- subtítulos: grupos de hasta 3 palabras, corta en puntuación
ws=json.load(open(words_file)); groups=[]; cur=[]
for w in ws:
  cur.append(w)
  if len(cur)==3 or w[2][-1] in '.,?…' : groups.append(cur); cur=[]
if cur: groups.append(cur)
import re
HL=set(sys.argv[4].upper().split(',')) if len(sys.argv)>4 else set()
def key(w): return re.sub(r'[^\wÁÉÍÓÚÑÜ_\-]','',w.upper())
def t(s): return f"0:{int(s//60):02d}:{s%60:05.2f}"
ev=[]
for i,g in enumerate(groups):
  st=g[0][0]; en=min(g[-1][1]+0.4, groups[i+1][0][0] if i+1<len(groups) else g[-1][1]+0.8)
  txt=' '.join(('{\\c&H1FFFD7&}'+x[2].upper()+'{\\c&HFFFFFF&}') if key(x[2]) in HL else x[2].upper() for x in g)
  txt=txt.replace('...','').replace('…','')
  ev.append(f"Dialogue: 0,{t(st)},{t(en)},C,,0,0,0,,{txt}")
open(out+'.ass','w').write(f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: C,Archivo Black,74,&H00FFFFFF,&H00FFFFFF,&H000A0A0A,&H80000000,0,0,0,0,100,100,0,0,1,7,2,5,60,60,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + '\n'.join(ev).replace(',C,,0,0,0,,',',C,,0,0,0,,{\\pos(540,'+('1460' if SINGLE else '964')+')}')+'\n')
