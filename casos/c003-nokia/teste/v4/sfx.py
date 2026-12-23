# efeitos sonoros sintetizados (sem arquivos externos): whoosh nos cortes, obturador nas fotos, máquina de escrever nas legendas, impacto nos cartões
import numpy as np, wave, sys, os
sys.argv = ["x"]; import v4
SR = 48000; N = int((v4.TOTAL + 1) * SR); out = np.zeros(N)
rng = np.random.default_rng(3)
def lp(x, a):  # passa-baixa simples de um polo
    y = np.empty_like(x); s = 0.0
    for i, v in enumerate(x): s += a * (v - s); y[i] = s
    return y
def add(t, sig, g):
    i = int(t * SR); j = min(N, i + len(sig)); out[i:j] += sig[:j - i] * g
def whoosh(d=.38):
    n = int(d * SR); x = rng.standard_normal(n); env = np.sin(np.linspace(0, np.pi, n)) ** 2
    a = np.linspace(.02, .25, n); y = np.empty(n); s = 0.0
    for i in range(n): s += a[i] * (x[i] - s); y[i] = s
    return y * env
def click(d=.012, a=.6):
    n = int(d * SR); return lp(rng.standard_normal(n), a) * np.exp(-np.linspace(0, 8, n))
def shutter():
    return np.concatenate([click(.015, .5), np.zeros(int(.05 * SR)), click(.02, .35)])
def boom(d=1.0):
    n = int(d * SR); tt = np.arange(n) / SR; f = 70 * np.exp(-tt * 2) + 35
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 3.5)
W = whoosh()
for i, s in enumerate(v4.S):
    t0, kind, src, par, lab = s
    if i > 0: add(t0 - .2, W, .22)
    if kind in ("photo", "portrait") and (i == 0 or v4.S[i - 1][2] != src): add(t0, shutter(), .16)
    if kind == "card" and src in ("share", "gorba"): add(t0, boom(), .5)
    if lab:
        n = len(lab[0]); T = v4.TYPE_T(lab[0])
        for k in range(n):
            if lab[0][k] != " ": add(t0 + .3 + T * k / n, click(.01, .7), .1 + .04 * rng.random())
out = out / max(1e-9, np.abs(out).max()) * .5
with wave.open("audio/sfx.wav", "wb") as f:
    f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((out * 32767).astype(np.int16).tobytes())
print("sfx ok", round(N / SR, 1))
