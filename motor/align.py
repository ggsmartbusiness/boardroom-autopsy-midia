# Boardroom Autopsy · tempo por palavra por alinhamento forçado (pocketsphinx, offline; o texto do roteiro é conhecido)
import re, subprocess, numpy as np, os
from num2words import num2words
from pocketsphinx import Decoder, get_model_path
MP = os.path.join(get_model_path(), "en-us")
DICT = {}
for ln in open(os.path.join(MP, "cmudict-en-us.dict")):
    w = ln.split()[0]; DICT.setdefault(re.sub(r"\(\d+\)$", "", w), " ".join(ln.split()[1:]))
L2P = {"a": "AE", "b": "B", "c": "K", "d": "D", "e": "EH", "f": "F", "g": "G", "h": "HH", "i": "IH", "j": "JH", "k": "K", "l": "L", "m": "M", "n": "N", "o": "AA",
       "p": "P", "q": "K", "r": "R", "s": "S", "t": "T", "u": "AH", "v": "V", "w": "W", "x": "K S", "y": "Y", "z": "Z"}
def spoken(tok):
    """converte um token do roteiro nas palavras faladas (para alinhar)"""
    raw = re.sub(r"[^A-Za-z-]", "", tok)
    if raw:
        parts = raw.split("-"); out = []
        for p_ in parts:
            if p_.isupper() and 1 < len(p_) <= 5 and p_.lower() not in DICT: out += list(p_.lower())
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
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout, np.int16)
def align(wav, text, wide=False):
    """devolve [[token_do_roteiro, início, fim], ...] em segundos"""
    toks = text.split(); seq = []
    for i, tk in enumerate(toks):
        for w in spoken(tk): seq.append((i, w))
    d = Decoder(samprate=16000, bestpath=False, loglevel="FATAL", **({"beam": 1e-120, "wbeam": 1e-100, "pbeam": 1e-120} if wide else {}))
    added = set()
    for _, w in seq:
        if w not in DICT and w.strip("'") not in DICT and w not in added:
            added.add(w)
            ph = " ".join(L2P.get(c, "") for c in w if c in L2P).split()
            d.add_word(w, " ".join(ph) if ph else "AH", True)
    words = [w if (w in DICT or w not in DICT and w.strip("'") not in DICT) else w.strip("'") for _, w in seq]
    d.set_align_text(" ".join(words))
    au = load16(wav).tobytes()
    d.start_utt(); d.process_raw(au, full_utt=True); d.end_utt()
    try:
        d.set_alignment(); d.start_utt(); d.process_raw(au, full_utt=True); d.end_utt()
    except RuntimeError:
        if not wide: return align(wav, text, wide=True)
        raise
    al = [(s.name, s.start / 100, (s.start + s.duration) / 100) for s in d.get_alignment() if s.name not in ("<s>", "</s>", "<sil>")]
    out = [[tk, None, None] for tk in toks]
    for (i, _), (_, a, e) in zip(seq, al):
        if out[i][1] is None: out[i][1] = a
        out[i][2] = e
    for k in range(len(out)):  # tokens sem fala (ex.: "·") herdam o vizinho
        if out[k][1] is None: out[k][1] = out[k][2] = out[k - 1][2] if k else 0
    return [[w, round(a, 3), round(e, 3)] for w, a, e in out]
