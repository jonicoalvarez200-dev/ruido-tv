import subprocess, json
SRC='../dl/sombra.mp4'
keep=[(162.72,165.38),(166.08,171.12),(171.55,172.73),(173.06,174.04),(174.38,178.07),(178.88,182.10),(182.85,184.00),(184.55,186.72),(190.28,194.06),(194.65,199.25)]
wide=(290,80,570,403); tight=(335,92,500,354)
parts=[]
for i,(a,b) in enumerate(keep):
    x,y,w,h=tight if i%2 else wide
    d=b-a
    out=f'seg{i}.mp4'; parts.append(out)
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-i',SRC,'-t',f'{d:.3f}',
      '-vf',f'crop={w}:{h}:{x}:{y},scale=1000:708:flags=lanczos,setsar=1,fps=30',
      '-af',f'afade=t=in:d=0.02,afade=t=out:st={d-0.03:.3f}:d=0.03,aresample=48000',
      '-c:v','libx264','-crf','14','-preset','fast','-c:a','pcm_s16le','-f','mov',out.replace('.mp4','.mov')],check=True)
open('list.txt','w').write(''.join(f"file '{p.replace('.mp4','.mov')}'\n" for p in parts))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','list.txt','-c','copy','cam.mov'],check=True)
json.dump(keep,open('keep.json','w'))
