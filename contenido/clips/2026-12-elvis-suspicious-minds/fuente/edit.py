import re, subprocess, sys
SRC='../elvis/elvis2.mp4'
AUDIO = sys.argv[1] if len(sys.argv)>1 else SRC
OUT = sys.argv[2] if len(sys.argv)>2 else 'elvis-suspicious-minds-v1.mp4'
SEG=[(94.60,112.00),(113.05,119.30),(122.60,133.90),(139.35,143.80),(151.55,163.75),
     (168.50,173.80),(174.55,179.30),(197.05,207.20),(238.80,244.20)]
import os
OUTRO=float(os.environ.get('OUTRO','3.5'))
# palabras con tiempos
words=[]
for line in open('../elvis/words2.txt'):
    for tok in line.split():
        w,t=tok.rsplit('@',1); words.append([w,float(t)])
fix={'seglos,':'celos,','Spice':None,"Joe's":None,'spice':None}
# armar lista remapeada
out=[];off=0
for a,b in SEG:
    for w,t in words:
        if a<=t<b-0.05:
            if w in fix:
                if fix[w] is None: continue
                w=fix[w]
            if w=='Se' and 197<t<198: w='SUSPICIOUS'
            out.append([w,t-a+off])
    off+=b-a
total=off
def ts(x):
    h=int(x//3600);m=int(x%3600//60);s=x%60
    return f"{h}:{m:02d}:{s:05.2f}"
# agrupar en bloques de hasta 3 palabras, cortando en puntuación
chunks=[];cur=[]
for i,(w,t) in enumerate(out):
    cur.append(i)
    if len(cur)>=3 or re.search(r'[.,?!]$',w) or (i+1<len(out) and out[i+1][1]-t>0.9 and w!='SUSPICIOUS'):
        chunks.append(cur);cur=[]
if cur: chunks.append(cur)
ev=[]
for ci,ch in enumerate(chunks):
    end_chunk = out[chunks[ci+1][0]][1] if ci+1<len(chunks) else total
    end_chunk=min(end_chunk, out[ch[-1]][1]+1.2)
    for k,i in enumerate(ch):
        st=out[i][1]
        en=out[ch[k+1]][1] if k+1<len(ch) else end_chunk
        txt=' '.join(('{\\c&H1FFFD7&}'+re.sub(r'[,.]$','',out[j][0]).upper()+'{\\c&HFFFFFF&}') if j==i else re.sub(r'[,.]$','',out[j][0]).upper() for j in ch)
        txt=txt.replace('¿','').replace('?','?')
        ev.append(f"Dialogue: 0,{ts(st)},{ts(en)},S,,0,0,0,,{{\\pos(540,1420)}}{txt}")
ass=f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: S,Archivo Black,66,&H00FFFFFF,&H00FFFFFF,&H000A0A0A,&H00000000,0,0,0,0,100,100,0,0,1,5,0,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""+"\n".join(ev)+"\n"
open('subs.ass','w').write(ass)
# filtro
fc=[];n=len(SEG)
for i,(a,b) in enumerate(SEG):
    z=1.0 if i%2==0 else 1.12
    W=int(1080*z);H=int(868*z)
    W+=W%2;H+=H%2
    fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,crop=500:402:265:81,scale={W}:{H}:flags=lanczos,crop=1080:868,setsar=1,fps=30[v{i}]")
    d=b-a
    fc.append(f"[1:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={d-0.04:.3f}:d=0.04[a{i}]")
fc.append(''.join(f"[v{i}][a{i}]" for i in range(n))+f"concat=n={n}:v=1:a=1[cv][ca]")
fc.append(f"color=c=0x0A0A0A:s=1080x1920:r=30:d={total:.3f}[bg]")
fc.append("[bg][cv]overlay=0:460:shortest=1[b1]")
fc.append("[b1][2:v]overlay=0:0,subtitles=subs.ass:fontsdir=/home/user/ruido-tv/assets/fuentes,format=yuv420p,fade=t=in:d=0.25[main]")
if OUTRO>0: fc.append(f"[3:v]scale=1080:1920,fps=30,format=yuv420p,trim=0:{OUTRO},setpts=PTS-STARTPTS,fade=t=in:d=0.3[ov]")
if OUTRO>0: fc.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{OUTRO}[sil]")
fc.append("[ca]aformat=sample_rates=48000:channel_layouts=stereo,loudnorm=I=-14:TP=-1.5:LRA=11[can]")
fc.append("[main][can][ov][sil]concat=n=2:v=1:a=1[V][A]" if OUTRO>0 else "[main]null[V];[can]anull[A]")
cmd=['ffmpeg','-v','error','-y','-i',SRC,'-i',AUDIO,'-i','overlay.png','-loop','1','-i','outro.png',
     '-filter_complex',';'.join(fc),'-map','[V]','-map','[A]','-c:v','libx264','-preset','medium','-crf','19',
     '-profile:v','high','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',OUT]
subprocess.run(cmd,check=True)
print('total',round(total+OUTRO,1),'s')
