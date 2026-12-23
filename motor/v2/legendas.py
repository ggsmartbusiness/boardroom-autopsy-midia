# Motor v2 · legendas: reaproveita os grupos e tempos do motor/caps.py e acende a palavra que está sendo dita.
# saída: legendas/<formato>.srt (sempre) e legendas/<formato>.ass (queimada no 9:16)
import sys, os, json, runpy
from cenas import *
def _caps(tm, modo, saida):
    velho = sys.argv; sys.argv = ["caps.py", tm, modo, saida]
    try: return runpy.run_path(os.path.dirname(V2) + "/caps.py")
    finally: sys.argv = velho
def grupos(C):
    """[(início, fim, [[palavra, ini, fim], ...]), ...] com os mesmos agrupamentos do motor atual"""
    tm = f"{C.tmp}/tm.json"; T = C.TL
    json.dump({"TOTAL": C.TOTAL, "ORDER": T.ORDER, "START": T.START, "DUR": T.DUR, "BT": T.BT, "WORDS": T.WORDS, "events": []}, open(tm, "w"))
    g = _caps(tm, "ass", f"{C.tmp}/base.ass"); L = [w for b in T.ORDER for w in g["grupos"](g["word_times"](b))]; out = []
    for i, ws in enumerate(L):
        prox = L[i + 1][0][1] if i + 1 < len(L) else 1e9; out.append((ws[0][1], min(max(ws[-1][2] + .15, ws[0][1] + .5), prox), ws))
    return tm, out
def _t(x): x = round(x * 100); return f"{x // 360000}:{x // 6000 % 60:02d}:{x // 100 % 60:02d}.{x % 100:02d}"
def gera(C):
    tm, G = grupos(C); d = C.pasta + "/legendas"; os.makedirs(d, exist_ok=True); _caps(tm, "srt", f"{d}/{C.fmt}.srt")
    if not C.vert: return None
    L = ["[Script Info]", "PlayResX: 1080", "PlayResY: 1920", "WrapStyle: 2", "[V4+ Styles]",
         "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
         "Style: C,Archivo Black,104,&H00E4EDF2,&H00FFFFFF,&H00100D0A,&H96000000,0,0,0,0,100,100,0,0,1,8,3,5,70,70,0,1", "[Events]",
         "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    for a, e, ws in G:
        txt = " ".join(w[0] for w in ws); fs = 104
        while font(AB, int(fs * .74)).getlength(txt) > LEG[2] - LEG[0] - 20 and fs > 40: fs -= 2   # libass mede a Archivo Black em ~0,74 do corpo do PIL
        for k, w in enumerate(ws):
            i = a if k == 0 else w[1]; f = ws[k + 1][1] if k + 1 < len(ws) else e
            if f - i < .01: continue
            t = " ".join((r"{\c&H41A4D9&}" + x[0] + r"{\c&HE4EDF2&}") if q == k else x[0] for q, x in enumerate(ws))
            pop = r"\fscx92\fscy92\t(0,90,\fscx100\fscy100)" if k == 0 else ""
            L.append(f"Dialogue: 0,{_t(i)},{_t(f)},C,,0,0,0,,{{\\pos(540,1400)\\fs{fs}{pop}}}{t}")
    open(f"{d}/{C.fmt}.ass", "w").write("\n".join(L) + "\n"); return f"{d}/{C.fmt}.ass"
