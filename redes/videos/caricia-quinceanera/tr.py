from faster_whisper import WhisperModel
import json,sys
m=WhisperModel("small",device="cpu",compute_type="int8")
import numpy as np,wave
wf=wave.open(sys.argv[1]);a=np.frombuffer(wf.readframes(wf.getnframes()),np.int16).astype(np.float32)/32768
segs,info=m.transcribe(a,language="es",word_timestamps=True,vad_filter=True)
out=[]
for s in segs:
    print(f"[{s.start:6.2f}-{s.end:6.2f}] {s.text}",flush=True)
    out.append({"start":s.start,"end":s.end,"text":s.text,"words":[{"s":w.start,"e":w.end,"w":w.word} for w in s.words]})
json.dump(out,open("transcript.json","w"),ensure_ascii=False)
