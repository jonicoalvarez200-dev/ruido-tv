import json,subprocess,re
D='/tmp/claude-0/s/354127616315/scratchpad/sal'
REPO='/home/user/ruido-tv'
OUT=f'{D}/saludo-reel-v2.mp4'
W=json.load(open(f'{D}/words_mix.json'))
W=[x for x in W if x[0]<190.4]
for x in W:
    if abs(x[0]-169.04)<0.05 or abs(x[0]-144.94)<0.05: x[2]='presente.'
    if abs(x[0]-176.06)<0.05: x[2]='Tucumán.'
    if abs(x[0]-182.84)<0.05: x[2]='Mi'
CHANT=[('tarde',190.18,190.46),('para',190.6,190.85),('hacer',190.9,191.3),('sábado,',191.8,192.6)]+[('sábado,',t,t+0.9) for t in (193.2,194.3,195.5,196.8,197.9,199.0,200.3,201.5,202.9)]
W=[x for x in W if not abs(x[0]-190.18)<0.05]+[[a,b,w] for w,a,b in CHANT]
W.sort()
# (inicio, fin, [cambios de plano dentro del tramo]) en segundos del original
RAW=[(96.30,98.64,[]),                                  # El próximo sábado
     (101.20,145.76,[107.86,113.20,126.04,132.90,138.26]),  # te invito... allí nos vas a encontrar. Aquí somos Sábado de Glorias...
     (161.90,177.38,[165.20,169.78,173.06]),            # solamente en Sábado de Glorias... gracias al equipo y a la audiencia
     (182.84,212.30,[186.38,190.60,196.80,203.50])]     # mi nombre es Charly Moreno... para hacer sábado, sábado, sábado
CARD_AT=203.5   # desde acá (tiempo del original) se ve la placa con la info, mientras sigue el "sábado, sábado"
FIX=[('sábados de glorias','Sábado de Glorias'),('Kik','Kick'),('lb7','LV7'),('a audiencia','a la audiencia'),
     ('radio tucumán','Radio Tucumán'),('charly moreno','Charly Moreno'),('a M930','AM 930'),('102 .7','102.7'),
     ('las 2 de','las dos de'),('Radio TV guion bajo OK.','RadioTV_ok.')]
X=0.08
CROPS=["crop=640:396:222:84","crop=500:310:262:96"]
CLIPS=[];TAILS=[]
for i,(a,b,_) in enumerate(RAW):
    prev=max([x[1] for x in W if x[0]<a-0.05] or [a-1]); nxt=min([x[0] for x in W if x[1]>b+0.05] or [b+1])
    a2=max(a-0.18,prev+0.02); b2=b if i==len(RAW)-1 else min(b+0.25,nxt-0.02)
    sa=min(a2,max(a2-X,prev+0.01)); eb=b2 if i==len(RAW)-1 else max(b2,min(b2+X,nxt-0.01))
    CLIPS.append((round(a2,2),round(b2,2))); TAILS.append((round(sa,3),round(eb,3)))
def ts(t): return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
def src2out(t):
    off=0
    for a,b in CLIPS:
        if a<=t<=b: return off+t-a
        off+=b-a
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
TOTAL=off; CARD=src2out(CARD_AT)
full=' ¦ '.join(e[2] for e in ev)
for k,v in FIX:
    pat=r',?(\s¦)?\s'.join(re.escape(x) for x in k.split(' '))
    full=re.sub(pat,lambda m,v=v: v+' ¦'*m.group(0).count('¦'),full,flags=re.I)
for e,t in zip(ev,[p.strip() for p in full.split('¦')]): e[2]=t
for i in range(1,len(ev)):
    if not ev[i][2]: ev[i][0]=ev[i-1][0]; ev[i][2]=ev[i-1][2]; ev[i-1][2]=''
ev=[e for e in ev if e[2] and e[0]<CARD-0.3]
ev[-1][1]=min(ev[-1][1],CARD)
ev[0][2]=ev[0][2][0].upper()+ev[0][2][1:]
for i,e in enumerate(ev):
    if i and ev[i-1][2].rstrip()[-1] in '.?!': e[2]=e[2][0].upper()+e[2][1:]
    if e[2].endswith(','): e[2]=e[2][:-1]
