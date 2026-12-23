# Boardroom Autopsy · tempo por palavra por alinhamento forçado com o texto do roteiro (wav2vec2 + CTC, onnxruntime).
# Trocado em 22/12/2026: o pocketsphinx errava até ~2 s por palavra na voz do Gemini (legenda fora de sincronia).
# O modelo (~380 MB) é baixado do Hugging Face na primeira vez e fica em ~/.cache/boardroom.
import re, subprocess, numpy as np, os
from num2words import num2words
import onnxruntime as ort
URL = "https://huggingface.co/Xenova/wav2vec2-base-960h/resolve/main/onnx/model.onnx"
CACHE = os.path.expanduser("~/.cache/boardroom/wav2vec2-base-960h.onnx")
V = {"'": 27, "A": 7, "B": 24, "C": 19, "D": 14, "E": 5, "F": 20, "G": 21, "H": 11, "I": 10, "J": 29, "K": 26, "L": 15, "M": 17, "N": 9, "O": 8, "P": 23,
     "Q": 30, "R": 13, "S": 12, "T": 6, "U": 16, "V": 25, "W": 18, "X": 28, "Y": 22, "Z": 31, "|": 4}
def spoken(tok):
    """converte um token do roteiro nas palavras faladas (para alinhar)"""
    raw = re.sub(r"[^A-Za-z-]", "", tok)
    if raw:
        parts = raw.split("-"); out = []
        for p_ in parts:
            if p_.isupper() and 1 < len(p_) <= 5: out += list(p_.lower())
            else: out.append(None)
        if any(o is not None for o in out) and all(len(x) == 1 or x is None for x in out) and None not in out: return out
    t = tok.lower().replace("’", "'")
    m = re.fullmatch(r"\$?([\d,]+(?:\.\d+)?)(s)?", re.sub(r"[^\w$.,']", "", t).strip(".,"))
    if m:
        n = m.group(1).replace(",", "")
        try:
            v = float(n) if "." in n else int(n)
            if isinstance(v, int) and 1100 <= v <= 2099: s = num2words(v, to="year").replace(" and ", " ")
            else: s = num2words(v)
        except Exception: s = n
        return re.findall(r"[a-z']+", s.replace("-", " "))
    t = re.sub(r"\d+", lambda m: " " + num2words(int(m.group())) + " ", t)
    return [w for w in re.findall(r"[a-z']+", t.replace("-", " ")) if w]
def load16(p):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
_S = None
def session():
    global _S
    if _S is None:
        if not os.path.exists(CACHE):
            os.makedirs(os.path.dirname(CACHE), exist_ok=True)
            subprocess.run(["curl", "-sSfL", "--retry", "4", "-o", CACHE + ".tmp", URL], check=True); os.replace(CACHE + ".tmp", CACHE)
        _S = ort.InferenceSession(CACHE, providers=["CPUExecutionProvider"])
    return _S
def emissions(x):
    """log-probabilidades por quadro de 20 ms, em janelas de 20 s com 2 s de contexto de cada lado"""
    H = 320; win, ctx = 20 * 16000, 2 * 16000; out = []
    for a in range(0, len(x), win):
        i0, i1 = max(0, a - ctx), min(len(x), a + win + ctx); y = x[i0:i1]
        if len(y) < 800: y = np.pad(y, (0, 800 - len(y)))
        y = (y - y.mean()) / np.sqrt(y.var() + 1e-7)
        L = session().run(None, {session().get_inputs()[0].name: y[None].astype(np.float32)})[0][0]
        L = L - np.logaddexp.reduce(L, axis=1, keepdims=True)
        k = (a - i0) // H; n = min(win, len(x) - a) // H
        part = L[k:k + n]
        if len(part) < n: part = np.vstack([part, np.repeat(L[-1:], n - len(part), 0)])
        out.append(part)
    return np.vstack(out)
def align(wav, text, scores=False):
    """devolve [[token_do_roteiro, início, fim], ...] em segundos (com scores=True, também a confiança média de cada token)"""
    toks = text.split(); lab, own = [], []
    for i, tk in enumerate(toks):
        for w in spoken(tk):
            ch = [V[c] for c in w.upper() if c in V]
            if not ch: continue
            if lab: lab.append(V["|"]); own.append(-1)
            lab += ch; own += [i] * len(ch)
    E = emissions(load16(wav)); T = len(E); S = 2 * len(lab) + 1
    st = np.zeros(S, int); st[1::2] = lab                       # estados CTC: branco, letra, branco, ...
    skip = np.zeros(S, bool); skip[3::2] = st[3::2] != st[1:-2:2]  # pode pular o branco entre letras diferentes
    D = np.full(S, -np.inf); D[0] = E[0, 0]; D[1] = E[0, st[1]]; BP = np.zeros((T, S), np.int8)
    for t in range(1, T):
        c1 = np.r_[-np.inf, D[:-1]]; c2 = np.where(skip, np.r_[-np.inf, -np.inf, D[:-2]], -np.inf)
        C = np.stack([D, c1, c2]); k = C.argmax(0); BP[t] = k; D = C[k, np.arange(S)] + E[t, st]
    s = S - 1 if D[S - 1] >= D[S - 2] else S - 2
    if not np.isfinite(D[s]): raise RuntimeError(f"alinhamento impossível: {wav}")
    path = np.empty(T, int)
    for t in range(T - 1, -1, -1): path[t] = s; s -= int(BP[t, s])
    A0 = [None] * len(toks); A1 = [None] * len(toks); SC = [[] for _ in toks]
    for t, q in enumerate(path):
        if q % 2 and own[q // 2] >= 0:
            i = own[q // 2]; A0[i] = t if A0[i] is None else A0[i]; A1[i] = t; SC[i].append(E[t, st[q]])
    out = []; prev = 0.0
    for i, tk in enumerate(toks):   # o CTC marca o centro dos sons: folga pequena, sem invadir a palavra vizinha
        if A0[i] is None: out.append([tk, prev, prev]); continue
        a = max(prev, A0[i] * .02 - .03); nx = next((A0[j] for j in range(i + 1, len(toks)) if A0[j] is not None), None)
        e = A1[i] * .02 + .08; e = min(e, nx * .02 - .02) if nx is not None else min(e, T * .02)
        e = max(e, a + .02); out.append([tk, round(a, 3), round(e, 3)]); prev = e
    sc = [float(np.mean(x)) if x else 0.0 for x in SC]
    bad = [(round(o[1], 1), o[0]) for o, v in zip(out, sc) if v < -3.5]
    if bad: print(f"  ATENÇÃO {wav}: fala pode diferir do roteiro em", bad[:12], flush=True)
    return (out, sc) if scores else out
