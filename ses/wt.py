import sys,subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8')
for f in sys.argv[1:]:
    a=np.frombuffer(subprocess.check_output(["ffmpeg","-v","0","-i",f,"-ac","1","-ar","16000","-f","f32le","-"]),np.float32)
    segs,_=m.transcribe(a,language='ar',word_timestamps=('-w' in f or True),beam_size=5)
    ws=[w for s in segs for w in s.words]
    print("==",f.split('/')[-1]," ".join(f"{w.word.strip()}@{w.start:.1f}" for w in ws))
