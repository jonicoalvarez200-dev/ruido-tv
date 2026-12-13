import json,subprocess
D='/tmp/claude-0/s/354127616315/scratchpad/sal'
WA='/tmp/claude-0/s/354127616315/scratchpad/wa/wa.mp4'
REPO='/home/user/ruido-tv'
OUT=f'{D}/saludo-reel-v1.mp4'
W=json.load(open(f'{D}/words_mix.json'))
# (inicio de la primera palabra, fin de la última). Orden de la historia:
RAW=[(161.90,169.78),   # GANCHO: solamente en Sábado de Glorias traemos de regreso el pasado y lo vivimos como presente
     (132.95,145.76),   # aquí somos Sábado de Glorias, donde las glorias de la música... cobran vida
     (3.92,11.16),      # un placer haber compartido otro momento musical... otro viaje hacia el pasado
     (169.80,177.38),   # gracias a todo el equipo, gracias a la audiencia de LV7
     (96.30,98.64),(101.20,125.12),(126.04,132.90),  # invitación: el próximo sábado... allí nos vas a encontrar
     (182.84,190.46)]   # mi nombre es Charly Moreno y te espero el próximo sábado a las dos de la tarde
FIX=[('sábados de glorias','Sábado de Glorias'),('Kik','Kick'),('lb7','LV7'),('a audiencia','a la audiencia'),
     ('radio tucumán','Radio Tucumán'),('charly moreno','Charly Moreno'),('a M930','AM 930'),('102 .7','102.7'),
     ('las 2 de','las dos de'),('Radio TV guion bajo OK.','RUIDOTV_OK.'),('RUIDO TV guion bajo OK.','RUIDOTV_OK.')]
# márgenes: aprovechar el silencio natural antes y después (sin pisar otra palabra)
X=0.08  # cruce de audio en cada corte
CLIPS=[];TAILS=[]
for i,(a,b) in enumerate(RAW):
    prev=max([x[1] for x in W if x[0]<a-0.05] or [a-1]); nxt=min([x[0] for x in W if x[1]>b+0.05] or [b+1])
    a2=a if i==0 else max(a-0.18,prev+0.02); b2=min(b+0.25,nxt-0.02)
    sa=a2 if i==0 else min(a2,max(a2-X,prev+0.01)); eb=max(b2,min(b2+X,nxt-0.01))
    CLIPS.append((round(a2,2),round(b2,2))); TAILS.append((round(sa,3),round(eb,3)))
def ts(t): return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
ev=[];off=0;starts=[]
for a,b in CLIPS:
    starts.append(off)
    ws=[x for x in W if x[1]>a+0.03 and x[0]<b-0.05]; chunk=[]
    def flush():
        if not chunk: return
        ev.append([max(chunk[0][0],a)-a+off,min(chunk[-1][1],b)-a+off,' '.join(c[2].strip() for c in chunk)]); chunk.clear()
    for j,x in enumerate(ws):
        chunk.append(x); nx=ws[j+1][2].strip() if j+1<len(ws) else ''
        if x[2].strip()[-1] in '.,?!' or (len(chunk)>=4 and not (nx and nx[-1] in '.,?!' and len(chunk)<5)): flush()
    flush(); off+=b-a
main=off; END=3.5; TOTAL=main+END
import re
full=' ¦ '.join(e[2] for e in ev)
for k,v in FIX:
    pat=r',?(\s¦)?\s'.join(re.escape(x) for x in k.split(' '))
    def rep(m,v=v): return v+' ¦'*m.group(0).count('¦')
    full=re.sub(pat,rep,full,flags=re.I)
parts=[p.strip() for p in full.split('¦')]
parts=[p for p in parts]
for e,t in zip(ev,parts): e[2]=t
for i in range(1,len(ev)):
    if not ev[i][2]: ev[i][0]=ev[i-1][0]; ev[i][2]=ev[i-1][2]; ev[i-1][2]=''
ev=[e for e in ev if e[2]]
ev[0][2]=ev[0][2][0].upper()+ev[0][2][1:]
for i,e in enumerate(ev):
    if i and ev[i-1][2].rstrip()[-1] in '.?!': e[2]=e[2][0].upper()+e[2][1:]
    if e[2].endswith(','): e[2]=e[2][:-1]
for e in ev:
    pass
for i in range(len(ev)-1):
    if ev[i+1][0]-ev[i][1]<0.7: ev[i][1]=ev[i+1][0]
