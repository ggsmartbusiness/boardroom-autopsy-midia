# iguala a voz entre os trechos: tom (pitch), velocidade e volume, com base na mediana dos blocos
# uso: python3 norm3.py b01 b02 ...   (originais ficam em audio/orig/; tempos das palavras são reescalados)
import sys, os, json, shutil, subprocess, numpy as np, librosa
AU = "audio"; os.makedirs(AU + "/orig", exist_ok=True)
TARGET_LUFS = -20.0
import os as _o
TARGET_RATE = float(_o.environ.get("RATE", "2.68"))
def stats(p, wj):
    y, sr = librosa.load(p, sr=16000); f0, _, _ = librosa.pyin(y, fmin=60, fmax=300, sr=sr, frame_length=1024)
    w = json.load(open(wj)); return float(np.nanmedian(f0)), len(w) / (w[-1][2] - w[0][1])
ST = {}
for b in sys.argv[1:]:
    o = f"{AU}/orig/{b}.wav"; ow = f"{AU}/orig/{b}.words.json"
    if not os.path.exists(o): shutil.copy(f"{AU}/{b}.wav", o); shutil.copy(f"{AU}/{b}.words.json", ow)
    ST[b] = stats(o, ow)
TARGET_F0 = float(np.median([v[0] for v in ST.values()]))
print("alvo tom %.0f Hz, vel %.2f p/s" % (TARGET_F0, TARGET_RATE))
for b in sys.argv[1:]:
    o = f"{AU}/orig/{b}.wav"; ow = f"{AU}/orig/{b}.words.json"
    if not os.path.exists(o): shutil.copy(f"{AU}/{b}.wav", o); shutil.copy(f"{AU}/{b}.words.json", ow)
    f0, rate = ST[b]
    if os.environ.get("NOTEMPO"): rate = TARGET_RATE
    if len(ST) == 1: f0 = TARGET_F0
    pitch = min(max(TARGET_F0 / f0, 0.95), 1.05); tempo = min(max(TARGET_RATE / rate, float(os.environ.get("TMIN", ".95"))), float(os.environ.get("TMAX", "1.05")))
    tmp = f"/tmp/{b}_n.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", o, "-af", f"rubberband=tempo={tempo:.4f}:pitch={pitch:.4f}:formant=preserved:pitchq=quality", tmp], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", tmp, "-af", f"loudnorm=I={TARGET_LUFS}:TP=-2:LRA=9", "-ar", "24000", f"{AU}/{b}.wav"], check=True)
    w = json.load(open(ow)); json.dump([[x, round(a / tempo, 3), round(e / tempo, 3)] for x, a, e in w], open(f"{AU}/{b}.words.json", "w"), ensure_ascii=False)
    print(b, f"tom {f0:.0f}->x{pitch:.3f}", f"vel {rate:.2f}->x{tempo:.3f}", flush=True)
