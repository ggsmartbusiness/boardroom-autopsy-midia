# Boardroom Autopsy · mixagem: narração + trilha sintetizada (pad grave + pulso) + efeitos; saída ~-14 LUFS
# uso: python3 mix.py timing.json audio_dir out.wav
import sys, json, subprocess, wave, numpy as np
TM = json.load(open(sys.argv[1])); AU = sys.argv[2]; OUT = sys.argv[3]
SR = 48000; T = TM["TOTAL"]; N = int(T * SR); rng = np.random.default_rng(7)
def load(p):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).copy()
narr = np.zeros(N, np.float32)
for b in TM["ORDER"]:
    x = load(f"{AU}/{b}.wav"); i = int(TM["START"][b] * SR); x = x[:max(0, N - i)]; narr[i:i + len(x)] += x
# trilha: acordes graves que mudam a cada 8 s (Am - F - C - G em tom escuro) + pulso de "batimento" leve
t = np.arange(N) / SR; bed = np.zeros(N, np.float32)
CH = [[110.0, 130.81, 164.81], [87.31, 110.0, 130.81], [98.0, 130.81, 164.81], [98.0, 123.47, 146.83]]
seg = 8.0
for k in range(int(T / seg) + 1):
    a, e = int(k * seg * SR), min(N, int((k + 1) * seg * SR + SR))
    if a >= N: break
    tt = t[a:e] - k * seg; env = np.minimum(1, tt / 1.5) * np.minimum(1, np.maximum(0, (seg + 1 - tt)) / 1.5)
    for f in CH[k % 4]:
        for h, g in ((1, 1), (2, .35), (0.5, .5)):
            bed[a:e] += (np.sin(2 * np.pi * f * h * tt + k) * g * env * .018).astype(np.float32)
beat = np.zeros(N, np.float32); bl = int(.12 * SR); bt = np.arange(bl) / SR
thud = (np.sin(2 * np.pi * 55 * bt) * np.exp(-bt * 30) * .05).astype(np.float32)
p = 1.0
while p < T - 1:
    for off in (0, .28):
        i = int((p + off) * SR); x = thud[:max(0, N - i)]; beat[i:i + len(x)] += x * (1 if off == 0 else .6)
    p += 1.6
bed += beat
fi = int(1.5 * SR); bed[:fi] *= np.linspace(0, 1, fi); fo = int(3 * SR); bed[-fo:] *= np.linspace(1, 0, fo)
# abaixa a trilha quando há voz (ducking simples)
env = np.abs(narr).astype(np.float64); w = int(.3 * SR); cs = np.concatenate([[0], np.cumsum(env)]); idx = np.clip(np.arange(N) + w // 2, 0, N); idx0 = np.clip(np.arange(N) - w // 2, 0, N); env = (cs[idx] - cs[idx0]) / w; duck = 1 - .45 * np.clip(env / .05, 0, 1)
bed *= duck.astype(np.float32)
def lp(x, a):
    y = np.empty_like(x); acc = 0.0
    for k in range(len(x)): acc += a * (x[k] - acc); y[k] = acc
    return y
def swish():
    n = int(.35 * SR); tt = np.linspace(0, 1, n); w = rng.standard_normal(n).astype(np.float32); w = w - lp(w, .08); return (w * np.sin(np.pi * tt) ** 2 * .025).astype(np.float32)
def pop():
    n = int(.09 * SR); tt = np.arange(n) / SR; f = 700 * np.exp(-tt * 18); return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 45) * .035).astype(np.float32)
def whoosh():
    n = int(.34 * SR); tt = np.linspace(0, 1, n); w = rng.standard_normal(n).astype(np.float32); y = np.zeros(n, np.float32); acc = 0.0
    for k in range(n): acc += (.02 + .25 * tt[k]) * (w[k] - acc); y[k] = acc
    return (y * np.sin(np.pi * tt) ** 3 * .08).astype(np.float32)
def thump():
    n = int(.25 * SR); tt = np.arange(n) / SR; f = 90 * np.exp(-tt * 9)
    return ((np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 16) + rng.standard_normal(n) * np.exp(-tt * 260) * .3) * .12).astype(np.float32)
def tick():
    out = np.zeros(int(1.0 * SR), np.float32)
    for q in range(10):
        i = int(q * .1 * SR); n = int(.01 * SR); out[i:i + n] += (rng.standard_normal(n) * np.exp(-np.arange(n) / 70) * .025).astype(np.float32)
    return out
def typ():
    out = np.zeros(int(.9 * SR), np.float32)
    for q in range(12):
        i = int((q * .07 + rng.random() * .02) * SR); n = int(.008 * SR); out[i:i + n] += (rng.standard_normal(n) * np.exp(-np.arange(n) / 50) * .02).astype(np.float32)
    return out
GEN = {"paper": swish, "pop": pop, "whoosh": whoosh, "thump": thump, "tick": tick, "type": typ}
sfx = np.zeros(N, np.float32); last = {}
for kind, t0 in TM["events"]:
    if kind not in GEN or t0 - last.get(kind, -9) < .5: continue
    last[kind] = t0; x = GEN[kind](); i = int(t0 * SR)
    if 0 <= i < N: x = x[:N - i]; sfx[i:i + len(x)] += x
mix = narr + bed + sfx; tmp = OUT + ".raw.wav"
with wave.open(tmp, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", tmp, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.89", "-ac", "2", "-ar", "48000", OUT], check=True)
import os; os.remove(tmp); print("mix ok", round(T, 1), "s", len(TM["events"]), "eventos")