ass="""[Script Info]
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
Style: Hook,Archivo Black,58,&H00FFFFFF,&H00FFFFFF,&H008B3BFF,&H008B3BFF,0,0,0,0,100,100,0,0,3,16,0,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
L=lambda s,e,st,t,ly=0: f"Dialogue: {ly},{ts(s)},{ts(e)},{st},,0,0,0,,{t}\n"
ass+=L(0,main,'Kicker','MÚSICA DEL RECUERDO')+L(0,main,'Title','{\\fs92}SÁBADO DE GLORIAS')
ass+=L(0,main,'Low1','CHARLY MORENO · SÁBADO DE GLORIAS')+L(0,main,'Low2','Sábados de 14 a 18 h · RUIDO TV y LV7 Radio Tucumán')
ass+=L(0.15,4.6,'Hook','{\\pos(540,1240)\\fad(150,200)}¿EXTRAÑÁS LA\\NMÚSICA DE ANTES?',1)
for s,e,t in ev: ass+=L(s,e,'Sub',t.upper().replace('\\H','\\h'))
ass+=L(main,TOTAL,'Kicker','{\\pos(540,760)\\an5\\fad(400,0)}TE ESPERAMOS EL PRÓXIMO SÁBADO')+L(main,TOTAL,'Title','{\\pos(540,880)\\an5\\fs96\\fad(400,0)}SÁBADO\\NDE GLORIAS')+L(main+0.3,TOTAL,'Low1','{\\pos(540,1080)\\an5\\fad(400,0)}SÁBADOS DE 14 A 18 H')+L(main+0.3,TOTAL,'Low2','{\\pos(540,1150)\\an5\\fad(400,0)}RUIDO TV y LV7 Radio Tucumán')
open(f'{D}/subs4.ass','w').write(ass)
fc=[];n=len(CLIPS)
for i,(a,b) in enumerate(CLIPS):
    d=b-a
    cr="crop=640:396:222:84" if i%2==0 else "crop=500:310:262:96"   # plano normal / plano cerrado alternados
    fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,{cr},scale=2160:1336,zoompan=z='1+0.00025*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x668:fps=30,setsar=1[v{i}]")
    sa,eb=TAILS[i]; fi=2*(a-sa)+0.04; fo=2*(eb-b)+0.04; dl=max(starts[i]-(a-sa),0)
    fc.append(f"[0:a]atrim={sa}:{eb},asetpts=PTS-STARTPTS,afade=t=in:d={fi:.3f}:curve=qsin,afade=t=out:st={(eb-sa)-fo:.3f}:d={fo:.3f}:curve=qsin,adelay={int(dl*1000)}:all=1[a{i}]")
fc.append(''.join(f"[v{i}]" for i in range(n))+f"concat=n={n}:v=1:a=0,fade=t=out:st={main-0.35:.3f}:d=0.35[cv]")
fc.append(''.join(f"[a{i}]" for i in range(n))+f"amix=inputs={n}:normalize=0:dropout_transition=0,atrim=0:{main:.3f},highpass=f=80,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[ca]")
fc.append(f"anullsrc=r=48000:cl=mono,atrim=0:{END:.3f}[sa]")
fc.append(f"color=c=0x0A0A0A:s=1080x1920:r=30:d={TOTAL:.3f}[bg]")
fc.append("[1:v]scale=300:-1[logo]")
fc.append("[bg][cv]overlay=0:620:eof_action=pass[b0]")
fc.append("[b0]null[b1]")
fc.append(f"[b1]drawbox=x=0:y=614:w=1080:h=6:c=0xD7FF1F:t=fill:enable='lt(t,{main:.2f})',drawbox=x=0:y=1288:w=1080:h=6:c=0xD7FF1F:t=fill:enable='lt(t,{main:.2f})'[b2]")
fc.append("[b2][logo]overlay=(W-w)/2:150[b3]")
fc.append(f"[b3]ass={D}/subs4.ass:fontsdir={REPO}/assets/fuentes,fade=t=in:st=0:d=0.3[vout]")
fc.append("[ca][sa]concat=n=2:v=0:a=1[aout]")
cmd=['ffmpeg','-v','error','-y','-i',f'{D}/saludo.mp4','-loop','1','-i',f'{REPO}/marca/02-logos/v1/logo-principal-transparente-para-fondo-oscuro.png',
     '-filter_complex',';'.join(fc),'-map','[vout]','-map','[aout]','-t',f'{TOTAL:.3f}',
     '-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT]
subprocess.run(cmd,check=True)
print('clips',CLIPS);print('total',round(TOTAL,1))
for s,e,t in ev: print(f'{s:6.2f}-{e:6.2f} {t}')
