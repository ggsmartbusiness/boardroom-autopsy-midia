# divide cada par gravado em 2 blocos usando o Whisper (tempo exato por palavra) e corta repetições no fim
import sys, json, subprocess, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eng import norm
from faster_whisper import WhisperModel
EP = os.path.dirname(os.path.abspath(__file__)); AU = EP + "/audio"
M = WhisperModel("small", device="cpu", compute_type="int8")
def load(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.float32)
def words(p):
    segs, _ = M.transcribe(load(p), language="pt", word_timestamps=True, beam_size=5)
    return [[w.word.strip(), round(w.start, 3), round(w.end, 3)] for s in segs for w in s.words]
def find_seq(ws, text_words, start=0, last=False):
    toks = [norm(x) for x in text_words if norm(x)]
    rng = range(len(ws) - 1, start - 1, -1) if last else range(start, len(ws))
    for j in rng:
        ok = sum(1 for q in range(len(toks)) if j + q < len(ws) and norm(ws[j + q][0]) == toks[q])
        if ok >= max(2, len(toks) - 1): return j
    return None
def cut(src, dst, t0, t1):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-ss", f"{t0:.3f}", "-to", f"{t1:.3f}", "-af", "afade=t=in:d=0.02,areverse,afade=t=in:d=0.08,areverse", dst], check=True)
def save_words(ws, t0, t1, dst):
    json.dump([[w, round(a - t0, 3), round(e - t0, 3)] for w, a, e in ws if a >= t0 - .05 and a < t1], open(dst, "w"), ensure_ascii=False)
def process(name, texts):
    src = f"{AU}/raw/{name}.wav"; ws = words(src); json.dump(ws, open(f"{AU}/raw/{name}.allwords.json", "w"), ensure_ascii=False)
    keys = list(texts); bounds = []
    pos = 0
    for k in keys:
        tw = texts[k].split()
        j0 = find_seq(ws, tw[:4], pos); 
        if j0 is None: j0 = pos
        jl = find_seq(ws, tw[-4:], j0 + len(tw) // 2)  # primeira ocorrência do final, depois do meio do bloco
        if jl is None: jl = min(len(ws) - 1, j0 + len(tw) - 1); end_i = jl
        else: end_i = min(jl + len([x for x in tw[-4:] if norm(x)]) - 1, len(ws) - 1)
        bounds.append((k, max(0, ws[j0][1] - .12), ws[end_i][2] + .25)); pos = end_i + 1
    for k, a, e in bounds:
        cut(src, f"{AU}/{k}.wav", a, e); save_words(ws, a, e, f"{AU}/{k}.words.json")
        print(name, k, round(a, 2), round(e, 2), "dur", round(e - a, 2), "| total", round(ws[-1][2], 2), flush=True)
if __name__ == "__main__":
    blocks = dict(json.load(open(EP + "/blocks.json"))); blocks.update(dict(json.load(open(EP + "/short.json"))))
    for name in sys.argv[1:]:
        ks = name.split("_"); process(name, {k: blocks[k] for k in ks})
