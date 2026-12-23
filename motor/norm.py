# Boardroom Autopsy · iguala o ritmo da narração (palavras por minuto) e o volume; originais ficam em audio/orig/
# uso: RATE=160 python3 norm.py b1 b2 ...
import sys, os, json, shutil, subprocess
AU = "audio"; os.makedirs(AU + "/orig", exist_ok=True); RATE = float(os.environ.get("RATE", "160"))
for b in sys.argv[1:]:
    o, ow = f"{AU}/orig/{b}.wav", f"{AU}/orig/{b}.words.json"
    if not os.path.exists(o): shutil.copy(f"{AU}/{b}.wav", o); shutil.copy(f"{AU}/{b}.words.json", ow)
    w = json.load(open(ow)); rate = len(w) / (w[-1][2] - w[0][1]) * 60
    tempo = min(max(RATE / rate, .84), float(os.environ.get("TMAX", "1.03")))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", o, "-af", f"rubberband=tempo={tempo:.4f}:formant=preserved:pitchq=quality,loudnorm=I=-20:TP=-2:LRA=9", "-ar", "24000", f"{AU}/{b}.wav"], check=True)
    json.dump([[x, round(a / tempo, 3), round(e / tempo, 3)] for x, a, e in w], open(f"{AU}/{b}.words.json", "w"))
    print(b, f"{rate:.0f} ppm -> x{tempo:.3f}", flush=True)
