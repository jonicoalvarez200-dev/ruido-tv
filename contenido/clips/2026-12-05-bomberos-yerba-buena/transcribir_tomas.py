import json, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("medium", device="cpu", compute_type="int8")
a=np.frombuffer(open('src/a.wav','rb').read()[44:],dtype='int16').astype('float32')/32768
cuts=[0,3.0667,5.1667,7.8667,11.4667,16.2,20.4,25.4333,28.3,30.2333,32.5667,34.6]
out=[]
for s,e in zip(cuts,cuts[1:]):
    segs,_=m.transcribe(a[int(s*16000):int(e*16000)],language="es",word_timestamps=True)
    ws=[[round(s+w.start,2),round(s+w.end,2),w.word.strip()] for g in segs for w in g.words]
    print(s, ' '.join(f'{x[0]}:{x[2]}' for x in ws)); out+=ws
json.dump(out,open('words_shots.json','w'),ensure_ascii=False)