for i in range(len(ev)-1):
    if ev[i+1][0]-ev[i][1]<0.7: ev[i][1]=ev[i+1][0]
H=r"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Archivo Black,76,&H00FFFFFF,&H00FFFFFF,&H000A0A0A,&H00000000,0,0,0,0,100,100,0,0,1,6,0,8,70,70,1345,1
Style: Kicker,Inter ExtraBold,44,&H00FFFFFF,&H00FFFFFF,&H000A0A0A,&H00000000,0,0,0,0,100,100,4,0,1,2,0,8,60,60,330,1
Style: Title,Archivo Black,92,&H001FFFD7,&H00FFFFFF,&H000A0A0A,&H00000000,0,0,0,0,100,100,0,0,1,3,0,8,60,60,395,1
Style: Low1,Archivo Black,46,&H00FFFFFF,&H00FFFFFF,&H000A0A0A,&H00000000,0,0,0,0,100,100,0,0,1,2,0,2,60,60,175,1
Style: Low2,Inter SemiBold,36,&H00DDDDDD,&H00FFFFFF,&H000A0A0A,&H00000000,0,0,0,0,100,100,0,0,1,2,0,2,60,60,120,1
Style: Hook,Archivo Black,58,&H00FFFFFF,&H00FFFFFF,&H008B3BFF,&H008B3BFF,0,0,0,0,100,100,0,0,3,16,0,5,60,60,0,1
Style: C,Inter ExtraBold,46,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,2,0,1,0,0,5,60,60,0,1
Style: CBig,Archivo Black,104,&H001FFFD7,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,60,60,0,1
Style: CMid,Archivo Black,64,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,60,60,0,1
Style: CSm,Inter SemiBold,40,&H00CCCCCC,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,60,60,0,1
Style: CPill,Archivo Black,50,&H000A0A0A,&H00FFFFFF,&H001FFFD7,&H001FFFD7,0,0,0,0,100,100,0,0,3,14,0,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
L=lambda s,e,st,t,ly=0: f"Dialogue: {ly},{ts(s)},{ts(e)},{st},,0,0,0,,{t}\n"
ass=H
ass+=L(0,CARD,'Kicker','MÚSICA DEL RECUERDO')+L(0,CARD,'Title','SÁBADO DE GLORIAS')
ass+=L(0,CARD,'Low1','CHARLY MORENO · SÁBADO DE GLORIAS')+L(0,CARD,'Low2','Sábados de 14 a 18 h · RUIDO TV y LV7 Radio Tucumán')
ass+=L(0.15,4.8,'Hook','{\\pos(540,1240)\\fad(150,200)}¿QUÉ HACÉS EL SÁBADO\\NA LAS 2 DE LA TARDE?',1)
for s,e,t in ev: ass+=L(s,e,'Sub',t.upper())
c=CARD; f='\\fad(350,0)'
ass+=L(c,TOTAL,'C',f'{{\\pos(540,520){f}}}TE ESPERAMOS EL PRÓXIMO SÁBADO')
ass+=L(c+0.15,TOTAL,'CBig',f'{{\\pos(540,700){f}}}SÁBADO\\NDE GLORIAS')
ass+=L(c+0.3,TOTAL,'CSm',f'{{\\pos(540,880){f}}}Música del recuerdo con Charly Moreno')
ass+=L(c+0.5,TOTAL,'CPill',f'{{\\pos(540,1010){f}}}SÁBADOS DE 14 A 18 H')
ass+=L(c+0.7,TOTAL,'C',f'{{\\pos(540,1140){f}}}RADIO')
ass+=L(c+0.7,TOTAL,'CMid',f'{{\\pos(540,1215){f}}}LV7 RADIO TUCUMÁN')
ass+=L(c+0.7,TOTAL,'CSm',f'{{\\pos(540,1285){f}}}FM 102.7 · AM 930')
ass+=L(c+0.9,TOTAL,'C',f'{{\\pos(540,1400){f}}}EN VIVO POR KICK')
ass+=L(c+0.9,TOTAL,'CMid',f'{{\\pos(540,1475){f}}}RadioTV_ok')
open(f'{D}/subs_s2.ass','w').write(ass)
fc=[];parts=[];k=0;n=len(CLIPS)
for i,(a,b) in enumerate(CLIPS):
    cuts=[a]+[t for t in RAW[i][2] if a<t<b]+[b]
    for j in range(len(cuts)-1):
        fc.append(f"[0:v]trim={cuts[j]}:{cuts[j+1]},setpts=PTS-STARTPTS,{CROPS[k%2]},scale=2160:1336,zoompan=z='1+0.00025*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x668:fps=30,setsar=1[p{k}]")
        parts.append(f"[p{k}]"); k+=1
    sa,eb=TAILS[i]; fi=2*(a-sa)+0.04; fo=2*(eb-b)+0.04; dl=max(starts[i]-(a-sa),0)
    if i==n-1: fo=1.5
    fc.append(f"[0:a]atrim={sa}:{eb},asetpts=PTS-STARTPTS,afade=t=in:d={fi:.3f}:curve=qsin,afade=t=out:st={(eb-sa)-fo:.3f}:d={fo:.3f}:curve=qsin,adelay={int(dl*1000)}:all=1[a{i}]")
