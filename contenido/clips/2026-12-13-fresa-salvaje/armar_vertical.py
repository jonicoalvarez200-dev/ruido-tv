import json,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
V="/tmp/claude-0/s/320165090675/scratchpad/v"; O="/tmp/claude-0/s/320165090675/scratchpad/v2"
R="/home/user/ruido-tv"; F=R+"/assets/fuentes/"
LIME=(215,255,31); W,H=1080,1920
AB=lambda s:ImageFont.truetype(F+"ArchivoBlack-Regular.ttf",s)
IX=lambda s:ImageFont.truetype(F+"Inter-ExtraBold.ttf",s)
IS=lambda s:ImageFont.truetype(F+"Inter-SemiBold.ttf",s)
VY,VH=520,860   # video slot
SEG=[(167.7,198.7),(303.2,324.5),(341.3,346.0)]
CLIP=(12.2,32.2); END=2.5
def ctext(d,y,t,f,fill):
    w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=fill)
# overlay común
ov=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
logo=Image.open(R+"/marca/02-logos/v1/logo-principal-transparente-para-fondo-oscuro.png").convert("RGBA")
logo=logo.resize((int(logo.width*80/logo.height),80),Image.LANCZOS); ov.alpha_composite(logo,((W-logo.width)//2,110))
ctext(d,240,"LA HISTORIA DE",IX(44),LIME)
ctext(d,300,"FRESA SALVAJE",AB(104),(255,255,255))
ctext(d,438,"el clásico de Camilo Sesto",IS(46),(230,230,230))
d.rectangle([0,VY-6,W,VY-1],fill=LIME); d.rectangle([0,VY+VH,W,VY+VH+5],fill=LIME)
ctext(d,1700,"SÁBADO DE GLORIAS · SÁBADOS 14 A 18 HS",IX(34),LIME)
ctext(d,1748,"LV7 Radio Tucumán · RUIDO TV",IS(32),(220,220,220))
ov.save(O+"/ov.png")
def lower(name,title,sub):
    im=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    f1,f2=AB(44),IS(30); w=max(d.textlength(title,font=f1),d.textlength(sub,font=f2))+150
    y=VY+VH-150
    d.rounded_rectangle([30,y,30+w,y+110],18,fill=(10,10,10,225))
    d.rounded_rectangle([46,y+19,46+72,y+91],14,fill=LIME)
    r=AB(50); d.text((46+36-d.textlength("R",font=r)/2,y+16),"R",font=r,fill=(10,10,10))
    d.text((140,y+14),title,font=f1,fill="white"); d.text((140,y+66),sub,font=f2,fill=LIME)
    im.save(O+"/"+name)
lower("lt1.png","CHARLY MORENO","Conducción · Sábado de Glorias")
lower("lt2.png","CAMILO SESTO","Fresa salvaje")
# placa final
im=Image.new("RGB",(W,H),(10,10,10)); d=ImageDraw.Draw(im)
lg=Image.open(R+"/marca/02-logos/v1/logo-principal-transparente-para-fondo-oscuro.png").convert("RGBA")
lg=lg.resize((700,int(lg.height*700/lg.width)),Image.LANCZOS); im.paste(lg,((W-700)//2,700),lg)
ctext(d,720+lg.height+30,"Hacemos ruido.",IX(64),LIME)
ctext(d,1180,"Sábado de Glorias",AB(60),(255,255,255))
ctext(d,1260,"Sábados de 14 a 18 HS · LV7 Radio Tucumán",IS(38),(220,220,220))
im.save(O+"/end.png")
# subtítulos ASS (palabra activa en lima)
words=json.load(open(V+"/words.json"))
def ts(t):
    h=int(t//3600);m=int(t%3600//60);s=t%60;return f"{h}:{m:02d}:{s:05.2f}"
ev=[];off=0
for a,b in SEG:
    ws=[(w,s-a+off,e-a+off) for w,s,e in words if s>=a-0.05 and e<=b+0.3]
    # agrupar en bloques de hasta 3 palabras, cortando en pausas y puntuación
    ch=[];cur=[]
    for i,x in enumerate(ws):
        cur.append(x)
        nxt=ws[i+1] if i+1<len(ws) else None
        if len(cur)==3 or x[0][-1] in ",.?" or not nxt or nxt[1]-x[2]>0.6:
            ch.append(cur);cur=[]
    for c in ch:
        for j,(w,s,e) in enumerate(c):
            end=c[j+1][1] if j+1<len(c) else min(e+0.4,b-a+off)
            txt=" ".join(("{\\c&H1FFFD7&}" if k==j else "{\\c&HFFFFFF&}")+x[0].strip(",.?").upper() for k,x in enumerate(c))
            ev.append(f"Dialogue: 0,{ts(s)},{ts(max(end,s+0.05))},S,,0,0,0,,{txt}")
    off+=b-a
ass=f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: S,Archivo Black,82,&H00FFFFFF,&H00FFFFFF,&H000A0A0A,&H99000000,0,0,0,0,100,100,0,0,1,7,3,8,60,60,1430,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""+"\n".join(ev)+"\n"
open(O+"/subs.ass","w").write(ass)
P=off; total=P+CLIP[1]-CLIP[0]+END
print("programa",P,"total",total)
# ffmpeg
fc=[]
for i,(a,b) in enumerate(SEG):
    L=b-a
    fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=30[p{i}]")
    fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.15,afade=t=out:st={L-0.2}:d=0.2[q{i}]")
n=len(SEG)
fc.append("".join(f"[p{i}]" for i in range(n))+f"concat=n={n}:v=1:a=0,crop=505:402:280:80,scale={W}:{VH}:flags=lanczos,setsar=1,format=yuv420p[pv1]")
fc.append("".join(f"[q{i}]" for i in range(n))+f"concat=n={n}:v=0:a=1,loudnorm=I=-14:TP=-1.5,aresample=48000[pa]")
fc.append(f"[1:v]trim={CLIP[0]}:{CLIP[1]},setpts=PTS-STARTPTS,fps=30,crop=576:459:0:190,scale={W}:{VH}:flags=lanczos,setsar=1,format=yuv420p[cv1]")
cl=CLIP[1]-CLIP[0]
fc.append(f"[1:a]atrim={CLIP[0]}:{CLIP[1]},asetpts=PTS-STARTPTS,aresample=48000,loudnorm=I=-14:TP=-1.5,aresample=48000,afade=t=in:d=0.3,afade=t=out:st={cl-1.5}:d=1.5[ca]")
fc.append("[pv1][cv1]concat=n=2:v=1:a=0,split[fg0][bg0]")
fc.append(f"[bg0]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:3,eq=brightness=-0.32:saturation=0.6[bg]")
fc.append(f"[fg0]unsharp=5:5:0.6[fg]")
fc.append(f"[bg][fg]overlay=0:{VY}[m1]")
fc.append("[m1][2:v]overlay=0:0[m2]")
fc.append(f"[m2][3:v]overlay=0:0:enable='lt(t,{P})'[m3]")
fc.append(f"[m3][4:v]overlay=0:0:enable='gte(t,{P+0.6})'[m4]")
fc.append(f"[m4]subtitles={O}/subs.ass:fontsdir={F},fade=t=out:st={P+cl-0.6}:d=0.6,format=yuv420p,setsar=1,trim=duration={P+cl}[main]")
fc.append(f"[5:v]fps=30,format=yuv420p,trim=duration={END},setpts=PTS-STARTPTS,fade=t=in:d=0.4,setsar=1[ev]")
fc.append(f"anullsrc=r=48000:cl=stereo,atrim=duration={END}[ea]")
fc.append("[pa][ca][ea]concat=n=3:v=0:a=1[a]")
fc.append("[main][ev]concat=n=2:v=1:a=0[v]")
cmd=["ffmpeg","-y","-v","error","-i",V+"/camilo.mp4","-i",V+"/in.mp4","-loop","1","-i",O+"/ov.png","-loop","1","-i",O+"/lt1.png","-loop","1","-i",O+"/lt2.png","-loop","1","-t",str(END),"-i",O+"/end.png",
 "-filter_complex",";".join(fc),"-map","[v]","-map","[a]","-t",str(total),"-c:v","libx264","-preset","medium","-crf","19","-pix_fmt","yuv420p","-r","30","-c:a","aac","-b:a","192k","-ac","2","-movflags","+faststart",O+"/vertical.mp4"]
subprocess.run(cmd,check=True)
