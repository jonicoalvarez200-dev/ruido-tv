# Anima la caricatura con el volumen de la voz. uso: animar.py audio.wav inicio dur carpeta_png salida_dir
import sys,wave,numpy as np,os,random
from PIL import Image
wav,t0,dur,src,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4],sys.argv[5]
FPS=30; os.makedirs(out,exist_ok=True)
w=wave.open(wav);sr=w.getframerate();a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)
a=a[int(t0*sr):int((t0+dur)*sr)]
# banda de voz aproximada: diferencia para bajar graves de la música
v=np.diff(a,prepend=0); hop=sr//FPS
env=np.array([np.sqrt((v[i:i+hop]**2).mean()) for i in range(0,len(v)-hop+1,hop)])
env=np.convolve(env,np.ones(2)/2,'same'); lo,hi=np.percentile(env,35),np.percentile(env,85)
img={k:Image.open(f'{src}/charly_{k}.png').convert('RGBA') for k in [f'{m}_{e}' for m in('closed','mid','open') for e in('open','blink')]}
random.seed(1); blink=set()
t=random.randint(60,120)
while t<len(env): blink.update({t,t+1,t+2}); t+=random.randint(90,160)
prev='closed'
for i,e in enumerate(env):
  m='open' if e>hi else 'mid' if e>lo else 'closed'
  if m=='closed' and prev=='open': m='mid'
  prev=m
  fr=img[f"{m}_{'blink' if i in blink else 'open'}"]
  dy=int(6*np.sin(i/9)); canvas=Image.new('RGBA',(1080,1120),(0,0,0,0)); canvas.alpha_composite(fr,(0,10+dy))
  canvas.save(f'{out}/f{i:05d}.png')
print(len(env),'cuadros')
