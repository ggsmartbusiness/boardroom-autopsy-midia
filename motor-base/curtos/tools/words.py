# words.py dir : transcreve audio/s01.wav com Whisper e grava audio/s01.words.json
import sys, json, subprocess, numpy as np
from faster_whisper import WhisperModel
d = sys.argv[1]; p = f"{d}/audio/s01.wav"
raw = subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout
M = WhisperModel("small", device="cpu", compute_type="int8")
segs,_ = M.transcribe(np.frombuffer(raw,np.float32), language="pt", word_timestamps=True, beam_size=5)
ws = [[w.word.strip(), round(w.start,3), round(w.end,3)] for s in segs for w in s.words]
json.dump(ws, open(f"{d}/audio/s01.words.json","w"), ensure_ascii=False)
print(len(ws), ws[-1]); print(" ".join(f"{w}@{a:.1f}" for w,a,e in ws))
