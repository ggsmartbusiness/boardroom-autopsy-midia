# Boardroom Autopsy · motor de vídeo v1 (visual de dados: livro-caixa, gráficos, contadores, carimbos)
# Reaproveita do motor do Bíblia só a mecânica: linha do tempo ancorada em palavras da narração, câmera e transições.
import os, sys, json, math, re, random, subprocess, unicodedata, difflib
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FD = ROOT + "/canal/fonts/"
INK = (16, 19, 26); INK2 = (24, 28, 38); PAPER = (242, 237, 228); GREEN = (31, 157, 107); RED = (224, 65, 47)
GOLD = (217, 164, 65); GREY = (120, 126, 138); DIM = (70, 76, 90); GRIDC = (28, 33, 44)
AB = "ArchivoBlack-Regular.ttf"; DM = "DMSerifDisplay-Regular.ttf"; PM = "IBMPlexMono-Medium.ttf"; PB = "IBMPlexMono-Bold.ttf"
_FC = {}
def font(n, s):
    k = (n, int(s))
    if k not in _FC: _FC[k] = ImageFont.truetype(FD + n, int(s))
    return _FC[k]

def ease(x): x = min(max(x, 0.0), 1.0); return 1 - (1 - x) ** 3
def ease_io(x): x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)
def back(x):  # passa do ponto e volta
    x = min(max(x, 0.0), 1.0); c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def lerp(a, b, t): return a + (b - a) * t
def mixc(a, b, t): return tuple(int(lerp(a[i], b[i], t)) for i in range(3))

# ---------------- linha do tempo ancorada na narração ----------------
GAP = 0.6
def adur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)
def norm(w):
    w = unicodedata.normalize("NFKD", w.lower()); w = "".join(c for c in w if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]", "", w)
NUMW = {"one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen", "fifteen", "twenty", "thirty",
        "forty", "fifty", "sixty", "seventy", "eighty", "ninety", "hundred", "thousand", "million", "billion", "and", "a", "point", "zero",
        "twentythree", "twentyfive", "thirtyseven", "ninetyfive", "fortyfive", "twentyfour", "sixtyfive", "twentyfive"}

class Timeline:
    """blocos de narração em sequência; A(b, 'palavras') devolve o instante em que elas são ditas"""
    def __init__(s, blocks, audio_dir, order, start=0.6, tail=2.0, gaps=None, wps=2.5):
        s.BT = dict(blocks); s.ORDER = order; s.DUR, s.START, s.WORDS = {}, {}, {}
        t = start; gaps = gaps or {}
        for b in order:
            t += gaps.get(b, 0)
            p = f"{audio_dir}/{b}.wav"; wj = f"{audio_dir}/{b}.words.json"
            s.DUR[b] = adur(p) if os.path.exists(p) else len(s.BT[b].split()) / wps
            if os.path.exists(wj): s.WORDS[b] = json.load(open(wj))
            s.START[b] = t; t += s.DUR[b] + GAP
        s.TOTAL = t - GAP + tail; s.missing = []; s.fallback = []
    def end(s, b): return s.START[b] + s.DUR[b]
    def A(s, b, word=None, nth=1, off=0.0):
        if word is None: return s.START[b] + off
        txt = s.BT[b]; i = -1
        for _ in range(nth):
            i = txt.find(word, i + 1)
            if i < 0: s.missing.append((b, word)); return s.START[b] + off
        frac = i / max(len(txt), 1)
        if b in s.WORDS:
            ws = s.WORDS[b]; k = len(txt[:i].split()); n = len(txt.split()); exp = k / max(n, 1) * len(ws)
            toks = [norm(x) for x in word.split() if norm(x)][:3]
            def near(cands):
                best = None
                for j in cands:
                    d = abs(j - exp)
                    if best is None or d < best[0]: best = (d, j)
                return best[1] if best and best[0] < max(14, .18 * len(ws)) else None
            j = near([j for j in range(len(ws)) if norm(ws[j][0]) == toks[0] and all(j + q < len(ws) and norm(ws[j + q][0]) == toks[q] for q in range(1, len(toks)))])
            if j is not None: return s.START[b] + ws[j][1] + off
            full = [norm(x) for x in txt[i:].split()][:8]
            q0 = next((q for q, x in enumerate(full) if x and x not in NUMW and not x.isdigit()), None)
            if q0:
                j = near([j for j in range(len(ws)) if norm(ws[j][0]) == full[q0]])
                if j is not None: return s.START[b] + ws[max(0, j - 1)][1] + off
            j = near([j for j in range(len(ws)) if difflib.SequenceMatcher(None, norm(ws[j][0]), toks[0]).ratio() > .72])
            if j is not None: return s.START[b] + ws[j][1] + off
            s.fallback.append((b, word))
        return s.START[b] + 0.05 + s.DUR[b] * frac + off

# ---------------- desenho básico ----------------
def grid_bg(w, h, step=60, col=GRIDC, base=INK, seed=0):
    im = Image.new("RGB", (w, h), base); d = ImageDraw.Draw(im)
    for x in range(0, w, step): d.line([(x, 0), (x, h)], fill=col, width=1)
    for y in range(0, h, step): d.line([(0, y), (w, y)], fill=col, width=1)
    # vinheta suave
    yy, xx = np.mgrid[0:h, 0:w]; r = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
    v = np.clip(1 - .35 * np.clip(r - .55, 0, 1), 0, 1)[..., None]
    return Image.fromarray((np.asarray(im).astype(np.float32) * v).astype(np.uint8))
