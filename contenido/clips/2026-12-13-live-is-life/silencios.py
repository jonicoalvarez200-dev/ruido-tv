import wave,numpy as np,sys
wf=wave.open('src/audio.wav');a=np.frombuffer(wf.readframes(wf.getnframes()),np.int16).astype(np.float32)/32768
hop=160;n=len(a)//hop
r=np.sqrt((a[:n*hop].reshape(n,hop)**2).mean(1));db=20*np.log10(r+1e-6)
print("pctl",np.percentile(db,[10,30,50,90]))
th=float(sys.argv[1]) if len(sys.argv)>1 else -40
sil=db<th
# list silences > 0.25s
i=0
while i<n:
  if sil[i]:
    j=i
    while j<n and sil[j]: j+=1
    if (j-i)*0.01>=0.25: print(f"sil {i*0.01:.2f}-{j*0.01:.2f} ({(j-i)*0.01:.2f})")
    i=j
  else: i+=1
np.save('src/db.npy',db)
