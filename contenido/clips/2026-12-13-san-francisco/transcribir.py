import sys, json
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8")
for f in ["sf1","sf2"]:
    import numpy as np, subprocess
    a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f+".wav","-f","s16le","-"],capture_output=True).stdout,np.int16).astype(np.float32)/32768
    segs,_ = m.transcribe(a, language="es", word_timestamps=True, vad_filter=False)
    out=[]
    for s in segs:
        out.append({"s":s.start,"e":s.end,"t":s.text,"w":[(w.start,w.end,w.word) for w in s.words]})
        print(f"{f} [{s.start:6.1f}-{s.end:6.1f}] {s.text}", flush=True)
    json.dump(out, open(f+".json","w"), ensure_ascii=False)