def paper_bg(w, h, seed=0):
    rng = np.random.default_rng(seed); a = np.ones((h, w, 3), np.float32) * np.array(PAPER, np.float32)
    n = rng.normal(0, 4, (h // 4 + 1, w // 4 + 1)).repeat(4, 0).repeat(4, 1)[:h, :w, None]
    im = Image.fromarray(np.clip(a + n, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    for y in range(120, h, 54): d.line([(0, y), (w, y)], fill=(214, 222, 228), width=2)  # pauta de livro-caixa
    d.line([(150, 0), (150, h)], fill=(226, 160, 150), width=3)
    return im
_GRAIN = None
def grain(im, amt=7):
    global _GRAIN
    if _GRAIN is None or _GRAIN[0].shape[:2] != (im.size[1], im.size[0]):
        rng = np.random.default_rng(1); _GRAIN = [rng.normal(0, amt, (im.size[1], im.size[0], 1)).astype(np.int16) for _ in range(4)]
    g = _GRAIN[random.randrange(4)]
    return Image.fromarray(np.clip(np.asarray(im).astype(np.int16) + g, 0, 255).astype(np.uint8))

def text_size(txt, f, spacing=0):
    b = ImageDraw.Draw(Image.new("L", (1, 1))).multiline_textbbox((0, 0), txt, font=f, spacing=spacing); return b[2] - b[0], b[3] - b[1], b
def text_layer(txt, fname, size, color, spacing=8, track=0, align="left"):
    f = font(fname, size); w, h, b = text_size(txt, f, spacing)
    im = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.multiline_text((10 - b[0], 10 - b[1]), txt, font=f, fill=color + (255,), spacing=spacing, align=align)
    return im
def paste(canvas, layer, x, y, anchor="mm", alpha=1.0, scale=1.0, rot=0.0):
    if layer is None: return
    L = layer
    if scale != 1.0:
        L = L.resize((max(1, int(L.width * scale)), max(1, int(L.height * scale))), Image.BICUBIC)
    if rot: L = L.rotate(rot, expand=True, resample=Image.BICUBIC)
    if alpha < 1.0:
        a = L.split()[3].point(lambda v: int(v * max(alpha, 0))); L = L.copy(); L.putalpha(a)
    ax = {"l": 0, "m": .5, "r": 1}[anchor[0]]; ay = {"t": 0, "m": .5, "b": 1}[anchor[1]]
    canvas.alpha_composite(L, (int(x - L.width * ax), int(y - L.height * ay))) if canvas.mode == "RGBA" else canvas.paste(L, (int(x - L.width * ax), int(y - L.height * ay)), L)

def stamp_layer(text, size, col, seed=3):
    fn = font(AB, size); b = fn.getbbox(text); w = b[2] - b[0] + 80; h = b[3] - b[1] + 70
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([6, 6, w - 6, h - 6], outline=col + (255,), width=max(6, size // 14))
    d.text((40 - b[0], 35 - b[1]), text, font=fn, fill=col + (255,))
    rng = np.random.default_rng(seed); m = (rng.random((h, w)) > .22).astype(np.uint8) * 255
    a = np.minimum(np.asarray(im.split()[3]), m); im.putalpha(Image.fromarray(a.astype(np.uint8)))
    return im

def logo_layer(s=1.0, col=PAPER):
    w, h = int(470 * s), int(80 * s); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    pts = [(0, 40), (22, 40), (30, 28), (38, 52), (46, 40), (56, 40), (64, 8), (72, 70), (80, 40), (150, 40)]
    pts = [(int(px * s) + 4, int(py * s) + 2) for px, py in pts]
    d.line(pts[:9], fill=GREEN, width=max(3, int(6 * s)), joint="curve"); d.line(pts[8:], fill=RED, width=max(3, int(6 * s)))
    d.text((int(160 * s), int(-4 * s)), "BOARDROOM", font=font(AB, 32 * s), fill=col); d.text((int(160 * s), int(32 * s)), "AUTOPSY", font=font(AB, 32 * s), fill=RED)
    return im

# ---------------- elementos (cada um desenha a si mesmo no instante t) ----------------
class El:
    t0 = 0; t1 = None
    def alive(s, t): return t >= s.t0 and (s.t1 is None or t < s.t1)
    def out_a(s, t): return 1.0 if s.t1 is None else min(1.0, max(0.0, (s.t1 - t) / .25))
    def events(s): return []

class Text(El):
    """anim: pop | slide_u | slide_l | slide_r | fade | type | slam | none"""
    def __init__(s, txt, t0, x, y, fname=AB, size=80, color=PAPER, anim="pop", anchor="mm", t1=None, spacing=10, align="left", cps=30, rot=0, bg=None, pad=18):
        s.txt, s.t0, s.x, s.y, s.anim, s.anchor, s.t1, s.cps, s.rot = txt, t0, x, y, anim, anchor, t1, cps, rot
        s.args = (fname, size, color, spacing, 0, align); s.bg = bg; s.pad = pad
        s.L = s._mk(txt)
    def _mk(s, txt):
        L = text_layer(txt, *s.args)
        if s.bg is not None:
            B = Image.new("RGBA", (L.width + 2 * s.pad, L.height + s.pad), s.bg + (255,)); B.alpha_composite(L, (s.pad, s.pad // 2)); L = B
        return L
    def draw(s, c, t):
        p = t - s.t0; a = s.out_a(t); x, y, sc, al = s.x, s.y, 1.0, a
        if s.anim == "type":
            n = int(p * s.cps); txt = s.txt[:n]
            if n < len(s.txt):
                if not txt.strip(): return
                L = s._mk(txt + ("▌" if int(p * 4) % 2 == 0 else ""))
                # mantém a âncora do texto completo
                ax = {"l": 0, "m": .5, "r": 1}[s.anchor[0]]; xx = x - s.L.width * ax
                paste(c, L, xx, y, "l" + s.anchor[1], al); return
        elif s.anim == "pop": sc = .6 + .4 * back(p / .3); al *= ease(p / .15)
        elif s.anim == "slam": sc = 1 + 1.2 * (1 - ease(p / .18)); al *= ease(p / .08)
        elif s.anim == "fade": al *= ease(p / .5)
        elif s.anim == "slide_u": y += 80 * (1 - ease(p / .45)); al *= ease(p / .3)
        elif s.anim == "slide_l": x -= 160 * (1 - ease(p / .45)); al *= ease(p / .3)
        elif s.anim == "slide_r": x += 160 * (1 - ease(p / .45)); al *= ease(p / .3)
        paste(c, s.L, x, y, s.anchor, al, sc, s.rot)
    def events(s):
        return [("type" if s.anim == "type" else "thump" if s.anim == "slam" else "pop", s.t0)]

class Counter(El):
    def __init__(s, a, b, fmt, t0, x, y, d=1.4, fname=AB, size=140, color=PAPER, anchor="mm", t1=None, dec=0, col_to=None):
        s.a, s.b, s.fmt, s.t0, s.x, s.y, s.d, s.fname, s.size, s.color, s.anchor, s.t1, s.dec, s.col_to = a, b, fmt, t0, x, y, d, fname, size, color, anchor, t1, dec, col_to
        s.cache = {}
    def val(s, t): return lerp(s.a, s.b, ease((t - s.t0) / s.d))
    def draw(s, c, t):
        v = s.val(t); txt = s.fmt.format(f"{v:,.{s.dec}f}")
        k = txt
        if k not in s.cache:
            if len(s.cache) > 400: s.cache.clear()
            col = s.color if s.col_to is None else mixc(s.color, s.col_to, ease((t - s.t0) / s.d))
            s.cache[k] = text_layer(txt, s.fname, s.size, col)
        al = ease((t - s.t0) / .2) * s.out_a(t)
        paste(c, s.cache[k], s.x, s.y, s.anchor, al)
    def events(s): return [("tick", s.t0)]

class Stamp(El):
    def __init__(s, txt, t0, x, y, size=120, color=RED, rot=-10, t1=None):
        s.t0, s.x, s.y, s.rot, s.t1 = t0, x, y, rot, t1; s.L = stamp_layer(txt, size, color, seed=len(txt))
        s.L = s.L.rotate(rot, expand=True, resample=Image.BICUBIC)
    def draw(s, c, t):
        p = t - s.t0; sc = 1 + 1.4 * (1 - ease(p / .16)); al = ease(p / .06) * s.out_a(t)
        paste(c, s.L, s.x, s.y, "mm", al * .92, sc)
    def events(s): return [("thump", s.t0)]

class Box(El):
    def __init__(s, x0, y0, x1, y1, t0, fill=None, outline=None, w=4, t1=None, anim="grow", r=0):
        s.r_ = (x0, y0, x1, y1); s.t0, s.fill, s.outline, s.w, s.t1, s.anim, s.r = t0, fill, outline, w, t1, anim, r
    def draw(s, c, t):
        x0, y0, x1, y1 = s.r_; p = ease((t - s.t0) / .35) if s.anim == "grow" else 1
        if s.anim == "grow": x1 = x0 + (x1 - x0) * p
        a = int(255 * s.out_a(t) * (ease((t - s.t0) / .15)))
        L = Image.new("RGBA", c.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        d.rounded_rectangle([x0, y0, max(x0 + 1, x1), y1], radius=s.r, fill=None if s.fill is None else s.fill + (a,), outline=None if s.outline is None else s.outline + (a,), width=s.w)
        c.alpha_composite(L)

class Line(El):
    """linha que se desenha; cores trocam de verde para vermelho a partir do índice `turn`"""
    def __init__(s, pts, t0, d=1.5, color=GREEN, w=9, turn=None, color2=RED, t1=None, dot=True, dash=False):
        s.pts, s.t0, s.d, s.color, s.w, s.turn, s.color2, s.t1, s.dot, s.dash = pts, t0, d, color, w, turn, color2, t1, dot, dash
        s.cum = [0]
        for a, b in zip(pts, pts[1:]): s.cum.append(s.cum[-1] + math.dist(a, b))
    def partial(s, p):
        L = s.cum[-1] * p; out = [s.pts[0]]
        for i in range(1, len(s.pts)):
            if s.cum[i] <= L: out.append(s.pts[i])
            else:
                seg = s.cum[i] - s.cum[i - 1]; f = (L - s.cum[i - 1]) / seg if seg else 0
                out.append((lerp(s.pts[i - 1][0], s.pts[i][0], f), lerp(s.pts[i - 1][1], s.pts[i][1], f))); break
        return out
    def draw(s, c, t):
        p = ease_io((t - s.t0) / s.d); pts = s.partial(p)
        if len(pts) < 2: return
        a = int(255 * s.out_a(t)); d = ImageDraw.Draw(c)
        if s.turn is None or len(pts) <= s.turn:
            col = s.color if s.turn is None else s.color
            d.line(pts, fill=col + (a,), width=s.w, joint="curve")
        else:
            d.line(pts[:s.turn + 1], fill=s.color + (a,), width=s.w, joint="curve"); d.line(pts[s.turn:], fill=s.color2 + (a,), width=s.w, joint="curve")
        if s.dot:
            x, y = pts[-1]; col = s.color if s.turn is None or len(pts) <= s.turn else s.color2; r = s.w * 1.3
            d.ellipse([x - r, y - r, x + r, y + r], fill=col + (a,))
    def events(s): return [("whoosh", s.t0)]

class Chart(El):
    """gráfico de linha com eixos; vals por ano; peak = índice onde a linha vira vermelha"""
    def __init__(s, years, vals, t0, box=(220, 300, 1500, 880), d=3.0, vmax=None, vfmt="${:.0f}B", ysteps=4, peak=None, label=None, xticks=None, t1=None, note=None):
        s.years, s.vals, s.t0, s.box, s.d, s.t1, s.label, s.note = years, vals, t0, box, d, t1, label, note
        x0, y0, x1, y1 = box; vmax = vmax or max(vals) * 1.1; s.vmax = vmax
        pts = [(x0 + (x1 - x0) * (yy - years[0]) / (years[-1] - years[0]), y1 - (y1 - y0) * v / vmax) for yy, v in zip(years, vals)]
        s.line = Line(pts, t0 + .4, d=d, turn=peak, w=9); s.pts = pts; s.peak = peak
        ax = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); dd = ImageDraw.Draw(ax)
        for i in range(ysteps + 1):
            v = vmax * i / ysteps; yy = y1 - (y1 - y0) * i / ysteps
            dd.line([(x0, yy), (x1, yy)], fill=(40, 46, 60, 255), width=2); dd.text((x0 - 20, yy), vfmt.format(v), font=font(PM, 26), fill=GREY + (255,), anchor="rm")
        for yr in (xticks or [years[0], years[-1]]):
            xx = x0 + (x1 - x0) * (yr - years[0]) / (years[-1] - years[0]); dd.text((xx, y1 + 34), str(yr), font=font(PM, 26), fill=GREY + (255,), anchor="mm")
        if note: dd.text((x0, y1 + 80), note, font=font(PM, 20), fill=DIM + (255,))
        s.ax = ax
    def draw(s, c, t):
        a = ease((t - s.t0) / .4) * s.out_a(t)
        paste(c, s.ax, 0, 0, "lt", a)
        s.line.t1 = s.t1; s.line.draw(c, t)
        if s.peak is not None and t > s.line.t0 + s.line.d * (s.line.cum[s.peak] / s.line.cum[-1]):
            x, y = s.pts[s.peak]; d = ImageDraw.Draw(c); d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=GOLD + (int(255 * a),))
            d.text((x, y - 50), "PEAK", font=font(PB, 30), fill=GOLD + (int(255 * a),), anchor="mm")
    def events(s): return [("whoosh", s.t0 + .4)]

class Bars(El):
    """barras horizontais: rows = [(rótulo, valor, cor, texto_valor)]"""
    def __init__(s, rows, t0, x0=300, y0=360, w=1200, h=90, gap=150, vmax=None, dt=.5, t1=None, lsize=34):
        s.rows, s.t0, s.x0, s.y0, s.w, s.h, s.gap, s.dt, s.t1, s.lsize = rows, t0, x0, y0, w, h, gap, dt, t1, lsize; s.vmax = vmax or max(r[1] for r in rows)
    def draw(s, c, t):
        d = ImageDraw.Draw(c); a = s.out_a(t)
        for i, (lab, v, col, vt) in enumerate(s.rows):
            p = ease((t - s.t0 - i * s.dt) / .8)
            if p <= 0: continue
            y = s.y0 + i * s.gap; ww = max(6, s.w * v / s.vmax * p)
            d.text((s.x0, y - 30), lab, font=font(PB, s.lsize), fill=GREY + (int(255 * a),), anchor="ls")
            d.rectangle([s.x0, y, s.x0 + ww, y + s.h], fill=col + (int(255 * a),))
            d.text((s.x0 + ww + 24, y + s.h / 2), vt, font=font(AB, 54), fill=col + (int(255 * a * min(1, p * 2)),), anchor="lm")
    def events(s): return [("pop", s.t0 + i * s.dt) for i in range(len(s.rows))]

class Dots(El):
    """grade de pontos (pessoas, pixels...) que aparecem em sequência"""
    def __init__(s, n, t0, x0, y0, cols, r=8, step=22, color=PAPER, d=1.5, t1=None, hi=None, hicol=RED):
        s.n, s.t0, s.x0, s.y0, s.cols, s.r, s.step, s.color, s.d, s.t1, s.hi, s.hicol = n, t0, x0, y0, cols, r, step, color, d, t1, hi, hicol
    def draw(s, c, t):
        k = int(s.n * ease((t - s.t0) / s.d)); d = ImageDraw.Draw(c); a = int(255 * s.out_a(t))
        for i in range(k):
            x = s.x0 + (i % s.cols) * s.step; y = s.y0 + (i // s.cols) * s.step
            col = s.hicol if s.hi is not None and i < s.hi else s.color
            d.ellipse([x - s.r, y - s.r, x + s.r, y + s.r], fill=col + (a,))

class Timeline_(El):
    """régua de anos com marcos: marks = [(ano, rótulo, cor, t)]"""
    def __init__(s, y0, y1, t0, marks, x0=180, x1=1740, y=640, t1=None):
        s.ya, s.yb, s.t0, s.marks, s.x0, s.x1, s.y, s.t1 = y0, y1, t0, marks, x0, x1, y, t1
    def X(s, yr): return s.x0 + (s.x1 - s.x0) * (yr - s.ya) / (s.yb - s.ya)
    def draw(s, c, t):
        d = ImageDraw.Draw(c); a = int(255 * s.out_a(t)); p = ease((t - s.t0) / .8)
        d.line([(s.x0, s.y), (s.x0 + (s.x1 - s.x0) * p, s.y)], fill=GREY + (a,), width=4)
        for yr in range(int(math.ceil(s.ya / 10) * 10), s.yb + 1, 10):
            if s.X(yr) <= s.x0 + (s.x1 - s.x0) * p: d.line([(s.X(yr), s.y - 10), (s.X(yr), s.y + 10)], fill=GREY + (a,), width=3); d.text((s.X(yr), s.y + 40), str(yr), font=font(PM, 24), fill=DIM + (a,), anchor="mm")
        for i, (yr, lab, col, tm) in enumerate(s.marks):
            q = ease((t - tm) / .35)
            if q <= 0: continue
            x = s.X(yr); up = i % 2 == 0; yy = s.y - 70 if up else s.y + 110; aa = int(a * q)
            d.ellipse([x - 13, s.y - 13, x + 13, s.y + 13], fill=col + (aa,))
            d.line([(x, s.y), (x, yy + (30 if up else -30))], fill=col + (aa,), width=3)
            d.text((x, yy - 18 if up else yy + 20), str(yr), font=font(AB, 40), fill=col + (aa,), anchor="mm")
            d.text((x, yy + 22 if up else yy + 62), lab, font=font(PM, 24), fill=PAPER + (aa,), anchor="mm")
    def events(s): return [("whoosh", s.t0)] + [("pop", m[3]) for m in s.marks]

class Pic(El):
    """ilustração vetorial: kind em ICONS"""
    def __init__(s, kind, t0, x, y, sc=1.0, anim="pop", t1=None, col=None, rot=0):
        s.kind, s.t0, s.x, s.y, s.sc, s.anim, s.t1, s.rot = kind, t0, x, y, sc, anim, t1, rot; s.L = ICONS[kind](col)
    def draw(s, c, t):
        p = t - s.t0; sc = s.sc; al = s.out_a(t); x, y = s.x, s.y
        if s.anim == "pop": sc *= .6 + .4 * back(p / .35); al *= ease(p / .15)
        elif s.anim == "slide_u": y += 120 * (1 - ease(p / .5)); al *= ease(p / .3)
        elif s.anim == "slide_l": x -= 220 * (1 - ease(p / .5)); al *= ease(p / .3)
        elif s.anim == "slide_r": x += 220 * (1 - ease(p / .5)); al *= ease(p / .3)
        elif s.anim == "fade": al *= ease(p / .6)
        paste(c, s.L, x, y, "mm", al, sc, s.rot)
    def events(s): return [("pop", s.t0)]

class Flash(El):
    def __init__(s, t0, col=(255, 255, 255), d=.25): s.t0, s.col, s.d, s.t1 = t0, col, d, t0 + d
    def draw(s, c, t):
        a = int(200 * (1 - (t - s.t0) / s.d)); c.alpha_composite(Image.new("RGBA", c.size, s.col + (max(a, 0),)))

class Card(El):
    """documento/recorte: cabeçalho + corpo que pode ser digitado"""
    def __init__(s, head, body, t0, x, y, w=1000, h=520, t1=None, rot=-2, typed=True, cps=34, stampt=None, stamp_txt=None, kind="doc"):
        s.t0, s.x, s.y, s.t1, s.rot, s.typed, s.cps = t0, x, y, t1, rot, typed, cps
        s.head, s.body, s.w, s.h, s.kind = head, body, w, h, kind; s.stamp = Stamp(stamp_txt, stampt, 0, 0, 90, RED, -14) if stamp_txt else None
        s.base = s._base()
    def _base(s):
        im = Image.new("RGBA", (s.w, s.h), PAPER + (255,)); d = ImageDraw.Draw(im)
        if s.kind == "doc":
            d.rectangle([0, 0, s.w, 70], fill=(225, 218, 205, 255)); d.text((30, 35), s.head, font=font(PB, 28), fill=INK + (255,), anchor="lm")
        else:  # jornal
            d.text((s.w / 2, 50), s.head, font=font(DM, 54), fill=INK + (255,), anchor="mm"); d.line([(30, 95), (s.w - 30, 95)], fill=INK + (255,), width=3); d.line([(30, 103), (s.w - 30, 103)], fill=INK + (255,), width=1)
        return im
    def draw(s, c, t):
        p = t - s.t0; L = s.base.copy(); d = ImageDraw.Draw(L)
        txt = s.body if not s.typed else s.body[:int(max(0, p - .3) * s.cps)]
        if s.kind == "doc": d.multiline_text((40, 110), txt, font=font(PM, 34), fill=INK + (255,), spacing=14)
        else: d.multiline_text((s.w / 2, 140), txt, font=font(AB, 58), fill=INK + (255,), spacing=12, anchor="ma", align="center")
        sh = Image.new("RGBA", (L.width + 60, L.height + 60), (0, 0, 0, 0)); sh.paste((0, 0, 0, 120), (30, 40, 30 + L.width, 40 + L.height)); sh = sh.filter(ImageFilter.GaussianBlur(14))
        y = s.y + 120 * (1 - ease(p / .5)); al = ease(p / .3) * s.out_a(t)
        paste(c, sh, s.x, y + 10, "mm", al * .8, 1, s.rot); paste(c, L, s.x, y, "mm", al, 1, s.rot)
        if s.stamp and t >= s.stamp.t0: s.stamp.x, s.stamp.y = s.x + s.w * .22, y + s.h * .22; s.stamp.t1 = s.t1; s.stamp.draw(c, t)
    def events(s): return [("paper", s.t0)] + ([("type", s.t0 + .3)] if s.typed else []) + (s.stamp.events() if s.stamp else [])

# ---------------- ilustrações vetoriais (sem fotos: tudo desenhado no estilo do canal) ----------------
def _cv(w, h): im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); return im, ImageDraw.Draw(im)
def ic_film(col=None):
    im, d = _cv(560, 360); c = col or GOLD
    d.ellipse([10, 40, 290, 320], fill=(40, 44, 54, 255), outline=c + (255,), width=10); d.ellipse([110, 140, 190, 220], fill=INK + (255,), outline=c + (255,), width=6)
    for k in range(6):
        a = k * math.pi / 3; x, y = 150 + 80 * math.cos(a), 180 + 80 * math.sin(a); d.ellipse([x - 18, y - 18, x + 18, y + 18], fill=INK + (255,))
    d.rectangle([150, 250, 550, 320], fill=(60, 48, 30, 255))
    for x in range(170, 550, 34): d.rectangle([x, 256, x + 16, 268], fill=INK + (255,)); d.rectangle([x, 302, x + 16, 314], fill=INK + (255,))
    return im
def ic_camera75(col=None):  # a "torradeira" de 1975
    im, d = _cv(620, 420); c = col or GREY
    d.rounded_rectangle([40, 90, 580, 380], radius=24, fill=(52, 56, 66, 255), outline=(90, 96, 110, 255), width=6)
    d.rectangle([70, 120, 300, 350], fill=(36, 40, 48, 255))
    for y in range(140, 340, 26): d.line([(90, y), (280, y)], fill=(70, 120, 90, 255), width=6)  # placas de circuito
    d.ellipse([340, 150, 540, 350], fill=(20, 22, 28, 255), outline=GOLD + (255,), width=12); d.ellipse([400, 210, 480, 290], fill=(40, 60, 90, 255))
    d.rectangle([420, 50, 540, 95], fill=(70, 74, 84, 255)); d.rectangle([80, 60, 200, 92], fill=GOLD + (255,))
    return im
def ic_cassette(col=None):
    im, d = _cv(460, 300); d.rounded_rectangle([10, 10, 450, 290], radius=20, fill=(46, 50, 60, 255), outline=PAPER + (255,), width=6)
    d.rectangle([60, 50, 400, 150], fill=PAPER + (255,)); d.text((230, 100), "IMAGE 001", font=font(PB, 30), fill=INK + (255,), anchor="mm")
    for x in (140, 320): d.ellipse([x - 40, 170, x + 40, 250], fill=INK + (255,), outline=GREY + (255,), width=6)
    d.rectangle([140, 200, 320, 220], fill=(30, 30, 30, 255)); return im
def ic_phone(col=None):
    im, d = _cv(300, 560); d.rounded_rectangle([10, 10, 290, 550], radius=40, fill=(30, 34, 42, 255), outline=PAPER + (255,), width=8)
    d.rectangle([30, 70, 270, 480], fill=(40, 90, 120, 255)); d.ellipse([125, 495, 175, 540], outline=PAPER + (255,), width=5)
    for i in range(3):
        for j in range(4): d.rounded_rectangle([45 + i * 75, 90 + j * 95, 105 + i * 75, 150 + j * 95], radius=12, fill=[GREEN, GOLD, RED, PAPER][(i + j) % 4] + (255,))
    return im
def ic_dollar(col=None):
    im, d = _cv(300, 300); c = col or GREEN; d.ellipse([10, 10, 290, 290], fill=c + (255,)); d.text((150, 150), "$", font=font(AB, 190), fill=INK + (255,), anchor="mm"); return im
def ic_building(col=None):
    im, d = _cv(520, 520); c = col or GREY
    d.rectangle([60, 120, 460, 510], fill=(40, 44, 54, 255), outline=c + (255,), width=6); d.polygon([(40, 130), (260, 20), (480, 130)], fill=c + (255,))
    for i in range(5):
        for j in range(5): d.rectangle([95 + i * 72, 170 + j * 64, 135 + i * 72, 210 + j * 64], fill=(GOLD if (i * j) % 3 == 1 else (70, 76, 90)) + (255,))
    d.text((260, 92), "KODAK", font=font(AB, 40), fill=INK + (255,), anchor="mm"); return im
def ic_booth(col=None):  # cabine de pedágio
    im, d = _cv(620, 420); d.rectangle([60, 120, 230, 400], fill=(46, 50, 60, 255), outline=GOLD + (255,), width=6); d.rectangle([90, 160, 200, 250], fill=(60, 110, 140, 255))
    d.rectangle([40, 90, 250, 125], fill=GOLD + (255,)); d.text((145, 107), "TOLL", font=font(AB, 28), fill=INK + (255,), anchor="mm")
    for k in range(8): d.rectangle([230 + k * 46, 250, 230 + k * 46 + 46, 272], fill=(RED if k % 2 == 0 else PAPER) + (255,))
    d.line([(0, 405), (620, 405)], fill=GREY + (255,), width=6); return im
def ic_patent(col=None):
    im, d = _cv(420, 540); d.rectangle([10, 10, 410, 530], fill=PAPER + (255,)); d.text((210, 60), "U.S. PATENT", font=font(PB, 34), fill=INK + (255,), anchor="mm")
    for y in range(120, 480, 30): d.line([(40, y), (380 - (y * 7) % 90, y)], fill=(150, 150, 150, 255), width=6)
    d.ellipse([290, 410, 390, 510], outline=RED + (255,), width=6); return im
def ic_brownie(col=None):
    im, d = _cv(360, 360); d.rectangle([30, 60, 330, 340], fill=(70, 50, 36, 255), outline=(40, 28, 20, 255), width=8)
    d.ellipse([130, 150, 230, 250], fill=INK + (255,), outline=GOLD + (255,), width=8); d.rectangle([140, 20, 220, 60], fill=(40, 28, 20, 255))
    d.text((180, 300), "BROWNIE", font=font(PB, 28), fill=GOLD + (255,), anchor="mm"); return im
def ic_box1888(col=None):
    im, d = _cv(420, 360); d.rectangle([30, 40, 390, 330], fill=(40, 34, 30, 255), outline=(90, 70, 50, 255), width=8)
    d.ellipse([60, 120, 190, 250], fill=INK + (255,), outline=GOLD + (255,), width=8); d.text((290, 185), "KODAK", font=font(DM, 50), fill=GOLD + (255,), anchor="mm"); return im
def ic_tv(col=None):
    im, d = _cv(520, 440); d.rounded_rectangle([20, 20, 500, 360], radius=30, fill=(40, 44, 54, 255), outline=GREY + (255,), width=8)
    d.rectangle([60, 60, 460, 320], fill=(60, 60, 60, 255))
    for i in range(10):
        for j in range(7): g = 60 + ((i * 37 + j * 91) % 140); d.rectangle([60 + i * 40, 60 + j * 37, 100 + i * 40, 97 + j * 37], fill=(g, g, g, 255))
    d.line([(200, 360), (160, 430)], fill=GREY + (255,), width=10); d.line([(320, 360), (360, 430)], fill=GREY + (255,), width=10); return im
def ic_pill(col=None):
    im, d = _cv(420, 220); d.rounded_rectangle([10, 10, 410, 210], radius=100, fill=PAPER + (255,)); d.pieslice([10, 10, 210, 210], 90, 270, fill=RED + (255,)); d.rectangle([110, 10, 210, 210], fill=RED + (255,)); return im
def ic_flask(col=None):
    im, d = _cv(320, 420); d.polygon([(120, 20), (200, 20), (200, 160), (300, 400), (20, 400), (120, 160)], fill=(60, 110, 140, 255), outline=PAPER + (255,))
    d.polygon([(70, 290), (250, 290), (300, 400), (20, 400)], fill=GREEN + (255,)); return im
def ic_store(col=None):
    im, d = _cv(640, 460); B = (24, 60, 140); Y = (240, 196, 40)
    d.rectangle([20, 120, 620, 450], fill=(40, 44, 54, 255), outline=GREY + (255,), width=6); d.rectangle([20, 40, 620, 130], fill=B + (255,))
    d.text((320, 85), "VIDEO", font=font(AB, 60), fill=Y + (255,), anchor="mm")
    for x in (60, 250, 440): d.rectangle([x, 170, x + 140, 330], fill=(60, 110, 140, 255))
    d.rectangle([270, 340, 370, 450], fill=(30, 32, 40, 255)); d.rectangle([20, 440, 620, 452], fill=Y + (255,)); return im
def ic_dvd(col=None):
    im, d = _cv(360, 360); d.ellipse([10, 10, 350, 350], fill=(200, 205, 215, 255)); d.ellipse([40, 40, 320, 320], fill=(150, 170, 200, 255))
    d.ellipse([150, 150, 210, 210], fill=(0, 0, 0, 0)); d.ellipse([140, 140, 220, 220], outline=PAPER + (255,), width=6); d.arc([60, 60, 300, 300], 200, 250, fill=PAPER + (255,), width=10)
    im2 = Image.new("RGBA", im.size, (0, 0, 0, 0)); im2.paste(im, (0, 0), im); dd = ImageDraw.Draw(im2); dd.ellipse([160, 160, 200, 200], fill=(0, 0, 0, 0)); return im2
def ic_envelope(col=None):
    im, d = _cv(520, 340); c = col or RED; d.rectangle([10, 10, 510, 330], fill=c + (255,)); d.line([(10, 10), (260, 190), (510, 10)], fill=(150, 30, 20, 255), width=8)
    d.text((260, 270), "DVD BY MAIL", font=font(PB, 32), fill=PAPER + (255,), anchor="mm"); return im
def ic_kiosk(col=None):
    im, d = _cv(320, 560); c = col or RED; d.rounded_rectangle([20, 10, 300, 550], radius=16, fill=c + (255,)); d.rectangle([60, 80, 260, 230], fill=(30, 34, 42, 255))
    d.text((160, 155), "$1", font=font(AB, 90), fill=GOLD + (255,), anchor="mm"); d.rectangle([90, 280, 230, 300], fill=INK + (255,)); d.rectangle([60, 360, 260, 520], fill=(150, 30, 20, 255)); return im
def ic_play(col=None):
    im, d = _cv(560, 380); d.rounded_rectangle([10, 10, 550, 330], radius=24, fill=(30, 34, 42, 255), outline=PAPER + (255,), width=8)
    d.polygon([(230, 100), (230, 240), (350, 170)], fill=(col or RED) + (255,)); d.rectangle([200, 340, 360, 370], fill=GREY + (255,)); return im
def ic_clock(col=None):
    im, d = _cv(360, 360); c = col or RED; d.ellipse([10, 10, 350, 350], fill=(40, 44, 54, 255), outline=c + (255,), width=14)
    d.line([(180, 180), (180, 70)], fill=PAPER + (255,), width=12); d.line([(180, 180), (260, 220)], fill=PAPER + (255,), width=12); d.text((180, 290), "LATE", font=font(AB, 40), fill=c + (255,), anchor="mm"); return im
ICONS = {"film": ic_film, "camera75": ic_camera75, "cassette": ic_cassette, "phone": ic_phone, "dollar": ic_dollar, "building": ic_building, "booth": ic_booth,
         "patent": ic_patent, "brownie": ic_brownie, "box1888": ic_box1888, "tv": ic_tv, "pill": ic_pill, "flask": ic_flask, "store": ic_store, "dvd": ic_dvd, "envelope": ic_envelope, "kiosk": ic_kiosk, "play": ic_play, "clock": ic_clock}

# ---------------- cenas, câmera e transições ----------------
class Scene:
    def __init__(s, t0, items, bg="grid", cam=(1.0, 1.06), drift=(0, 0), trans="cut", header=None, shake=None):
        s.t0, s.items, s.bg, s.cam, s.drift, s.trans, s.header, s.shake = t0, items, bg, cam, drift, trans, header, shake

class Engine:
    def __init__(s, W=1920, H=1080, case="CASE #001 · KODAK", ticker=None, logo=True, safe=None):
        s.W, s.H, s.case, s.SC = W, H, case, []; s.ticker = ticker; s.logo = logo_layer(.62) if logo else None; s.bgc = {}
    def add(s, t0, items, **k): s.SC.append(Scene(t0, items, **k)); return s.SC[-1]
    def finalize(s, total):
        s.SC.sort(key=lambda x: x.t0); s.total = total
        for i, sc in enumerate(s.SC): sc.t1 = s.SC[i + 1].t0 if i + 1 < len(s.SC) else total
    def bg(s, kind):
        if kind not in s.bgc:
            if kind == "grid": s.bgc[kind] = grid_bg(s.W, s.H)
            elif kind == "paper": s.bgc[kind] = paper_bg(s.W, s.H)
            elif kind == "black": s.bgc[kind] = Image.new("RGB", (s.W, s.H), (6, 7, 10))
            elif kind == "red": s.bgc[kind] = grid_bg(s.W, s.H, col=(90, 30, 26), base=(70, 20, 18))
            elif kind == "green": s.bgc[kind] = grid_bg(s.W, s.H, col=(24, 70, 52), base=(12, 40, 30))
        return s.bgc[kind]
    def ticker_layer(s, t):
        if not s.ticker: return None
        if not hasattr(s, "_tk"):
            h = 56; f1, f2 = font(PB, 26), font(PM, 26); xx = 0; ops = []
            for n, v, up in s.ticker:
                ops.append(("t", xx, n, PAPER, f1)); xx += f1.getlength(n) + 12
                ops.append(("a", xx, up)); xx += 28
                ops.append(("t", xx, v, GREEN if up else RED, f2)); xx += f2.getlength(v) + 50
            tw = int(xx); strip = Image.new("RGBA", (tw * 2 + s.W, h), (8, 10, 14, 235)); d = ImageDraw.Draw(strip)
            for rep in range((tw * 2 + s.W) // tw + 1):
                o = rep * tw
                for op in ops:
                    if op[0] == "t": d.text((o + op[1], 28), op[2], font=op[4], fill=op[3], anchor="lm")
                    else:
                        x0 = o + op[1]; c = GREEN if op[2] else RED
                        d.polygon([(x0, 37), (x0 + 18, 37), (x0 + 9, 19)] if op[2] else [(x0, 19), (x0 + 18, 19), (x0 + 9, 37)], fill=c)
            s._tk = (strip, tw)
        strip, tw = s._tk; off = int(t * 70) % tw
        return strip.crop((off, 0, off + s.W, 56))
    def render_scene(s, sc, t):
        base = s.bg(sc.bg).convert("RGBA").copy()
        for it in sc.items:
            if it.alive(t): it.draw(base, t)
        if sc.header:
            paste(base, text_layer(sc.header, PB, 30 if s.W > s.H else 34, GOLD), 120 if s.W > s.H else 80, 80 if s.W > s.H else 200, "lt", ease((t - sc.t0) / .4))
        # câmera: zoom lento + deriva + tremor
        p = (t - sc.t0) / max(sc.t1 - sc.t0, .1); z = lerp(sc.cam[0], sc.cam[1], ease_io(p))
        dx, dy = sc.drift[0] * p, sc.drift[1] * p
        if sc.shake is not None and 0 <= t - sc.shake < .35:
            k = (1 - (t - sc.shake) / .35) * 14; dx += random.uniform(-k, k); dy += random.uniform(-k, k)
        for it in sc.items:  # carimbos tremem a câmera
            if isinstance(it, Stamp) and 0 <= t - it.t0 - .12 < .3:
                k = (1 - (t - it.t0 - .12) / .3) * 12; dx += random.uniform(-k, k); dy += random.uniform(-k, k)
        if dx or dy: z = max(z, 1.03)
        if z != 1.0 or dx or dy:
            w, h = s.W / z, s.H / z; cx = min(max(s.W / 2 + dx, w / 2), s.W - w / 2); cy = min(max(s.H / 2 + dy, h / 2), s.H - h / 2)
            base = base.resize((s.W, s.H), Image.BICUBIC, box=(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2))
        return base
    def frame(s, t):
        i = max(0, max((k for k, sc in enumerate(s.SC) if sc.t0 <= t), default=0))
        sc = s.SC[i]; im = s.render_scene(sc, t)
        # transição de entrada
        p = t - sc.t0
        if i > 0 and p < .3 and sc.trans != "cut":
            prev = s.render_scene(s.SC[i - 1], t)
            q = ease(p / .3)
            if sc.trans == "whip":
                off = int(s.W * q); m = Image.new("RGBA", (s.W, s.H)); m.paste(prev, (-off, 0)); m.paste(im, (s.W - off, 0))
                im = m.filter(ImageFilter.BoxBlur(int(18 * math.sin(math.pi * q)))) if q < .98 else im
            elif sc.trans == "glitch":
                if q < 1:
                    a = np.asarray(im if q > .5 else prev).copy(); k = int(30 * (1 - abs(q - .5) * 2))
                    a[..., 0] = np.roll(a[..., 0], k, 1); a[..., 2] = np.roll(a[..., 2], -k, 1)
                    for _ in range(6):
                        y = random.randrange(0, s.H - 40); a[y:y + 30] = np.roll(a[y:y + 30], random.randint(-80, 80), 1)
                    im = Image.fromarray(a)
            elif sc.trans == "fade":
                im = Image.blend(prev, im, q)
            elif sc.trans == "flash":
                im = Image.blend(im, Image.new("RGBA", im.size, (255, 255, 255, 255)), max(0, .8 * (1 - p / .3)))
        im = im.convert("RGB")
        if s.ticker:
            tl = s.ticker_layer(t); im.paste(tl, (0, s.H - 56), tl)
        if s.logo is not None:
            if sc.bg == "paper":
                if not hasattr(s, "_logo_d"): s._logo_d = logo_layer(.62, INK)
                lg = s._logo_d
            else: lg = s.logo
            im.paste(lg, (s.W - lg.width - 50, 40) if s.W > s.H else ((s.W - lg.width) // 2, 90), lg)
        return grain(im)
    def events(s):
        ev = []
        for sc in s.SC:
            if sc.trans in ("whip", "glitch"): ev.append(("whoosh", sc.t0))
            for it in sc.items:
                for k, t in it.events():
                    if sc.t0 - .05 <= t < sc.t1: ev.append((k, t))
        return sorted(ev, key=lambda x: x[1])

# ---------------- render em paralelo ----------------
_E = None
def _work(a):
    fps, out, rng_ = a
    for fi in rng_:
        p = f"{out}/f{fi:05d}.jpg"
        if os.path.exists(p): continue
        random.seed(fi); _E.frame(fi / fps).save(p, quality=90)
    return len(rng_)
def render(E, out, fps=24, procs=4, t0=0, t1=None):
    global _E; _E = E; os.makedirs(out, exist_ok=True)
    n0 = int(t0 * fps); n1 = int((t1 or E.total) * fps)
    chunks = [range(i, min(i + 48, n1)) for i in range(n0, n1, 48)]
    import multiprocessing as mp
    with mp.get_context("fork").Pool(procs) as pool:
        done = 0
        for k in pool.imap_unordered(_work, [(fps, out, c) for c in chunks]):
            done += k
            if done % 1200 < 48: print(f"  {done}/{n1 - n0} quadros", flush=True)
