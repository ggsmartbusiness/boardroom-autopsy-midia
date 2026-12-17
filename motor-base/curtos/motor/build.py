# build.py DIR : monta o projeto HyperFrames de um curto a partir de DIR/spec.py e DIR/audio/s01.words.json
# spec.py define: QUADRO (chave de quadros.json), TEXT (roteiro exato), KEYS, TAIL (s após a fala), scenes(A) -> lista de cenas
import sys, os, json, re, shutil, unicodedata, importlib.util
M = os.path.dirname(os.path.abspath(__file__)); D = os.path.abspath(sys.argv[1])
Q = json.load(open(f"{M}/quadros.json"))
spec = importlib.util.spec_from_file_location("spec", f"{D}/spec.py"); sp = importlib.util.module_from_spec(spec); spec.loader.exec_module(sp)
BUMP = getattr(sp, "BUMP", 1.1)
def norm(s): return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn" and (c.isalnum()))
wh = json.load(open(f"{D}/audio/s01.words.json")); toks = sp.TEXT.split()
if len(wh) != len(toks):
    print("AVISO: whisper", len(wh), "palavras x roteiro", len(toks), "- alinhando por posição aproximada")
    import difflib
    sm = difflib.SequenceMatcher(None, [norm(w[0]) for w in wh], [norm(t) for t in toks]); words = []
    for t_i, t in enumerate(toks):
        words.append(None)
    for a, b, n in sm.get_matching_blocks():
        for k in range(n): words[b + k] = [toks[b + k], wh[a + k][1], wh[a + k][2]]
    for i in range(len(words)):  # interpola faltantes
        if words[i] is None:
            p = next((words[j] for j in range(i - 1, -1, -1) if words[j]), [None, 0, 0]); words[i] = [toks[i], p[2] + .05, p[2] + .3]
else:
    words = [[t, w[1], w[2]] for t, w in zip(toks, wh)]
words = [[w, round(a + BUMP, 3), round(e + BUMP, 3)] for w, a, e in words]
def A(word, n=1, off=0.0):
    k = 0; target = norm(word)
    for w, a, e in words:
        if norm(w) == target:
            k += 1
            if k == n: return round(a + off, 2)
    raise SystemExit(f"âncora não achada: {word} #{n}")
def AE(word, n=1, off=0.0):
    k = 0; target = norm(word)
    for w, a, e in words:
        if norm(w) == target:
            k += 1
            if k == n: return round(e + off, 2)
    raise SystemExit(f"âncora não achada: {word} #{n}")
sp.A, sp.AE = A, AE
dur = round(words[-1][2] + getattr(sp, "TAIL", 2.5), 2)
scenes = sp.scenes(A, AE, dur)
for i, s in enumerate(scenes):  # fecha durações: cada cena vai até o início da próxima
    s["d"] = round((scenes[i + 1]["t"] if i + 1 < len(scenes) else dur) - s["t"] + (.0 if i + 1 == len(scenes) else .02), 3)
SPEC = dict(dur=dur, bump=BUMP, quadro=Q[sp.QUADRO], words=words, keys=sp.KEYS, scenes=scenes)
H = f"{D}/hf"; shutil.rmtree(H, ignore_errors=True); os.makedirs(H)
open(f"{H}/spec.js", "w").write("window.SPEC=" + json.dumps(SPEC, ensure_ascii=False) + ";")
html = open(f"{M}/template.html").read().replace('data-duration="60"', f'data-duration="{dur}"')
open(f"{H}/index.html", "w").write(html)
for f in ("runtime.js", "hyperframes.json", "package.json"): shutil.copy(f"{M}/{f}", H)
os.makedirs(f"{H}/lib"); [shutil.copy(f"{M}/{f}", f"{H}/lib/") for f in ("gsap.min.js", "d3.min.js", "geo.js")]
shutil.copytree(f"{M}/fonts", f"{H}/fonts")
os.makedirs(f"{H}/img"); used = set(re.findall(r'"(?:src|thumb|sticker|bg)": "([^"]+\.(?:jpg|png))"', json.dumps(SPEC))) | {"grain.png", "bg_paper.jpg", "bg_black.jpg", "bg_lapis_d.jpg", "bg_terra.jpg"}
for f in used:
    src = f"{D}/img/{f}" if os.path.exists(f"{D}/img/{f}") else f"{M}/../img/{f}"
    shutil.copy(src, f"{H}/img/{f}")
os.symlink(f"{M}/node_modules", f"{H}/node_modules") if os.path.exists(f"{M}/node_modules") else None
# eventos de som para a mixagem
ev = [["whoosh", 0.02], ["thump", 0.12]]
for s in scenes:
    ev.append(["whoosh", s["t"]])
    for it in s.get("items", []):
        k = it["k"]; t = it.get("at")
        if t is None: continue
        ev.append([{"tag": "pop", "count": "tick", "stamp": "thump", "circle": "marker", "arrow": "marker", "cross": "marker", "sticker": "paper", "text": "pop"}.get(k, "pop"), t])
    for r in s.get("routes", []): ev.append(["marker", r["t0"]])
json.dump(dict(TOTAL=dur, ORDER=["s01"], START={"s01": BUMP}, events=sorted(ev, key=lambda e: e[1])), open(f"{D}/timing.json", "w"))
print("ok", dur, "s", len(scenes), "cenas", len(words), "palavras")
