import json, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("medium", device="cpu", compute_type="int8")
a=np.frombuffer(open('src/a.wav','rb').read()[44:],dtype='int16').astype('float32')/32768
cuts=[0,2.1667,42.9]
out=[]
for s,e in zip(cuts,cuts[1:]):
    segs,_=m.transcribe(a[int(s*16000):int(e*16000)],language="es",word_timestamps=True,initial_prompt="Charly Moreno, Sábado de Glorias, LV7 Radio Tucumán, RUIDO TV.")
    ws=[[round(s+w.start,2),round(s+w.end,2),w.word.strip(),round(w.probability,2)] for g in segs for w in g.words]
    out+=ws
for w in out: print(w)
json.dump(out,open('words_con_probabilidad.json','w'),ensure_ascii=False)
