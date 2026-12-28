"""python scripts/asr_ro.py lines.json dir_audio out.json : transcriere în română cu timpi pe cuvinte (faster-whisper)"""
import sys,json
from faster_whisper import WhisperModel
L=json.load(open(sys.argv[1]));out={}
m=WhisperModel(sys.argv[4] if len(sys.argv)>4 else "large-v3",device="cpu",compute_type="int8")
for l in L:
    s,_=m.transcribe(f"{sys.argv[2]}/{l['id']}.mp3",language="ro",word_timestamps=True,beam_size=5,condition_on_previous_text=False)
    w=[[x.word.strip(),round(x.start,2),round(x.end,2),round(x.probability,2)] for g in s for x in g.words]
    out[l["id"]]={"text":l["text"],"asr":" ".join(x[0] for x in w),"words":w};print(l["id"],"|",l["text"],"|",out[l["id"]]["asr"],flush=True)
json.dump(out,open(sys.argv[3],"w"),ensure_ascii=False,indent=0)
