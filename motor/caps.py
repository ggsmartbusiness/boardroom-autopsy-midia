# legendas a partir do texto do roteiro + tempos do Whisper (alinhamento por palavra)
# uso: python3 caps3.py timing.json srt out.srt   |   python3 caps3.py timing.json ass out.ass
import sys, json, re, difflib
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from bae import norm
TM = json.load(open(sys.argv[1])); MODE = sys.argv[2]; OUT = sys.argv[3]
def word_times(b):
    tw = TM["BT"][b].split(); st = TM["START"][b]; du = TM["DUR"][b]; ws = TM["WORDS"].get(b)
    if not ws:
        L = len(TM["BT"][b]); out = []; pos = 0
        for w in tw:
            i = TM["BT"][b].find(w, pos); pos = i + len(w); out.append([w, st + du * i / L, st + du * pos / L])
        return out
    a = [norm(w) for w in tw]; c = [norm(w[0]) for w in ws]
    T0 = [None] * len(tw); T1 = [None] * len(tw)
    for blk in difflib.SequenceMatcher(None, a, c, autojunk=False).get_matching_blocks():
        for q in range(blk.size): T0[blk.a + q] = ws[blk.b + q][1]; T1[blk.a + q] = ws[blk.b + q][2]
    # interpola os não alinhados
    known = [i for i in range(len(tw)) if T0[i] is not None]
    for i in range(len(tw)):
        if T0[i] is None:
            p = max([k for k in known if k < i], default=None); n_ = min([k for k in known if k > i], default=None)
            t0 = T1[p] if p is not None else 0.0; t1 = T0[n_] if n_ is not None else du
            gp = (p if p is not None else -1); gn = (n_ if n_ is not None else len(tw))
            f0 = (i - gp) / (gn - gp); f1 = (i + 1 - gp) / (gn - gp)
            T0[i] = t0 + (t1 - t0) * f0 * .999; T1[i] = t0 + (t1 - t0) * min(f1, 1)
    return [[w, st + T0[i], st + T1[i]] for i, w in enumerate(tw)]
maxc = 42 if MODE == "srt" else 22
cues = []
for b in TM["ORDER"]:
    cur = []
    for w in word_times(b):
        txt = " ".join(x[0] for x in cur + [w])
        if cur and len(txt) > maxc: cues.append(cur); cur = [w]
        else: cur.append(w)
        if re.search(r"[.?!:]$", w[0]) and len(" ".join(x[0] for x in cur)) > (18 if MODE == "srt" else 6): cues.append(cur); cur = []
    if cur: cues.append(cur)
cues = [(c[0][1], c[-1][2], " ".join(x[0] for x in c)) for c in cues]
# fecha buracos curtos entre legendas e garante duração mínima
fixed = []
for i, (a, e, t) in enumerate(cues):
    nxt = cues[i + 1][0] if i + 1 < len(cues) else e + 1
    e = max(e, a + .7); e = min(e + .35, nxt - .04) if nxt - e < 1.2 else e + .2
    fixed.append((a, e, t))
def ts(x, sep=","):
    h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f"{h:02d}:{m:02d}:{int(s):02d}{sep}{int(round((s - int(s)) * 1000)) % 1000:03d}"
with open(OUT, "w") as f:
    if MODE == "srt":
        for n, (a, e, t) in enumerate(fixed, 1): f.write(f"{n}\n{ts(a)} --> {ts(e)}\n{t}\n\n")
    else:
        f.write("[Script Info]\nPlayResX: 1080\nPlayResY: 1920\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n")
        f.write("Style: C,Archivo Black,64,&H00E4EDF2,&H00FFFFFF,&H00181818,&H80000000,0,0,0,0,100,100,0,0,3,14,0,2,70,70,470,1\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
        for a, e, t in fixed:
            f.write(f"Dialogue: 0,{ts(a, '.')[1:-1]},{ts(e, '.')[1:-1]},C,,0,0,0,,{t}\n")
print(MODE, len(fixed), "legendas")
