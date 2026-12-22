# Motor v2 · som: narração + trilha encaixada nos cortes (batida) + efeito próprio para cada transição + viradas.
# virada = instante marcado no storyboard: a trilha some por meio segundo, entra um impacto e ela volta mais forte.
import os, json, wave, subprocess, hashlib, numpy as np
from scipy.signal import butter, lfilter
from cenas import *
SR = 48000
def _pcm(p, ch=1): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, ch)
def _wav(p, x):
    with wave.open(p, "wb") as f: f.setnchannels(x.shape[1]); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
def faixa(nome): return nome if os.path.exists(nome) else f"{os.path.dirname(V2)}/musica/{nome}.mp3"
def batidas(p):
    c = f"/tmp/motor_v2/bat_{hashlib.md5(p.encode()).hexdigest()[:10]}.json"
    if not os.path.exists(c):
        import librosa
        y = _pcm(p)[:, 0][::2][:SR // 2 * 150]; _, b = librosa.beat.beat_track(y=y, sr=SR // 2, units="time"); os.makedirs("/tmp/motor_v2", exist_ok=True); json.dump([float(x) for x in b], open(c, "w"))
    return np.array(json.load(open(c)))
def encaixe(p, alvos, pesos, ate=40):
    """de onde começar a faixa para que mais cortes caiam na batida"""
    b = batidas(p); L = np.arange(0, ate, .02); k = lambda o: float(np.sum(pesos * np.exp(-(np.abs((alvos + o)[:, None] - b[None]).min(1) / .05) ** 2)))
    if not len(alvos) or not len(b): return 0.0, 0.0
    n = [k(o) for o in L]; i = int(np.argmax(n)); return float(L[i]), n[i] / float(np.sum(pesos))
def efeitos(C, vir):
    N = int((C.TOTAL + 1) * SR); out = np.zeros(N); r = np.random.default_rng(3)
    def add(t, x, g):
        i = int(t * SR); x = x[max(0, -i):]; i = max(0, i); j = min(N, i + len(x)); out[i:j] += x[:j - i] * g
    def ruido(d, lo, hi): n = int(d * SR); b, a = butter(2, [lo / (SR / 2), hi / (SR / 2)], "band"); x = lfilter(b, a, r.standard_normal(n)); return x / np.abs(x).max()
    env = lambda d, k: np.exp(-np.linspace(0, k, int(d * SR)))
    lin = lambda d: np.linspace(0, 1, int(d * SR))
    vento = lambda d=.42: (ruido(d, 250, 2200) * (1 - lin(d)) + ruido(d, 900, 7000) * lin(d)) * np.sin(np.pi * lin(d)) ** 2
    tt = np.arange(int(1.1 * SR)) / SR; grave = np.sin(2 * np.pi * np.cumsum(75 * np.exp(-tt * 5) + 38) / SR) * np.exp(-tt * 4); grave[:int(.03 * SR)] += ruido(.03, 200, 5000) * env(.03, 5) * .5
    subida = ruido(1.0, 400, 6000) * lin(1.0) ** 3; tique = ruido(.012, 1500, 9000) * env(.012, 6); obt = np.concatenate([ruido(.015, 800, 8000) * env(.015, 6), np.zeros(int(.05 * SR)), ruido(.02, 600, 6000) * env(.02, 6) * .7])
    add(0, grave, .55)   # a abertura já entra com impacto
    for i, c in enumerate(C.cenas):
        t, tr = c["t0"], c["transicao"]
        if i:
            if tr in ("deslizar", "cortina", "zoom"): add(t - .12, vento(), .32)
            elif tr == "flash": add(t, obt, .4); add(t, grave, .3)
            elif tr == "dissolver": add(t - .2, vento(.6), .12)
            elif c["tipo"] == "foto" and c.get("imagem") != C.cenas[i - 1].get("imagem"): add(t, obt, .16)
        if c.get("legenda"):
            txt = c["legenda"][0]
            for k in range(len(txt)): add(t + .25 + C.type_t(txt) * k / len(txt), tique, .13)
        if c.get("som") == "impacto": add(t, grave, .6)
        if c["tipo"] == "anima":
            d, m = c["dados"], c["modelo"]; it = d.get("itens") or ([d["a"], d["b"]] if m == "comparacao" else [])
            if m == "selo": add(t + d.get("t", .15) + .12, grave, .8)
            if m == "numero" and "valor" in d:
                for k in range(12): add(t + d.get("t", 0) + d.get("conta", .75) * (1 - (1 - k / 12) ** .5), tique, .2)
            if m == "linha": add(t + d.get("t", .2), subida[-int(min(1, d.get("conta", 1.5)) * SR):], .12)
            for k, x in enumerate(it): add(t + x.get("t", .15 + k * .45), vento(.25), .16); add(t + x.get("t", .15 + k * .45) + (.6 if m == "barras" else .1), grave[:int(.35 * SR)] * env(.35, 4), .28)
    for v in vir: add(v - 1.0, subida, .22); add(v, grave, .8)
    return np.clip(out, -1, 1)[:, None]
def mixa(C):
    N = int((C.TOTAL + 1) * SR); narr = np.zeros((N, 1), np.float32)
    for b in C.TL.ORDER: x = _pcm(f"{C.pasta}/audios/{b}.wav"); i = int(C.TL.START[b] * SR); x = x[:max(0, N - i)]; narr[i:i + len(x)] += x
    vir = [C.quando(v["em"], v.get("bloco", C.TL.ORDER[0])) if isinstance(v, dict) else C.quando(v, C.TL.ORDER[0]) for v in C.sb.get("viradas", [])]
    cortes = np.array([c["t0"] for c in C.cenas[1:]] + vir); pesos = np.array([1.0] * (len(C.cenas) - 1) + [3.0] * len(vir))
    mus = np.zeros((N, 2), np.float32); t = 0.0; k = 0; F = [faixa(f) for f in C.sb.get("trilha", ["investigations"])]; X = 3.0
    while t < C.TOTAL and F:
        p = F[k % len(F)]; x = _pcm(p, 2); fim = min(C.TOTAL, t + len(x) / SR - 45); sel = (cortes >= t) & (cortes < min(fim, t + 60))
        o, nota = encaixe(p, cortes[sel] - t, pesos[sel]); x = x[int(o * SR):].copy(); r = int(X * SR)
        if k: x[:r] *= np.linspace(0, 1, r)[:, None]
        if t + len(x) / SR < C.TOTAL: x[-r:] *= np.linspace(1, 0, r)[:, None]
        i = int(t * SR); x = x[:N - i]; mus[i:i + len(x)] += x; print(f"trilha {os.path.basename(p)} a partir de {o:.1f} s, encaixe com os cortes {nota:.0%}")
        t += len(x) / SR - X if len(x) < N - i else C.TOTAL; k += 1
    g = np.ones(N); T = np.arange(N) / SR
    for v in vir: g *= np.interp(T, [v - .5, v - .35, v - .02, v, v + 1.5, v + 3], [1, .08, .08, 1.35, 1.35, 1])
    g *= np.interp(T, [0, .15, C.TOTAL - 1.2, C.TOTAL], [.3, 1, 1, 0]); mus *= g[:, None].astype(np.float32)
    P = C.tmp; _wav(P + "/n.wav", narr); _wav(P + "/m.wav", mus); _wav(P + "/f.wav", efeitos(C, vir))
    fc = (f"[0]loudnorm=I=-16:TP=-1.5,aresample={SR},apad=whole_dur={C.TOTAL:.2f},asplit[v][sc];[1]volume=0.36[m];[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[md];"
          f"[2]volume=0.42[f];[v][md][f]amix=inputs=3:normalize=0:duration=first[a]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", P + "/n.wav", "-i", P + "/m.wav", "-i", P + "/f.wav", "-filter_complex", fc, "-map", "[a]", "-ac", "2", "-c:a", "pcm_f32le", P + "/pre.wav"], check=True)
    I = volume(P + "/pre.wav")[0]; out = f"{C.pasta}/audios/mix_{C.fmt}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", P + "/pre.wav", "-af", f"volume={-14 - I:.2f}dB,aresample=192000,alimiter=limit=0.8:level=false:attack=3:release=80,aresample={SR}", "-t", f"{C.TOTAL:.3f}", out], check=True)
    return out
def volume(p):
    import re
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr.split("Summary:")[1]
    return float(re.search(r"I:\s+(-?[\d.]+)", e)[1]), float(re.search(r"Peak:\s+(-?[\d.]+)", e)[1])
