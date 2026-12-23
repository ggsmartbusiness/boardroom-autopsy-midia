# Boardroom Autopsy · encurta pausas longas da narração (sem acelerar a voz)
# uso (na pasta do caso, depois do split.py): python3 ../../motor/tighten.py s1 s2 s3   (ou os blocos do longo)
# Só corta onde o SOM está mesmo em silêncio (medido no áudio, nunca pelos tempos das palavras: em 22/12 isso comeu pedaços de fala).
# Pausa máxima: 0,30 s no meio da frase, 0,40 s depois de vírgula, 0,55 s no fim da frase. Original em audio/<b>.orig.*; apague-o ao regravar.
# No fim, realinha o áudio já cortado: os tempos das legendas saem do arquivo final.
import sys, json, os, shutil, numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from align import align
B = dict(json.load(open("blocks.json"))); H = .01
def silences(x, sr):
    h = int(H * sr); n = len(x) // h; db = 20 * np.log10(np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1)) + 1e-6)
    q = db < np.percentile(db, 95) - 36; out = []; i = 0
    while i < n:
        if q[i]:
            j = i
            while j < n and q[j]: j += 1
            if (j - i) * H >= .2: out.append((i * H, j * H))
            i = j
        else: i += 1
    return out
for b in sys.argv[1:]:
    wav, wj, ow = f"audio/{b}.wav", f"audio/{b}.words.json", f"audio/{b}.orig.wav"
    if not os.path.exists(ow): shutil.copy(wav, ow)
    x, sr = sf.read(ow); w = align(ow, B[b]); out, pos = [], 0
    for a, e in silences(x, sr):
        if a < .05 or e > len(x) / sr - .05: continue
        m = (a + e) / 2; pv = [t for t, s, _ in w if s < m]; c = pv[-1].rstrip("\"'”")[-1:] if pv else ""
        lim = .55 if c in ".?!:" and c else .40 if c in ",;" and c else .30
        if e - a <= lim: continue
        c0, c1 = int((a + lim / 2) * sr), int((e - lim / 2) * sr); f = int(.005 * sr)
        seg = x[pos:c0].copy(); seg[-f:] *= np.linspace(1, 0, f)
        if out: seg[:f] *= np.linspace(0, 1, f)
        out.append(seg); pos = c1
    last = x[pos:].copy(); out.append(last); y = np.concatenate(out); sf.write(wav, y, sr)
    nw = align(wav, B[b]); json.dump(nw, open(wj, "w"))
    print(b, f"{len(x) / sr:.1f} s -> {len(y) / sr:.1f} s", f"{len(nw) / (len(y) / sr) * 60:.0f} ppm", flush=True)
