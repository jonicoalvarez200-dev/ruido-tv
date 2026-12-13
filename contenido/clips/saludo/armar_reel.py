import json,subprocess,re
D='/tmp/claude-0/s/354127616315/scratchpad/sal'
REPO='/home/user/ruido-tv'
OUT=f'{D}/saludo-reel-v3.mp4'
G='/tmp/claude-0/s/354127616315/scratchpad/g'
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
        ev.append([max(chunk[0][0],a)-a+off,min(chunk[-1][1],b)-a+off,' '.join(c[2].strip() for c in chunk),[(max(c[0],a)-a+off,min(c[1],b)-a+off) for c in chunk]]); chunk.clear()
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
    if not ev[i][2]: ev[i][0]=ev[i-1][0]; ev[i][2]=ev[i-1][2]; ev[i][3]=ev[i-1][3]+ev[i][3]; ev[i-1][2]=''
ev=[e for e in ev if e[2] and e[0]<CARD-0.3]
ev[-1][1]=min(ev[-1][1],CARD)
ev[0][2]=ev[0][2][0].upper()+ev[0][2][1:]
for i,e in enumerate(ev):
    if i and ev[i-1][2].rstrip()[-1] in '.?!': e[2]=e[2][0].upper()+e[2][1:]
    if e[2].endswith(','): e[2]=e[2][:-1]
for i in range(len(ev)-1):
    if ev[i+1][0]-ev[i][1]<0.7: ev[i][1]=ev[i+1][0]
from PIL import ImageFont
FS=84; PF=ImageFont.truetype(f'{REPO}/assets/fuentes/ArchivoBlack-Regular.ttf',FS*0.741); SP=PF.getlength(' ')
H="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: W,Archivo Black,84,&H000A0A0A,&H000A0A0A,&H000A0A0A,&H000A0A0A,0,0,0,0,100,100,0,0,1,0,0,5,0,0,0,1
Style: WH,Archivo Black,84,&H001FFFD7,&H001FFFD7,&H000A0A0A,&H000A0A0A,0,0,0,0,100,100,0,0,3,12,0,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
L=lambda s,e,st,t,ly=0: f"Dialogue: {ly},{ts(s)},{ts(e)},{st},,0,0,0,,{t}\n"
ass=H
def layout(words):
    ws=[PF.getlength(w) for w in words]; lines=[[]]; cur=0
    for i,w in enumerate(ws):
        if lines[-1] and cur+SP+w>960: lines.append([]); cur=0
        cur=cur+(SP if lines[-1] else 0)+w; lines[-1].append(i)
    pos=[None]*len(words); y0=1300 if len(lines)==1 else 1255
    for li,ln in enumerate(lines):
        tot=sum(ws[i] for i in ln)+SP*(len(ln)-1); x=540-tot/2
        for i in ln: pos[i]=(x+ws[i]/2,y0+li*100); x+=ws[i]+SP
    return pos
for s0,e0,t,wt in ev:
    words=[w if 'radiotv_ok' in w.lower() else w.upper() for w in t.replace('RadioTV_ok.','RadioTV_ok').split(' ')]
    if len(words)!=len(wt):  # el texto cambió con las correcciones: repartir el tiempo parejo
        dd=(e0-s0)/len(words); wt=[(s0+i*dd,s0+(i+1)*dd) for i in range(len(words))]
    pos=layout(words)
    for i,w in enumerate(words):
        ass+=L(s0,e0,'W',f'{{\\pos({pos[i][0]:.0f},{pos[i][1]})}}{w}')
        hs=max(wt[i][0],s0); he=wt[i+1][0] if i+1<len(words) else e0
        if he>hs: ass+=L(hs,he,'WH',f'{{\\pos({pos[i][0]:.0f},{pos[i][1]})}}{w}',1)
open(f'{D}/subs_s3.ass','w').write(ass)
UW=int(open(f'{G}/unit.txt').read())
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
fc[-1]=fc[-1].replace(",split=2[cvA][cvB]","[cv]")
fc.append(''.join(f"[a{i}]" for i in range(n))+f"amix=inputs={n}:normalize=0:dropout_transition=0,atrim=0:{TOTAL:.3f},highpass=f=80,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]")
TMP=f'{D}/tmp_cortes.mp4'
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{D}/saludo.mp4','-filter_complex',';'.join(fc),'-map','[cv]','-map','[aout]','-t',f'{TOTAL:.3f}',
     '-c:v','libx264','-preset','fast','-crf','14','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k',TMP],check=True)
g=[]
g.append("[0:v]scale=1000:618,setsar=1[cam0]")
g.append("[2:v]format=gray[msk]")
g.append(f"[cam0][msk]alphamerge,fade=t=out:st={CARD-0.4:.3f}:d=0.4:alpha=1[cam]")
g.append(f"[1:v]crop=1080:1920:x='mod(t*30,{UW})':y=0,setsar=1[bgv]")
EQF=f'{D}/tmp_eq.mp4'
subprocess.run(['ffmpeg','-v','error','-y','-i',TMP,'-filter_complex',"[0:a]showfreqs=s=1080x300:mode=bar:ascale=log:fscale=log:win_size=128:averaging=2:colors=white,fps=30,format=gray,scale=36:300:flags=area,crop=36:170:0:0,scale=36:300:flags=bilinear,scale=1080:300:flags=neighbor,geq=lum='if(lt(mod(X\\,30)\\,20)\\,if(gt(lum(X\\,Y)\\,40)\\,255\\,0)\\,0)'[eqm]",'-map','[eqm]','-t',f'{TOTAL:.3f}','-c:v','libx264','-crf','16','-pix_fmt','yuv420p',EQF],check=True)
g.append("[5:v]format=gray[eqm]")
g.append(f"color=c=0x0A0A0A:s=1080x300:r=30:d={TOTAL:.3f}[eqc]")
g.append("[eqc][eqm]alphamerge[eq]")
g.append(f"[3:v]format=rgba,fade=t=out:st={CARD-0.4:.3f}:d=0.4:alpha=1[fija]")
g.append(f"[4:v]format=rgba,fade=t=in:st={CARD:.3f}:d=0.5:alpha=1[placa]")
g.append("[bgv][fija]overlay=0:0[b0]")
g.append("[b0][cam]overlay=40:600:eof_action=pass[b1]")
g.append("[b1][placa]overlay=0:0[b2]")
g.append("[b2][eq]overlay=0:1620[b3]")
g.append(f"[b3]ass={D}/subs_s3.ass:fontsdir={REPO}/assets/fuentes,fade=t=in:st=0:d=0.3,fade=t=out:st={TOTAL-0.6:.3f}:d=0.6[vout]")
LP=['-loop','1','-framerate','30','-i']
cmd=['ffmpeg','-v','error','-y','-i',TMP]+LP+[f'{G}/fondo.png']+LP+[f'{G}/mascara.png']+LP+[f'{G}/fija.png']+LP+[f'{G}/placa.png']+['-i',EQF,
     '-filter_complex',';'.join(g),'-map','[vout]','-map','0:a','-t',f'{TOTAL:.3f}',
     '-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',OUT]
subprocess.run(cmd,check=True)
print('clips',CLIPS,'total',round(TOTAL,1),'card',round(CARD,1))
for s,e,t,_ in ev: print(f'{s:6.2f}-{e:6.2f} {t}')
