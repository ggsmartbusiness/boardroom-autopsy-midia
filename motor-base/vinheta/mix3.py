# mix: narração (blocos no START) + fogueira em loop baixa + efeitos de papel/marcador/pop sintetizados; saída ~-14 LUFS
# uso: python3 mix3.py timing.json audio_dir out.wav
import sys, json, subprocess, numpy as np, wave
TM = json.load(open(sys.argv[1])); AU = sys.argv[2]; OUT = sys.argv[3]
T = TM["TOTAL"]; SR = 48000; N = int(T * SR); rng = np.random.default_rng(7)
def load(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()
narr = np.zeros(N, np.float32)
for b in TM["ORDER"]:
    x = load(f"{AU}/{b}.wav"); i = int(TM["START"][b] * SR); x = x[:max(0, N - i)]; narr[i:i + len(x)] += x
# fogueira em loop com crossfade de 3 s
F = load("/mnt/project-files/biblia-em-mapas/audio/fogueira-floresta.mp3"); cf = 3 * SR
fire = np.zeros(N + len(F), np.float32); pos = 0; ramp = np.linspace(0, 1, cf, dtype=np.float32)
while pos < N:
    seg = F.copy(); seg[:cf] *= ramp if pos else 1; seg[-cf:] *= ramp[::-1]
    fire[pos:pos + len(seg)] += seg; pos += len(F) - cf
fire = fire[:N] * 0.6
fi = int(1.0 * SR); fire[:fi] *= np.linspace(0, 1, fi); fo = int(2.5 * SR); fire[-fo:] *= np.linspace(1, 0, fo)
# efeitos sintetizados
def lp(x, a):  # passa-baixa simples de 1 polo
    y = np.empty_like(x); acc = 0.0
    for k in range(len(x)): acc += a * (x[k] - acc); y[k] = acc
    return y
def swish():
    n = int(.38 * SR); t = np.linspace(0, 1, n); e = np.sin(np.pi * t) ** 2 * np.exp(-1.5 * t)
    w = rng.standard_normal(n).astype(np.float32); w = w - lp(w, .08)  # agudo de papel
    return (w * e * .03).astype(np.float32)
def marker():
    n = int(.42 * SR); t = np.arange(n) / SR; e = (0.6 + 0.4 * np.sin(2 * np.pi * 9 * t) ** 2) * np.minimum(1, t / .03) * np.minimum(1, (t[-1] - t) / .08)
    w = rng.standard_normal(n).astype(np.float32); w = lp(w, .35) - lp(w, .05)
    return (w * e * .025).astype(np.float32)
def pop():
    n = int(.09 * SR); t = np.arange(n) / SR; f = 520 * np.exp(-t * 18)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 45) * .04).astype(np.float32)
def whoosh():
    n = int(.34 * SR); t = np.linspace(0, 1, n); e = np.sin(np.pi * t) ** 3
    w = rng.standard_normal(n).astype(np.float32); y = np.zeros(n, np.float32); acc = 0.0
    for k in range(n):
        a = .02 + .25 * t[k]; acc += a * (w[k] - acc); y[k] = acc
    return (y * e * .09).astype(np.float32)
def thump():
    n = int(.22 * SR); t = np.arange(n) / SR; f = 95 * np.exp(-t * 9)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 18)
    click = rng.standard_normal(n) * np.exp(-t * 260) * .3
    return ((body + click) * .11).astype(np.float32)
def tick():
    out = np.zeros(int(1.0 * SR), np.float32)
    for q in range(9):
        i = int(q * .11 * SR); n = int(.012 * SR); out[i:i + n] += (rng.standard_normal(n) * np.exp(-np.arange(n) / 80) * .03).astype(np.float32)
    return out
GEN = {"paper": swish, "marker": marker, "pop": pop, "whoosh": whoosh, "thump": thump, "tick": tick}
sfx = np.zeros(N, np.float32); last = {}
for kind, t0 in TM["events"]:
    if t0 - last.get(kind, -9) < (.6 if kind != "paper" else .3): continue
    last[kind] = t0; x = GEN[kind](); i = int(t0 * SR)
    if 0 <= i < N: x = x[:N - i]; sfx[i:i + len(x)] += x
mix = narr + fire + sfx
tmp = OUT + ".raw.wav"
with wave.open(tmp, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", tmp, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.89", "-ac", "2", "-ar", "48000", OUT], check=True)
import os; os.remove(tmp); print("mix ok", round(T, 1), "s", len(TM["events"]), "eventos")
