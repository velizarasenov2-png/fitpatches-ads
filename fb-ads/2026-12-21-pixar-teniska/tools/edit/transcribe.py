import json,sys
from faster_whisper import WhisperModel
m=WhisperModel('medium',device='cpu',compute_type='int8')
import subprocess,numpy as np
raw=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout
audio=np.frombuffer(raw,dtype=np.float32)
segs,info=m.transcribe(audio,language='bg',word_timestamps=True,vad_filter=False,beam_size=5)
W=[]
for s in segs:
    for w in s.words: W.append({'w':w.word.strip(),'s':round(w.start,2),'e':round(w.end,2)})
json.dump(W,open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
print(len(W)); print(' '.join(x['w'] for x in W)[:3000])