fc.append(''.join(parts)+f"concat=n={k}:v=1:a=0,split=2[cvA][cvB]")
fc.append(f"[cvA]fade=t=out:st={CARD-0.4:.3f}:d=0.4[cv]")
# fondo: la misma imagen del estudio, desenfocada y oscurecida, con un leve tinte de la marca
fc.append(f"[cvB]scale=-2:1920,crop=1080:1920,boxblur=40:2,eq=brightness=-0.18:saturation=1.25,drawbox=x=0:y=0:w=1080:h=1920:c=0x0A0A0A@0.45:t=fill,"
          f"drawbox=x=0:y=0:w=1080:h=1920:c=0xD7FF1F@0.06:t=fill,drawbox=x=0:y=1500:w=1080:h=420:c=0xFF3B8B@0.07:t=fill,vignette=PI/4[bgv]")
fc.append(''.join(f"[a{i}]" for i in range(n))+f"amix=inputs={n}:normalize=0:dropout_transition=0,atrim=0:{TOTAL:.3f},highpass=f=80,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]")
fc.append("[1:v]scale=300:-1[logo]")
fc.append("[bgv][cv]overlay=0:620:eof_action=pass[b0]")
fc.append(f"[b0]drawbox=x=0:y=614:w=1080:h=6:c=0xD7FF1F:t=fill:enable='lt(t,{CARD:.2f})',drawbox=x=0:y=1288:w=1080:h=6:c=0xD7FF1F:t=fill:enable='lt(t,{CARD:.2f})',"
          f"drawbox=x=90:y=440:w=900:h=1170:c=0x0A0A0A@0.55:t=fill:enable='gte(t,{CARD:.2f})',drawbox=x=90:y=440:w=900:h=1170:c=0xD7FF1F@0.9:t=4:enable='gte(t,{CARD:.2f})'[b2]")
fc.append("[b2][logo]overlay=(W-w)/2:150[b3]")
fc.append(f"[b3]ass={D}/subs_s2.ass:fontsdir={REPO}/assets/fuentes,fade=t=in:st=0:d=0.3,fade=t=out:st={TOTAL-0.6:.3f}:d=0.6[vout]")
cmd=['ffmpeg','-v','error','-y','-i',f'{D}/saludo.mp4','-loop','1','-i',f'{REPO}/marca/02-logos/v1/logo-principal-transparente-para-fondo-oscuro.png',
     '-filter_complex',';'.join(fc),'-map','[vout]','-map','[aout]','-t',f'{TOTAL:.3f}',
     '-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT]
subprocess.run(cmd,check=True)
print('clips',CLIPS,'total',round(TOTAL,1),'card',round(CARD,1))
for s,e,t in ev: print(f'{s:6.2f}-{e:6.2f} {t}')
