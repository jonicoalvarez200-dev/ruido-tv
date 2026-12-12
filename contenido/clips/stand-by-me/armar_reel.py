import json,subprocess,os
D='/tmp/claude-0/s/354127616315/scratchpad/sbm'
REPO='/home/user/ruido-tv'
W=json.load(open(f'{D}/words.json'))
# (inicio, fin) en segundos del video original
CLIPS=[(265.00,269.32),(275.18,285.10),(106.95,120.98),(195.45,197.06),(198.38,202.98),(238.40,242.25),(245.05,249.78),
       (317.45,330.90),(331.38,348.62),(358.20,367.35)]
FIX={'aquí no':'a quién no','Benny King':'Ben E. King','una homenaje':'un homenaje',
     'Stand By Me':'Stand by Me','sino una':'sino un'}
END=6.0  # placa final
def ts(t):
    h=int(t//3600);m=int(t%3600//60);s=t%60
    return f"{h}:{m:02d}:{s:05.2f}"
# armar subtítulos en bloques de hasta 4 palabras
ev=[];off=0
for a,b in CLIPS:
    ws=[x for x in W if x[1]>a+0.1 and x[0]<b-0.05]
    chunk=[]
    def flush():
        if not chunk: return
        txt=' '.join(c[2].strip() for c in chunk)
        st=max(chunk[0][0],a)-a+off; en=min(chunk[-1][1],b)-a+off
        ev.append([st,en,txt]); chunk.clear()
    for j,x in enumerate(ws):
        chunk.append(x)
        nxt=ws[j+1][2].strip() if j+1<len(ws) else ''
        if x[2].strip()[-1] in '.,?!' or (len(chunk)>=4 and not (nxt and nxt[-1] in '.,?!' and len(chunk)<5)): flush()
    flush()
    off+=b-a
TOTAL=off+END
# corregir texto (sobre texto unido) y cerrar huecos
full='\n'.join(e[2] for e in ev)
for k,v in FIX.items(): full=full.replace(k,v).replace(k.replace(' ','\n'),v.replace(' ','\n',1) if False else v)
for e,t in zip(ev,full.split('\n')): e[2]=t
for i,e in enumerate(ev):
    if i==0 or ev[i-1][2].rstrip()[-1] in '.?!': e[2]=e[2][0].upper()+e[2][1:]
for i in range(len(ev)-1):
    if ev[i+1][0]-ev[i][1]<0.6: ev[i][1]=ev[i+1][0]
ass=f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Archivo Black,76,&H00FFFFFF,&H00FFFFFF,&H000A0A0A,&H00000000,0,0,0,0,100,100,0,0,1,6,0,8,70,70,1345,1
Style: Kicker,Inter ExtraBold,44,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,4,0,1,0,0,8,60,60,330,1
Style: Title,Archivo Black,112,&H001FFFD7,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,8,60,60,395,1
Style: Low1,Archivo Black,46,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,2,60,60,175,1
Style: Low2,Inter SemiBold,36,&H009A9A9A,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,2,60,60,120,1
Style: Hook,Archivo Black,60,&H00FFFFFF,&H00FFFFFF,&H00000000,&H008B3BFF,0,0,0,0,100,100,0,0,3,18,0,8,80,80,1230,1
Style: EndBig,Archivo Black,140,&H001FFFD7,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,60,60,0,1
Style: EndMid,Inter ExtraBold,56,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,2,0,1,0,0,5,60,60,0,1
Style: EndSm,Inter SemiBold,42,&H009A9A9A,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
main=TOTAL-END
L=lambda s,e,st,t: f"Dialogue: 0,{ts(s)},{ts(e)},{st},,0,0,0,,{t}\n"
ass+=L(0,main,'Kicker','LA HISTORIA DETRÁS DE')
ass+=L(0,main,'Title','STAND BY ME')
ass+=L(0,main,'Low1','CHARLY MORENO · SÁBADO DE GLORIAS')
ass+=L(0,main,'Low2','Sábados de 14 a 18 h · RUIDO TV y LV7 Radio Tucumán')
for s,e,t in ev: ass+=L(s,e,'Sub',t.upper())
E0=main
ass+=L(E0,TOTAL,'EndMid','{\\pos(540,700)\\fad(300,0)}JOHN LENNON')
ass+=L(E0,TOTAL,'EndBig','{\\pos(540,840)\\fad(300,0)}STAND\\NBY ME')
ass+=L(E0+0.4,TOTAL,'EndSm','{\\pos(540,1100)\\fad(300,0)}Escuchala en Sábado de Glorias')
ass+=L(E0+0.4,TOTAL,'EndSm','{\\pos(540,1160)\\fad(300,0)}Sábados de 14 a 18 h · RUIDO TV y LV7')
open(f'{D}/subs.ass','w').write(ass)
# filtro
fc=[];n=len(CLIPS)
for i,(a,b) in enumerate(CLIPS):
    d=b-a
    fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,crop=640:396:222:84,scale=1080:-2,setsar=1[v{i}]")
    fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st={d-0.06:.3f}:d=0.06[a{i}]")
fc.append(''.join(f"[v{i}][a{i}]" for i in range(n))+f"concat=n={n}:v=1:a=1[cv][ca]")
fc.append(f"color=c=0x0A0A0A:s=1080x1920:r=30:d={TOTAL:.3f}[bg]")
fc.append("[1:v]scale=300:-1[logo]")
fc.append("[bg][cv]overlay=0:620:eof_action=pass[b1]")
fc.append(f"[b1]drawbox=x=0:y=614:w=1080:h=6:c=0xD7FF1F:t=fill:enable='lt(t,{main:.2f})',drawbox=x=0:y=1288:w=1080:h=6:c=0xD7FF1F:t=fill:enable='lt(t,{main:.2f})'[b2]")
fc.append(f"[b2][logo]overlay=(W-w)/2:150[b3]")
fc.append(f"[b3]ass={D}/subs.ass:fontsdir={REPO}/assets/fuentes,fade=t=in:st=0:d=0.3[vout]")
fc.append(f"[ca]apad=whole_dur={TOTAL:.3f},highpass=f=80,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]")
cmd=['ffmpeg','-v','error','-y','-i',f'{D}/standbyme.mp4','-loop','1','-i',f'{REPO}/marca/02-logos/v1/logo-principal-transparente-para-fondo-oscuro.png',
     '-filter_complex',';'.join(fc),'-map','[vout]','-map','[aout]','-t',f'{TOTAL:.3f}',
     '-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',
     f'{D}/out/stand-by-me-reel-v2.mp4']
subprocess.run(cmd,check=True)
print('total',TOTAL); [print(f'{s:6.2f}-{e:6.2f} {t}') for s,e,t in ev]
