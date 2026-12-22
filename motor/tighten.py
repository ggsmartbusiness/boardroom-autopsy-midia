# Boardroom Autopsy · encurta pausas longas da narração (sem acelerar a voz): ritmo mais firme
# uso (na pasta do caso, depois do split.py): python3 ../../motor/tighten.py s1 s2 s3   (ou os blocos do longo)
# Pausa entre palavras: no máximo 0,30 s; depois de ponto final/interrogação: no máximo 0,45 s. Guarda o original em audio/<b>.orig.*
import sys, json, os, shutil, numpy as np, soundfile as sf
GAP, GAP_END = float(os.environ.get("GAP", .30)), float(os.environ.get("GAP_END", .45))
for b in sys.argv[1:]:
    wav, wj = f"audio/{b}.wav", f"audio/{b}.words.json"
    if not os.path.exists(f"audio/{b}.orig.wav"): shutil.copy(wav, f"audio/{b}.orig.wav"); shutil.copy(wj, f"audio/{b}.orig.words.json")
    x, sr = sf.read(f"audio/{b}.orig.wav"); w = json.load(open(f"audio/{b}.orig.words.json"))
    out, nw, pos, shift = [], [], 0, 0.0
    for i, (t, a, e) in enumerate(w):
        if i + 1 < len(w):
            nxt = w[i + 1][1]; lim = GAP_END if t.rstrip()[-1:] in ".?!:" else GAP; gap = nxt - e
            cut = max(0.0, gap - lim)
        else: cut = 0.0
        nw.append([t, round(a - shift, 3), round(e - shift, 3)])
        if cut > 0:
            c0 = int((e + (gap - cut) / 2) * sr); c1 = c0 + int(cut * sr)
            out.append(x[pos:c0]); pos = c1; shift += cut
    out.append(x[pos:]); y = np.concatenate(out)
    f = int(.01 * sr)  # micro fades nos pontos de corte já ficam em silêncio; só garante o fim
    sf.write(wav, y, sr); json.dump(nw, open(wj, "w"))
    print(b, f"{len(x) / sr:.1f} s -> {len(y) / sr:.1f} s", f"{len(w) / (len(y) / sr) * 60:.0f} ppm")
