# Bíblia em Mapas · motor de colagem v2 (câmera, sincronia por palavra, paleta, texto animado)
import sys, os, json, math, random, subprocess, re, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collib import *
import numpy as np

EP = os.path.dirname(os.path.abspath(__file__))
CUTD = EP + "/cut/"; SRCD = EP + "/src/"
GAP = 0.75

# ---------- paleta Babel ----------
LAPIS = (30, 58, 112); LAPIS_D = (20, 36, 72); GOLDB = (210, 166, 66); BRICK = (170, 94, 58); SAND = (226, 208, 170); STONE = (126, 122, 116)
CINZEL = "Cinzel%5Bwght%5D.ttf"; BEBAS = "BebasNeue-Regular.ttf"; PLAY = "PlayfairDisplay%5Bwght%5D.ttf"

def adur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)

def norm(w):
    w = unicodedata.normalize("NFKD", w.lower()); w = "".join(c for c in w if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]", "", w)

class Timeline:
    def __init__(s, blocks_file, audio_dir, start=0.6, tail=1.8, cps=15.6):
        s.BL = json.load(open(blocks_file)); s.BT = dict(s.BL); s.ORDER = [b for b, _ in s.BL]
        s.DUR, s.START, s.WORDS = {}, {}, {}
        t = start
        for b in s.ORDER:
            p = f"{audio_dir}/{b}.wav"; wj = f"{audio_dir}/{b}.words.json"
            s.DUR[b] = adur(p) if os.path.exists(p) else len(s.BT[b]) / cps
            if os.path.exists(wj): s.WORDS[b] = json.load(open(wj))
            s.START[b] = t; t += s.DUR[b] + GAP
        s.TOTAL = t - GAP + tail
        s.missing = []; s.fallback = []

    def A(s, b, word=None, nth=1, off=0.0):
        """instante em que `word` (uma ou mais palavras do texto) é dito no bloco b"""
        if word is None: return s.START[b] + off
        txt = s.BT[b]; i = -1
        for _ in range(nth):
            i = txt.find(word, i + 1)
            if i < 0: s.missing.append((b, word)); return s.START[b] + off
        if b in s.WORDS:
            # índice da palavra no texto -> procura sequência no whisper perto da posição esperada
            k = len(txt[:i].split()); toks = [norm(x) for x in word.split()][:3]; ws = s.WORDS[b]
            n = len(txt.split()); exp = k / max(n, 1) * len(ws)
            best = None
            for j in range(len(ws)):
                if norm(ws[j][0]) == toks[0] and all(j + q < len(ws) and norm(ws[j + q][0]) == toks[q] for q in range(1, len(toks))):
                    d = abs(j - exp)
                    if best is None or d < best[0]: best = (d, j)
            if best is not None and best[0] < max(12, .15 * len(ws)):
                return s.START[b] + ws[best[1]][1] + off
            # números: o Whisper escreve "6" onde o texto diz "seis"; ancora na 1ª palavra que não é número
            NUMW = {"um", "uma", "dois", "duas", "tres", "quatro", "cinco", "seis", "sete", "oito", "nove", "dez", "onze", "doze", "vinte", "trinta", "quarenta",
                    "cinquenta", "sessenta", "setenta", "oitenta", "noventa", "cem", "cento", "duzentos", "trezentos", "mil", "setecentos", "novecentos", "e"}
            full = [norm(x) for x in txt[i:].split()][:8]
            q0 = next((q for q, x in enumerate(full) if x and x not in NUMW), None)
            if q0 is not None and q0 > 0:
                tok = full[q0]; best = None
                for j in range(len(ws)):
                    if norm(ws[j][0]) == tok:
                        d = abs(j - exp)
                        if best is None or d < best[0]: best = (d, j)
                if best is not None and best[0] < max(12, .15 * len(ws)):
                    j = best[1]; jj = max(0, j - 1)
                    return s.START[b] + ws[jj][1] + off
            # nome que o Whisper escreveu diferente: procura palavra parecida
            import difflib
            best = None
            for j in range(len(ws)):
                r_ = difflib.SequenceMatcher(None, norm(ws[j][0]), toks[0]).ratio()
                if r_ > .7:
                    d = abs(j - exp)
                    if best is None or d < best[0]: best = (d, j)
            if best is not None and best[0] < max(12, .15 * len(ws)):
                return s.START[b] + ws[best[1]][1] + off
            s.fallback.append((b, word))
        return s.START[b] + 0.05 + s.DUR[b] * (i / len(txt)) + off

# ---------- caches / assets ----------
_cache = {}
def S(key, mw=None, mh=None):
    k = ("spr", key, mw, mh)
    if k in _cache: return _cache[k]
    fn, w0, h0 = SPR[key]
    im = sticker(CUTD + fn, mw or w0, mh or h0); _cache[k] = im; return im

SPR = {"plate": ("babel_plate.png", 520, 520), "brick": ("brick_neb.png", 760, 300), "cyl": ("cylinder_neb.png", 620, 420),
       "prism": ("prism.png", 520, 480), "flood": ("tab_flood.png", 520, 540), "gram": ("tab_gram.png", 440, 420),
       "vase": ("greek_vase.png", 460, 520), "gudea": ("gudea.png", 300, 440),
       "noah": ("noah_monaco.png", 520, 680), "dove": ("dove.png", 520, 420), "cast": ("cast.png", 760, 560), "atra": ("atra.png", 560, 600), "plate_noah": ("plate_noah.png", 540, 540)}

STY = {  # fonte, tamanho, texto, fundo
    "title": (ABRIL, 120, GOLDB, LAPIS_D), "big_lapis": (ABRIL, 96, CREAM, LAPIS), "big_gold": (ABRIL, 96, LAPIS_D, GOLDB),
    "big_dark": (ABRIL, 92, CREAM, (28, 24, 22)), "big_light": (ABRIL, 92, INK, CREAM), "big_brick": (ABRIL, 92, CREAM, BRICK),
    "huge_gold": (CINZEL, 170, GOLDB, LAPIS_D), "huge_light": (ABRIL, 170, INK, CREAM), "cin_gold": (CINZEL, 84, LAPIS_D, GOLDB),
    "cin_lapis": (CINZEL, 72, GOLDB, LAPIS), "cin_light": (CINZEL, 64, INK, CREAM),
    "mid_dark": (ABRIL, 64, CREAM, (28, 24, 22)), "mid_light": (ABRIL, 64, INK, CREAM), "mid_lapis": (ABRIL, 64, CREAM, LAPIS),
    "mid_gold": (ABRIL, 64, LAPIS_D, GOLDB), "mid_brick": (ABRIL, 64, CREAM, BRICK), "mid_red": (ABRIL, 64, CREAM, RED),
    "beb_dark": (BEBAS, 96, CREAM, (28, 24, 22)), "beb_gold": (BEBAS, 96, LAPIS_D, GOLDB), "beb_light": (BEBAS, 88, INK, CREAM),
    "beb_lapis": (BEBAS, 88, CREAM, LAPIS), "beb_red": (BEBAS, 88, CREAM, RED),
    "type": (TYPE, 42, INK, (244, 238, 220)), "type_dark": (TYPE, 46, CREAM, (28, 24, 22)), "type_lapis": (TYPE, 44, CREAM, LAPIS),
    "cap": (TYPE, 28, INK, (244, 238, 220)), "quote": (TYPE, 46, INK, (246, 240, 222)), "play": (PLAY, 60, INK, CREAM)}

def TG(text, sty):
    k = ("tag", text, sty)
    if k in _cache: return _cache[k]
    fn, sz, fg, bg = STY[sty]
    font = ImageFont.truetype(FON + fn, sz)
    pad = (26, 14) if sz < 60 else (34, 12)
    if text == "": text = " "
    if "\n" in text:
        lines = text.split("\n"); imgs = [text_img(l if l else " ", font, fg) for l in lines]
        w = max(i.width for i in imgs); lh = int(sz * 1.25)
        t_ = Image.new("RGBA", (w, lh * len(lines)), (0, 0, 0, 0))
        for j, i in enumerate(imgs): t_.alpha_composite(i, (0, j * lh))
        base = paper_tex(t_.width + 2 * pad[0], t_.height + 2 * pad[1], bg, abs(hash(text)) % 999, fibers=False).convert("RGBA")
        base.alpha_composite(t_, pad); im = shadow(torn(base, amp=4, rim=4, seed=abs(hash(text)) % 997), off=(4, 6), blur=5, op=.35)
    else:
        im = tag(text, font, fg, bg, padx=pad[0], pady=pad[1], seed=abs(hash(text)) % 997)
    _cache[k] = im; return im

def TGtype(text, sty, n):
    """texto datilografado: mostra os n primeiros caracteres, mas mantém o papel do tamanho final"""
    k = ("tt", text, sty, n)
    if k in _cache: return _cache[k]
    full = TG(text, sty)
    if n >= len(text): return full
    fn, sz, fg, bg = STY[sty]; font = ImageFont.truetype(FON + fn, sz)
    pad = (26, 14) if sz < 60 else (34, 12)
    # papel vazio + texto parcial
    lines = text.split("\n"); out_lines = []; rem = n
    for l in lines:
        out_lines.append(l[:max(rem, 0)]); rem -= len(l) + 1
    lh = int(sz * 1.25) if len(lines) > 1 else None
    ref = text_img(max(lines, key=len), font, fg)
    w = ref.width; h = (lh * len(lines)) if lh else ref.height
    base = paper_tex(w + 2 * pad[0], h + 2 * pad[1], bg, abs(hash(text)) % 999, fibers=False).convert("RGBA")
    for j, l in enumerate(out_lines):
        if l.strip(): base.alpha_composite(text_img(l, font, fg), (pad[0], pad[1] + (j * lh if lh else 0)))
    im = shadow(torn(base, amp=4, rim=4, seed=abs(hash(text)) % 997), off=(4, 6), blur=5, op=.35)
    if len(_cache) < 6000: _cache[k] = im
    return im

def MK(text, size=80, color=RED):
    k = ("mk", text, size, color)
    if k not in _cache: _cache[k] = text_img(text, F(MARK, size), color)
    return _cache[k]

PANELS = {}
def panel(key, w, h, seed, mode, crop=None, center=(.5, .45)):
    k = ("panel", key, w, h, mode, crop)
    if k in _cache: return _cache[k]
    im = Image.open(SRCD + key).convert("RGB")
    if crop: im = im.crop((int(im.width * crop[0]), int(im.height * crop[1]), int(im.width * crop[2]), int(im.height * crop[3])))
    im = ImageOps.fit(im, (w, h), Image.LANCZOS, centering=center)
    if mode == "lapis":
        ht = halftone(im, 9, LAPIS_D, (226, 222, 204)); im = Image.blend(Image.blend(im, ImageOps.grayscale(im).convert("RGB"), .7), ht, .7)
    elif mode == "sepia":
        im = tint(ImageOps.autocontrast(im, cutoff=1), (58, 38, 24), (232, 214, 180))
    elif mode == "photo":
        im = tint(ImageOps.autocontrast(ImageOps.grayscale(im).convert("RGB"), cutoff=1), (40, 34, 30), (238, 228, 206))
    elif mode == "color":
        im = ImageOps.autocontrast(im, cutoff=.5)
    out = shadow(torn(im, amp=7, rim=7, seed=seed), off=(9, 12), blur=10); _cache[k] = out; return out

def bgimg(kind):
    k = ("bg", kind)
    if k not in _cache:
        col = {"paper": None, "black": (28, 24, 22), "lapis": LAPIS, "lapis_d": LAPIS_D, "terra": (178, 78, 46), "sand": SAND,
               "brick": BRICK, "sky": (196, 214, 222)}[kind]
        _cache[k] = BG if col is None else paper_tex(W, H, col, 20 + len(kind), fibers=kind in ("sand",))
        if kind == "sky":
            g = Image.new("RGB", (W, H)); d = ImageDraw.Draw(g)
            for y in range(H):
                u = y / H; c = tuple(int(a + (b_ - a) * u) for a, b_ in zip((120, 160, 196), (238, 226, 200))); d.line([(0, y), (W, y)], fill=c)
            _cache[k] = Image.blend(g, _cache[k], .35)
    return _cache[k]

# ---------- desenhos próprios ----------
def brick_tex(w, h, col=BRICK, seed=1, bw=46, bh=20):
    im = paper_tex(w, h, col, seed, fibers=False).convert("RGBA"); d = ImageDraw.Draw(im)
    dark = tuple(max(0, c - 55) for c in col) + (150,)
    for r_, y in enumerate(range(0, h, bh)):
        d.line([(0, y), (w, y)], fill=dark, width=2)
        off = (bw // 2) * (r_ % 2)
        for x in range(-off, w, bw): d.line([(x, y), (x, y + bh)], fill=dark, width=2)
    return im

def stele_img():
    k = ("stele",)
    if k in _cache: return _cache[k]
    w, h = 640, 900
    m = Image.new("L", (w, h), 0); dm = ImageDraw.Draw(m)
    dm.rounded_rectangle([0, 0, w, h], radius=40, fill=255); dm.ellipse([0, -120, w, 260], fill=255)
    stone = paper_tex(w, h, (52, 50, 48), 31, fibers=False).convert("RGBA"); stone.putalpha(m)
    d = ImageDraw.Draw(stone)
    # zigurate gravado (linhas claras) à direita
    L = (214, 204, 182, 255); x0, yb = 330, 700
    for i in range(6):
        ww = 260 - i * 38; hh = 70; y = yb - i * hh
        d.rectangle([x0 + (260 - ww) / 2, y - hh, x0 + (260 + ww) / 2, y], outline=L, width=5)
    d.line([(x0 + 130, yb), (x0 + 130, yb - 6 * 70)], fill=L, width=3)
    # rei (gudea gravado) à esquerda
    g = Image.open(CUTD + "gudea.png").convert("RGBA"); g.thumbnail((230, 560))
    e = ImageOps.grayscale(g).filter(ImageFilter.FIND_EDGES).point(lambda v: 255 if v > 22 else 0).filter(ImageFilter.MaxFilter(3))
    a = ImageChops.multiply(e, g.getchannel("A"))
    lay = Image.new("RGBA", g.size, L); lay.putalpha(a); stone.alpha_composite(lay, (60, yb - g.height))
    # linhas de inscrição
    r = random.Random(3)
    for row in range(4):
        y = 760 + row * 30
        for x in range(60, 580, 18):
            if r.random() < .8: d.line([(x, y), (x + r.randint(6, 12), y + r.randint(-4, 8))], fill=(170, 160, 140, 255), width=3)
    out = shadow(stone, off=(14, 18), blur=16, op=.5); _cache[k] = out; return out

def zig_layer(i, n, wmax, hh, col):
    k = ("zl", i, n, wmax, hh, col)
    if k not in _cache:
        ww = int(wmax * (1 - i * 0.62 / max(n - 1, 1)))
        _cache[k] = brick_tex(ww, hh, col, seed=40 + i)
    return _cache[k]

def draw_zig(c, x, yb, wmax, n, pr, hh=70, col=BRICK, stairs=0.0, shrine=False, solid=False, t=0, t0=0):
    """zigurate montado camada por camada; pr = número de camadas visíveis (float)"""
    full = int(pr); frac = pr - full
    for i in range(min(n, full + 1)):
        lay = zig_layer(i, n, wmax, hh, col)
        if i == full:
            if frac <= 0.05: break
            drop = (1 - ease(frac)) * -260
        else: drop = 0
        y = yb - (i + 1) * hh + drop
        c.alpha_composite(shadow(lay, off=(5, 7), blur=5, op=.3), (int(x - lay.width / 2), int(y)))
        if solid:
            k = ("hatch", i, n, wmax, hh, col)
            if k not in _cache:
                hl = Image.new("RGBA", lay.size, (0, 0, 0, 0)); d = ImageDraw.Draw(hl)
                for s_ in range(-lay.height, lay.width, 22): d.line([(s_, lay.height), (s_ + lay.height, 0)], fill=(60, 34, 22, 130), width=3)
                a_ = np.minimum(np.asarray(hl.split()[3]), np.asarray(lay.split()[3])); hl.putalpha(Image.fromarray(a_))
                _cache[k] = hl
            c.alpha_composite(_cache[k], (int(x - lay.width / 2), int(y)))
    if stairs > 0 and full >= n:
        top = yb - n * hh; pts = [(x, yb), (x, top)]
        draw_stroke(c, pts, stairs, (244, 236, 214), 16)
        for q in range(int(stairs * 14)):
            yy_ = yb - q * (yb - top) / 14; ImageDraw.Draw(c).line([(x - 26, yy_), (x + 26, yy_)], fill=(120, 70, 44, 230), width=3)
    if shrine and full >= n:
        top = yb - n * hh; s = pop(t, t0) if t0 else 1
        if s > 0:
            w_, h_ = int(110 * s), int(80 * s)
            ImageDraw.Draw(c).rectangle([x - w_ / 2, top - h_, x + w_ / 2, top], fill=LAPIS + (255,), outline=GOLDB + (255,), width=5)

def drop_img():
    k = ("drop",)
    if k not in _cache:
        im = Image.new("RGBA", (120, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.ellipse([10, 50, 110, 160], fill=(24, 20, 18, 255)); d.polygon([(60, 0), (18, 85), (102, 85)], fill=(24, 20, 18, 255))
        d.ellipse([34, 80, 52, 110], fill=(120, 120, 120, 200)); _cache[k] = shadow(im)
    return _cache[k]

LOGO = "/mnt/project-files/biblia-em-mapas/logo-perfil.png"
def logo_img():
    k = ("logo",)
    if k not in _cache:
        lg = Image.open(LOGO).convert("RGBA"); lg.thumbnail((380, 380)); _cache[k] = shadow(lg)
    return _cache[k]


# ---------- elementos v3 ----------
def stamp_img(text, color, size):
    k = ("stamp", text, color, size)
    if k in _cache: return _cache[k]
    font = ImageFont.truetype(FON + BEBAS, size); ti = text_img(text, font, color)
    pw, ph = ti.width + 70, ti.height + 50
    im = Image.new("RGBA", (pw, ph), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([6, 6, pw - 6, ph - 6], radius=14, outline=color + (255,), width=9)
    d.rounded_rectangle([20, 20, pw - 20, ph - 20], radius=8, outline=color + (255,), width=3)
    im.alpha_composite(ti, (35, 25 - int(size * .08)))
    n = blur_noise(ph, pw, 3, abs(hash(text)) % 99); m = (np.asarray(im.getchannel("A")).astype(np.float32) * np.clip(.35 + n * 1.1, 0, 1))
    im.putalpha(Image.fromarray(m.astype(np.uint8))); _cache[k] = im; return im

def news_img(head, sub, date, w):
    k = ("news", head, sub, date, w)
    if k in _cache: return _cache[k]
    r = random.Random(hash(head) & 0xffff); h = int(w * 1.05)
    im = paper_tex(w, h, (232, 224, 204), 77, fibers=False).convert("RGBA"); d = ImageDraw.Draw(im)
    ink = (34, 30, 28, 255); m = 36
    mast = ImageFont.truetype(FON + PLAY, 64); fd = ImageFont.truetype(FON + TYPE, 22)
    mt = text_img("NOTÍCIAS DE LONDRES", mast, (34, 30, 28)); mt = mt.resize((w - 2 * m, int(mt.height * (w - 2 * m) / mt.width * .55)))
    im.alpha_composite(mt, (m, 26)); y = 30 + mt.height + 10
    d.line([(m, y), (w - m, y)], fill=ink, width=3); d.line([(m, y + 8), (w - m, y + 8)], fill=ink, width=1)
    if date: im.alpha_composite(text_img(date, fd, (34, 30, 28)), (m, y + 14))
    y += 50; d.line([(m, y), (w - m, y)], fill=ink, width=1); y += 18
    hf = ImageFont.truetype(FON + ABRIL, 58)
    for ln in head.split("\n"):
        ti = text_img(ln, hf, (24, 20, 18)); ti = ti.resize((min(ti.width, w - 2 * m), int(ti.height * min(1, (w - 2 * m) / ti.width))))
        im.alpha_composite(ti, ((w - ti.width) // 2, y)); y += ti.height + 8
    if sub:
        sf = ImageFont.truetype(FON + PLAY, 30); ti = text_img(sub, sf, (60, 54, 48)); ti = ti.resize((min(ti.width, w - 2 * m), int(ti.height * min(1, (w - 2 * m) / ti.width))))
        im.alpha_composite(ti, ((w - ti.width) // 2, y + 6)); y += ti.height + 26
    d.line([(m, y), (w - m, y)], fill=ink, width=2); y += 20
    cols = 3; cw = (w - 2 * m - (cols - 1) * 24) / cols
    for c_ in range(cols):
        x0 = m + c_ * (cw + 24); yy = y
        while yy < h - 40:
            ww = cw * (r.uniform(.55, 1) if r.random() < .15 else 1)
            d.line([(x0, yy), (x0 + ww, yy)], fill=(90, 84, 76, 170), width=7); yy += 17
            if r.random() < .06: yy += 14
        if c_ < cols - 1: d.line([(x0 + cw + 12, y), (x0 + cw + 12, h - 40)], fill=(90, 84, 76, 200), width=1)
    out = shadow(torn(im, amp=8, rim=6, seed=31), off=(10, 14), blur=12); _cache[k] = out; return out

def icon_img(kind, col):
    k = ("icon", kind, col)
    if k in _cache: return _cache[k]
    S_ = 300; im = Image.new("RGBA", (S_, S_), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = col + (255,)
    if kind == "boat":
        d.polygon([(10, 170), (290, 170), (250, 240), (50, 240)], fill=c); d.rectangle([90, 110, 210, 170], fill=c); d.polygon([(80, 110), (150, 70), (220, 110)], fill=c)
    elif kind == "mountain":
        d.polygon([(0, 260), (120, 60), (180, 150), (215, 105), (300, 260)], fill=c); d.polygon([(95, 105), (120, 60), (145, 105), (130, 95), (115, 110)], fill=CREAM + (255,))
    elif kind == "cloud":
        for (x, y, r_) in [(90, 150, 60), (150, 120, 75), (215, 150, 58), (150, 170, 60)]: d.ellipse([x - r_, y - r_, x + r_, y + r_], fill=c)
        for i in range(5): d.line([(70 + i * 40, 230), (55 + i * 40, 290)], fill=BLUE + (255,), width=10)
    elif kind == "wave":
        for j in range(3):
            pts = [(x, 100 + j * 60 + 22 * math.sin(x / 30)) for x in range(0, 301, 6)]; d.line(pts, fill=c, width=16)
    elif kind == "person":
        d.ellipse([110, 20, 190, 100], fill=c); d.rounded_rectangle([90, 110, 210, 290], radius=40, fill=c)
    elif kind == "tablet":
        d.rounded_rectangle([60, 20, 240, 280], radius=26, fill=c)
        for y in range(60, 260, 28):
            for x in range(85, 215, 22): d.line([(x, y), (x + 10, y + 6)], fill=CREAM + (220,), width=4)
    elif kind == "temple":
        d.polygon([(30, 100), (150, 30), (270, 100)], fill=c); d.rectangle([40, 250, 260, 280], fill=c)
        for x in (60, 115, 170, 225): d.rectangle([x, 110, x + 20, 245], fill=c)
    elif kind == "star":
        pts = []
        for i_ in range(10):
            a_ = -math.pi / 2 + i_ * math.pi / 5; r_ = 140 if i_ % 2 == 0 else 58; pts.append((150 + r_ * math.cos(a_), 150 + r_ * math.sin(a_)))
        d.polygon(pts, fill=c)
    elif kind == "baby":
        d.ellipse([40, 120, 260, 230], fill=c); d.ellipse([190, 95, 280, 185], fill=c); d.rectangle([20, 225, 280, 245], fill=c)
    elif kind == "sheep":
        for (x, y, r_) in [(110, 140, 55), (165, 125, 60), (210, 150, 50), (150, 170, 55)]: d.ellipse([x - r_, y - r_, x + r_, y + r_], fill=c)
        d.ellipse([220, 100, 290, 160], fill=INK + (255,))
        for x in (110, 150, 190, 225): d.rectangle([x, 200, x + 14, 270], fill=INK + (255,))
    elif kind == "gift":
        d.rectangle([50, 120, 250, 280], fill=c); d.rectangle([35, 90, 265, 130], fill=c); d.rectangle([140, 90, 160, 280], fill=GOLDB + (255,))
        d.ellipse([95, 40, 150, 95], outline=GOLDB + (255,), width=12); d.ellipse([150, 40, 205, 95], outline=GOLDB + (255,), width=12)
    elif kind == "scroll":
        d.rectangle([60, 60, 240, 240], fill=c); d.ellipse([40, 40, 80, 260], fill=c); d.ellipse([220, 40, 260, 260], fill=c)
        for y in range(90, 220, 26): d.line([(90, y), (210, y)], fill=CREAM + (230,), width=6)
    elif kind == "crown":
        d.polygon([(40, 220), (40, 90), (100, 150), (150, 60), (200, 150), (260, 90), (260, 220)], fill=c)
    out = shadow(torn(paper_tex(S_, S_, CREAM, 3, fibers=False).convert("RGBA"), amp=0, rim=0) if False else im, off=(5, 7), blur=5, op=.3)
    _cache[k] = out; return out

def pin_img(col):
    k = ("pin", col)
    if k not in _cache:
        im = Image.new("RGBA", (90, 130), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.ellipse([5, 5, 85, 85], fill=col + (255,)); d.polygon([(12, 62), (78, 62), (45, 128)], fill=col + (255,)); d.ellipse([28, 28, 62, 62], fill=CREAM + (255,))
        _cache[k] = shadow(im, off=(6, 8), blur=6)
    return _cache[k]

VIDD = EP + "/vid/"
def vid_frame(key, i, w, h, mode, seed):
    fr = sorted(os.listdir(VIDD + key)); f_ = fr[int(i) % len(fr)]
    k = ("vid", key, f_, w, h, mode)
    if k in _cache: return _cache[k]
    im = ImageOps.fit(Image.open(VIDD + key + "/" + f_).convert("RGB"), (w, h), Image.LANCZOS)
    if mode == "sepia": im = tint(ImageOps.autocontrast(ImageOps.grayscale(im).convert("RGB"), cutoff=1), (40, 30, 22), (236, 220, 190))
    elif mode == "lapis": im = tint(ImageOps.autocontrast(ImageOps.grayscale(im).convert("RGB"), cutoff=1), LAPIS_D, (220, 226, 230))
    out = shadow(torn(im, amp=7, rim=7, seed=seed), off=(9, 12), blur=10)
    if len(_cache) < 6000: _cache[k] = out
    return out

def back_img(bgk, key, mode, alpha, crop):
    k = ("back", bgk, key, mode, alpha, crop)
    if k in _cache: return _cache[k]
    base = bgimg(bgk).convert("RGB")
    im = Image.open(SRCD + key).convert("RGB")
    if crop: im = im.crop((int(im.width * crop[0]), int(im.height * crop[1]), int(im.width * crop[2]), int(im.height * crop[3])))
    im = ImageOps.fit(im, (W, H), Image.LANCZOS)
    g = ImageOps.autocontrast(ImageOps.grayscale(im), cutoff=1)
    col = base.resize((1, 1), Image.BOX).getpixel((0, 0)); lum = sum(col) / 3
    if mode == "ht":
        dark = tuple(max(0, c - 70) for c in col) if lum > 110 else tuple(min(255, c + 90) for c in col)
        im = halftone(g.convert("RGB"), 8, dark, col)
    else:
        dark = tuple(max(0, c - 90) for c in col) if lum > 110 else tuple(min(255, c + 110) for c in col)
        im = tint(g.convert("RGB"), dark, col)
    out = Image.blend(base, im, alpha).convert("RGBA"); _cache[k] = out; return out

def deco_layer(seed, bgk):
    k = ("deco", seed, bgk)
    if k in _cache: return _cache[k]
    r = random.Random(seed * 13 + 5); L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dark = bgk in ("black", "lapis", "lapis_d", "terra", "brick")
    cols = [(214, 196, 160), (196, 170, 130), (236, 228, 210)] if not dark else [(46, 70, 120), (60, 50, 44), (140, 70, 44)]
    for q in range(2):
        w_, h_ = r.randint(300, 620), r.randint(140, 300)
        strip = shadow(torn(paper_tex(w_, h_, r.choice(cols), r.randint(1, 99), fibers=True).convert("RGBA"), amp=6, rim=4, seed=r.randint(1, 99)), off=(5, 7), blur=6, op=.25)
        strip = strip.rotate(r.uniform(-14, 14), Image.BICUBIC, expand=True)
        corner = r.choice([(0, 0), (W, 0), (0, H), (W, H)]) if q == 0 else r.choice([(W / 2, 0), (W / 2, H), (0, H / 2), (W, H / 2)])
        x = corner[0] + r.uniform(-140, 140) - strip.width / 2 + (strip.width * .25 if corner[0] == 0 else -strip.width * .25 if corner[0] == W else 0)
        y = corner[1] + r.uniform(-60, 60) - strip.height / 2 + (strip.height * .2 if corner[1] == 0 else -strip.height * .2 if corner[1] == H else 0)
        paste_clip(L, strip, int(x), int(y))
    d = ImageDraw.Draw(L); lc = (40, 34, 30, 110) if not dark else (230, 220, 200, 70)
    for q in range(r.randint(1, 2)):  # marcas de registro
        x, y = r.choice([(90, 90), (W - 90, 90), (90, H - 90), (W - 90, H - 90)])
        d.ellipse([x - 18, y - 18, x + 18, y + 18], outline=lc, width=2); d.line([(x - 30, y), (x + 30, y)], fill=lc, width=2); d.line([(x, y - 30), (x, y + 30)], fill=lc, width=2)
    fnt = ImageFont.truetype(FON + TYPE, 20)
    lab = r.choice(["fig. %d" % r.randint(2, 40), "pl. %s" % r.choice(["IV", "VII", "XI", "XII"]), "nº %d" % r.randint(10, 990), "ARQUIVO", "ref. %d-%s" % (r.randint(10, 99), r.choice("ABCK"))])
    d.text((r.choice([140, W - 300]), r.choice([60, H - 80])), lab, font=fnt, fill=lc)
    p = TAPES[r.randint(0, 5)].rotate(r.uniform(-50, 50), expand=True); paste_clip(L, p, int(r.uniform(200, W - 300)), r.choice([-10, H - 50]))
    _cache[k] = L; return L

SAFEZ = 1.09
TAPES = [tape(150 + i * 8, 44, seed=60 + i) for i in range(6)]

# ---------- DSL ----------
class Shot:
    def __init__(s, t0, bg="paper", items=(), mapv=None, z=(1.0, 1.08), focus=None, cam=None, drift=None, trans=None, shake=None, focus2=None, back=None, deco=True):
        s.t0, s.bg, s.items, s.mapv, s.z, s.focus = t0, bg, list(items), mapv, z, focus
        s.cam = cam; s.drift = drift; s.trans = trans; s.shake = shake; s.focus2 = focus2; s.back = back; s.deco = deco

def it(kind, t0, **p): return (kind, t0, p)
def spr(key, x, y, t0, anim="pop", rot=0, sc=1.0, t1=None, geo=False, dep=1.0, mw=None, mh=None):
    return it("spr", t0, key=key, x=x, y=y, anim=anim, rot=rot, sc=sc, t1=t1, geo=geo, dep=dep, mw=mw, mh=mh)
def tg(text, sty, x, y, t0, anim="pop", rot=0, sc=1.0, t1=None, geo=False, dep=1.3, cps=26):
    return it("tag", t0, text=text, sty=sty, x=x, y=y, anim=anim, rot=rot, sc=sc, t1=t1, geo=geo, dep=dep, cps=cps)
def mk(text, x, y, t0, size=80, color=RED, rot=-5, geo=False, t1=None):
    return it("mk", t0, text=text, x=x, y=y, size=size, color=color, rot=rot, geo=geo, t1=t1, dep=1.4)
def ell(x, y, rx, ry, t0, d=.5, color=RED, w=11, seed=1, geo=False):
    return it("ell", t0, x=x, y=y, rx=rx, ry=ry, d=d, color=color, w=w, seed=seed, geo=geo)
def line(pts, t0, d=.4, color=RED, w=9, geo=False, dash=False):
    return it("line", t0, pts=pts, d=d, color=color, w=w, geo=geo, dash=dash)
def arrow(pts, t0, d=.6, color=RED, w=14, geo=False):
    return it("arrow", t0, pts=pts, d=d, color=color, w=w, geo=geo)
def dot(name, t0, label=None, dx=40, dy=48, r=14, col=INK):
    return it("dot", t0, name=name, label=name if label is None else label, dx=dx, dy=dy, r=r, col=col)
def river(t0, d=1.5, names=("Euphrates", "Tigris")): return it("river", t0, d=d, names=names)
def pnl(key, x, y, w, h, t0, mode, seed=5, anim="pop", rot=0, zoom=0.0, crop=None, center=(.5, .45), dep=0.4, t1=None):
    return it("pnl", t0, key=key, x=x, y=y, w=w, h=h, mode=mode, seed=seed, anim=anim, rot=rot, zoom=zoom, crop=crop, center=center, dep=dep, t1=t1)
def tape_(x, y, t0, rot=-30, i=0): return it("tape", t0, x=x, y=y, rot=rot, i=i)
def xmark(x, y, t0, s=110): return it("x", t0, x=x, y=y, s=s)
def check(x, y, t0, s=46, color=(40, 140, 70)): return it("check", t0, x=x, y=y, s=s, color=color)
def ruler(y, t0, x0=200, x1=1720, a0=3000, a1=0, step=500, suf=" a.C."): return it("ruler", t0, y=y, x0=x0, x1=x1, a0=a0, a1=a1, step=step, suf=suf)
def band(rul, ya0, ya1, y, h, t0, color, label=None, ly=0): return it("band", t0, rul=rul, ya0=ya0, ya1=ya1, y=y, h=h, color=color, label=label, ly=ly)
def zig(x, yb, wmax, n, t0, dt=.35, hh=70, col=BRICK, stairs_t=None, shrine_t=None, solid=False, t1=None):
    return it("zig", t0, x=x, yb=yb, wmax=wmax, n=n, dt=dt, hh=hh, col=col, stairs_t=stairs_t, shrine_t=shrine_t, solid=solid, t1=t1)
def stele(x, y, t0, sc=1.0, anim="pop"): return it("stele", t0, x=x, y=y, sc=sc, anim=anim, dep=.6)
def dropf(x, y0, y1, t0, d=1.0): return it("drop", t0, x=x, y0=y0, y1=y1, d=d)
def water(x0, y0, x1, y1, t0, d=2.0, col=(70, 120, 170)): return it("water", t0, x0=x0, y0=y0, x1=x1, y1=y1, d=d, col=col)
def rect(x0, y0, x1, y1, t0, d=.8, color=INK, w=8): return it("rect", t0, x0=x0, y0=y0, x1=x1, y1=y1, d=d, color=color, w=w)
def logo(x, y, t0): return it("logo", t0, x=x, y=y)
def geo_text(text, lon, lat, t0, rot=0, size=92, col=(60, 48, 38)): return it("geo_text", t0, text=text, lon=lon, lat=lat, rot=rot, size=size, col=col)
def scatter(origin, dests, t0, d=.9, color=RED): return it("scatter", t0, origin=origin, dests=dests, d=d, color=color)
def flash(t0, col=(255, 255, 255), d=.25): return it("flash", t0, col=col, d=d)
def stamp(text, x, y, t0, color=RED, rot=-8, size=110, t1=None): return it("stamp", t0, text=text, x=x, y=y, color=color, rot=rot, size=size, t1=t1)
def news(x, y, t0, head, sub="", date="", w=820, rot=-3, anim="slide_u", sc=1.0, t1=None): return it("news", t0, x=x, y=y, head=head, sub=sub, date=date, w=w, rot=rot, anim=anim, sc=sc, t1=t1, dep=.5)
def counter(a, b, fmt, sty, x, y, t0, d=1.2, rot=0, sc=1.0): return it("counter", t0, a=a, b=b, fmt=fmt, sty=sty, x=x, y=y, d=d, rot=rot, sc=sc)
def hl(x0, x1, y, t0, d=.35, h=70, col=(250, 214, 60)): return it("hl", t0, x0=x0, x1=x1, y=y, d=d, h=h, col=col)
def lens(x, y, r, sx, sy, t0, mag=2.2, t1=None): return it("lens", t0, x=x, y=y, r=r, sx=sx, sy=sy, mag=mag, t1=t1)
def bars(rows, x0, y0, t0, scale=4.0, gap=150, h=70, dt=.5): return it("bars", t0, rows=rows, x0=x0, y0=y0, scale=scale, gap=gap, h=h, dt=dt)
def pin(name, t0, label=None, col=RED, dx=0, dy=-150, size=56): return it("pin", t0, name=name, label=name if label is None else label, col=col, dx=dx, dy=dy, size=size)
def icon(kind, x, y, t0, s=1.0, col=INK, anim="pop", rot=0, t1=None): return it("icon", t0, ik=kind, x=x, y=y, s=s, col=col, anim=anim, rot=rot, t1=t1)
def rain(t0, d=99, n=90, col=(60, 80, 110), t1=None): return it("rain", t0, d=d, n=n, col=col, t1=t1)
def vid(key, x, y, w, h, t0, mode="sepia", seed=5, rot=0, t1=None, speed=1.0): return it("vid", t0, key=key, x=x, y=y, w=w, h=h, mode=mode, seed=seed, rot=rot, t1=t1, speed=speed)

def anim_xy(anim, t, t0, x, y):
    if anim == "slide_l": return slide(t, t0, .4, -600, x), y, 1.0
    if anim == "slide_r": return slide(t, t0, .4, W + 600, x), y, 1.0
    if anim == "slide_u": return x, slide(t, t0, .45, H + 600, y), 1.0
    if anim == "slide_d": return x, slide(t, t0, .35, -600, y), 1.0
    if anim in ("pop", "type"): return x, y, pop(t, t0)
    if anim == "drop": return x, slide(t, t0, .3, y - 160, y), 1.0
    if anim == "slam": return x, y, 1 + .7 * (1 - ease((t - t0) / .17))
    if anim == "grow": return x, y, .2 + .8 * ease((t - t0) / .5)
    return x, y, 1.0

class Engine:
    def __init__(s, TL, VIEWS, GEO):
        s.TL, s.VIEWS, s.GEO = TL, VIEWS, GEO; s.SH = []; s.maps = {}
    def add(s, *a, **k): s.SH.append(Shot(*a, **k))
    def mapimg(s, v):
        if v not in s.maps: s.maps[v] = map_base(s.VIEWS[v], abs(hash(v)) % 50)
        return s.maps[v]
    def finalize(s):
        s.SH.sort(key=lambda x: x.t0)
        # nenhuma cena começa vazia: se o primeiro elemento chega tarde, a cena começa junto com ele
        for i, sh in enumerate(s.SH[1:], 1):
            ts = [t0 for _, t0, _ in sh.items if t0 < 9000]
            if sh.mapv: continue
            if ts and min(ts) > sh.t0 + .7: sh.t0 = min(ts) - .3
        s.SH.sort(key=lambda x: x.t0)
        for i, sh in enumerate(s.SH):
            if sh.drift is None: sh.drift = (7 if i % 2 else -7, 0)
            if sh.cam is None and not sh.mapv:
                pat = i % 5
                sh.cam = [(1.0, 1.16, W / 2, H / 2, 0, 0), (1.16, 1.02, W / 2, H / 2, 0, 0), (1.12, 1.12, W * .5, H * .5, 110, 0),
                          (1.12, 1.12, W * .5, H * .5, -110, 20), (1.04, 1.2, W * .5, H * .42, 0, 0)][pat]
            if sh.trans is None: sh.trans = ["whip", "wipe", "punch", "whip", "cut"][i % 5] if i else "cut"
        s.WIPES = [(x.t0, x.trans, i) for i, x in enumerate(s.SH) if i]

    def render_shot(s, sh, t, f, t_end):
        tl = t - sh.t0; dur = max(t_end - sh.t0, .5)
        G = None; z = 1.0
        if sh.mapv:
            v = s.VIEWS[sh.mapv]; fx, fy = v.xy(*sh.focus) if sh.focus else (W / 2, H / 2)
            if sh.focus2:
                gx, gy = v.xy(*sh.focus2); u_ = ease(min(max(tl / dur, 0), 1) * 1.15); fx, fy = fx + (gx - fx) * u_, fy + (gy - fy) * u_
            c, T0, z = mapzoom(s.mapimg(sh.mapv), v, t, sh.t0, t_end, sh.z[0], sh.z[1], fx, fy)
            G = lambda lon, lat, _v=v: T0(_v.xy(lon, lat))
        else:
            c = (back_img(sh.bg, *sh.back) if sh.back else bgimg(sh.bg)).copy().convert("RGBA")
            if sh.deco: c.alpha_composite(deco_layer(int(sh.t0 * 10), sh.bg))
        dx_, dy_ = sh.drift
        def P(x, y, geo, dep=0):
            if geo and G: return G(x, y)
            return (x + dx_ * tl * dep, y + dy_ * tl * dep)
        for kind, t0, p in sh.items:
            if t < t0: continue
            if p.get("t1") and t >= p["t1"]: continue
            if kind in ("spr", "tag"):
                x, y = P(p["x"], p["y"], p["geo"], p["dep"]); x, y, sc = anim_xy(p["anim"], t, t0, x, y)
                if kind == "spr": im = S(p["key"], p["mw"], p["mh"])
                elif p["anim"] == "type": im = TGtype(p["text"], p["sty"], int((t - t0) * p["cps"]) + 1)
                else: im = TG(p["text"], p["sty"])
                if not p["geo"]:
                    mx_ = W * (1 - 1 / SAFEZ) / 2 + 24; my_ = H * (1 - 1 / SAFEZ) / 2 + 16
                    hw, hh_ = im.width * p["sc"] / 2, im.height * p["sc"] / 2
                    x = min(max(x, mx_ + hw), W - mx_ - hw) if 2 * hw < W - 2 * mx_ else x
                    y = min(max(y, my_ + hh_), H - my_ - hh_) if 2 * hh_ < H - 2 * my_ else y
                place(c, im, x, y, scale=sc * p["sc"], rot=p["rot"], key=(kind, p.get("key") or p.get("text")), f=f)
            elif kind == "pnl":
                im = panel(p["key"], p["w"], p["h"], p["seed"], p["mode"], p["crop"], p["center"]); x, y = P(p["x"], p["y"], False, p["dep"])
                x, y, sc = anim_xy(p["anim"], t, t0, x, y)
                place(c, im, x, y, scale=sc * (1 + p["zoom"] * (t - t0)), rot=p["rot"], jitter=False)
            elif kind == "stele":
                x, y = P(p["x"], p["y"], False, p["dep"]); x, y, sc = anim_xy(p["anim"], t, t0, x, y)
                place(c, stele_img(), x, y, scale=sc * p["sc"], jitter=False)
            elif kind == "mk":
                x, y = P(p["x"], p["y"], p["geo"], p["dep"]); im = MK(p["text"], p["size"], p["color"])
                if not p["geo"]:
                    mx_ = W * (1 - 1 / SAFEZ) / 2 + 24; hw = im.width / 2
                    if 2 * hw < W - 2 * mx_: x = min(max(x, mx_ + hw), W - mx_ - hw)
                place(c, im, x, y, scale=pop(t, t0), rot=p["rot"], key=("mk", p["text"]), f=f)
            elif kind == "ell":
                x, y = P(p["x"], p["y"], p["geo"], 1.3); k = z if p["geo"] else 1
                draw_stroke(c, wobble_ellipse(x, y, p["rx"] * k, p["ry"] * k, seed=p["seed"]), (t - t0) / p["d"], p["color"], p["w"])
            elif kind in ("line", "arrow"):
                pts = [P(x, y, p["geo"], 1.0) for x, y in p["pts"]]
                if len(pts) > 2: pts = smooth(pts, 10)
                pr = (t - t0) / p["d"]
                if p.get("dash"): draw_dashes(c, pts, pr, p["color"], p["w"])
                else: draw_stroke(c, pts, pr, p["color"], p["w"])
                if kind == "arrow" and pr >= 1:
                    (x1, y1), (x2, y2) = pts[-2], pts[-1]; a = math.atan2(y2 - y1, x2 - x1); L = p["w"] * 3.2
                    draw_stroke(c, [(x2 - L * math.cos(a - .5), y2 - L * math.sin(a - .5)), (x2, y2), (x2 - L * math.cos(a + .5), y2 - L * math.sin(a + .5))], 1, p["color"], p["w"])
            elif kind == "scatter":
                ox, oy = G(*p["origin"]) if G else p["origin"]
                for j, dd in enumerate(p["dests"]):
                    tx, ty = G(*dd) if G else dd
                    pr = (t - t0 - j * .12) / p["d"]
                    if pr <= 0: continue
                    mx, my = (ox + tx) / 2 + (ty - oy) * .15, (oy + ty) / 2 - (tx - ox) * .15
                    pts = smooth([(ox, oy), (mx, my), (tx, ty)], 12); draw_stroke(c, pts, pr, p["color"], 10)
                    if pr >= 1:
                        (x1, y1), (x2, y2) = pts[-2], pts[-1]; a = math.atan2(y2 - y1, x2 - x1); L = 30
                        draw_stroke(c, [(x2 - L * math.cos(a - .5), y2 - L * math.sin(a - .5)), (x2, y2), (x2 - L * math.cos(a + .5), y2 - L * math.sin(a + .5))], 1, p["color"], 10)
            elif kind == "dot":
                x, y = G(*s.GEO[p["name"]]); r = p["r"] * pop(t, t0)
                ImageDraw.Draw(c).ellipse([x - r, y - r, x + r, y + r], fill=p["col"] + (255,), outline=CREAM + (255,), width=4)
                if p["label"]: place(c, MK(p["label"], 52, INK), x + p["dx"], y + p["dy"], scale=pop(t, t0 + .1), key=("dot", p["name"]), f=f)
            elif kind == "river":
                v = s.VIEWS[sh.mapv]; pr = (t - t0) / p["d"]
                for name in p.get("names", ("Euphrates", "Tigris")):
                    lines, k0, k1 = river_pts(name, v); kc = k0 + (k1 - k0) * min(pr, 1)
                    L_ = Image.new("RGBA", c.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L_)
                    for l in lines:
                        seg = [T0(q) for q, kk in l if kk <= kc]
                        if len(seg) > 1: d.line(seg, fill=BLUE + (235,), width=int(9 * z), joint="curve")
                    c.alpha_composite(L_)
            elif kind == "tape":
                place(c, TAPES[p["i"] % 6], p["x"], p["y"], rot=p["rot"], key=("tape", p["x"]), f=f)
            elif kind == "x":
                s_ = p["s"]; x, y = p["x"], p["y"]
                draw_stroke(c, [(x - s_, y - s_), (x + s_, y + s_)], (t - t0) / .2, RED, 16)
                draw_stroke(c, [(x + s_, y - s_), (x - s_, y + s_)], (t - t0 - .2) / .2, RED, 16)
            elif kind == "check":
                s_ = p["s"]; x, y = p["x"], p["y"]
                draw_stroke(c, [(x - s_, y), (x - s_ * .3, y + s_ * .7), (x + s_, y - s_ * .8)], (t - t0) / .3, p["color"], 15)
            elif kind == "ruler":
                pr = min((t - t0) / .6, 1); x1 = p["x0"] + (p["x1"] - p["x0"]) * pr
                draw_stroke(c, [(p["x0"], p["y"]), (x1, p["y"])], 1, INK, 7)
                n = int(round((p["a0"] - p["a1"]) / p["step"]))
                for i in range(n + 1):
                    xx_ = p["x0"] + (p["x1"] - p["x0"]) * i / n
                    if xx_ > x1 + 1: break
                    draw_stroke(c, [(xx_, p["y"] - 18), (xx_, p["y"] + 18)], 1, INK, 5)
                    yr = p["a0"] - i * p["step"]; lab = f"{yr}{p['suf']}" if yr else "0"
                    place(c, TG(lab, "cap"), xx_, p["y"] + 60, key=("rl", lab), f=f)
            elif kind == "band":
                r = p["rul"]; X = lambda a: r["x0"] + (r["x1"] - r["x0"]) * (r["a0"] - a) / (r["a0"] - r["a1"])
                xa, xb = X(p["ya0"]), X(p["ya1"]); pr = min((t - t0) / .4, 1); xb_ = xa + (xb - xa) * pr
                L_ = Image.new("RGBA", c.size, (0, 0, 0, 0)); ImageDraw.Draw(L_).rectangle([xa, p["y"] - p["h"] / 2, max(xb_, xa + 6), p["y"] + p["h"] / 2], fill=p["color"] + (225,))
                c.alpha_composite(L_)
                if p["label"] and pr >= 1:
                    im = TG(p["label"], "type"); mx_ = W * (1 - 1 / SAFEZ) / 2 + 24; lx = min(max((xa + xb) / 2, mx_ + im.width / 2), W - mx_ - im.width / 2)
                    place(c, im, lx, p["y"] - p["h"] / 2 - 46 + p["ly"], scale=pop(t, t0 + .4), key=("bl", p["label"]), f=f)
            elif kind == "zig":
                pr = (t - t0) / p["dt"]
                st = min(max((t - p["stairs_t"]) / .8, 0), 1) if p["stairs_t"] else 0
                draw_zig(c, p["x"], p["yb"], p["wmax"], p["n"], min(pr, p["n"]), p["hh"], p["col"], st, bool(p["shrine_t"]) and t >= p["shrine_t"], p["solid"], t, p["shrine_t"] or 0)
            elif kind == "drop":
                pr = ease((t - t0) / p["d"]); y = p["y0"] + (p["y1"] - p["y0"]) * pr
                place(c, drop_img(), p["x"], y, jitter=False)
                if pr >= 1:
                    q = min((t - t0 - p["d"]) / .8, 1); rw = 40 + 160 * q
                    ImageDraw.Draw(c).ellipse([p["x"] - rw, p["y1"] + 60, p["x"] + rw, p["y1"] + 60 + rw * .28], fill=(24, 20, 18, 255))
            elif kind == "water":
                pr = ease((t - t0) / p["d"]); ytop = p["y1"] - (p["y1"] - p["y0"]) * pr
                L_ = Image.new("RGBA", c.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L_)
                pts = [(p["x0"], p["y1"]), (p["x1"], p["y1"])]
                for i in range(41):
                    xx_ = p["x1"] - (p["x1"] - p["x0"]) * i / 40; pts.append((xx_, ytop + 10 * math.sin(xx_ / 60 + t * 3)))
                d.polygon(pts, fill=p["col"] + (200,)); c.alpha_composite(L_)
            elif kind == "rect":
                pts = [(p["x0"], p["y0"]), (p["x1"], p["y0"]), (p["x1"], p["y1"]), (p["x0"], p["y1"]), (p["x0"], p["y0"])]
                draw_stroke(c, pts, (t - t0) / p["d"], p["color"], p["w"])
            elif kind == "logo":
                place(c, logo_img(), p["x"], p["y"], scale=pop(t, t0), key="logo", f=f)
            elif kind == "geo_text":
                x, y = G(p["lon"], p["lat"]); k = ("gt", p["text"], p["size"])
                if k not in _cache: _cache[k] = text_img(p["text"], F(ABRIL, p["size"]), p["col"], spacing=14)
                place(c, _cache[k], x, y, scale=pop(t, t0) * z, rot=p["rot"], key=k, f=f)
            elif kind == "stamp":
                im = stamp_img(p["text"], p["color"], p["size"]); u = (t - t0) / .16
                sc = 1 + .9 * (1 - ease(u)); al = min(1, .3 + u)
                place(c, im, p["x"], p["y"], scale=sc, rot=p["rot"], alpha=al, jitter=False)
            elif kind == "news":
                x, y = P(p["x"], p["y"], False, p["dep"]); x, y, sc = anim_xy(p["anim"], t, t0, x, y)
                place(c, news_img(p["head"], p["sub"], p["date"], p["w"]), x, y, scale=sc * p["sc"], rot=p["rot"], jitter=False)
            elif kind == "counter":
                u = ease((t - t0) / p["d"]); v = p["a"] + (p["b"] - p["a"]) * u
                place(c, TG(p["fmt"].format(int(round(v))), p["sty"]), p["x"], p["y"], scale=p["sc"] * (1.12 if u < 1 and int(t * FPS) % 2 else 1), rot=p["rot"], jitter=False)
            elif kind == "hl":
                pr = ease((t - t0) / p["d"]); x1 = p["x0"] + (p["x1"] - p["x0"]) * pr
                L_ = Image.new("RGBA", c.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L_)
                d.polygon([(p["x0"], p["y"] - p["h"] / 2 + 4), (x1, p["y"] - p["h"] / 2), (x1, p["y"] + p["h"] / 2), (p["x0"], p["y"] + p["h"] / 2 - 3)], fill=p["col"] + (120,))
                c.alpha_composite(L_)
            elif kind == "lens":
                s_ = pop(t, t0); r = int(p["r"] * s_)
                if r > 8:
                    src = c.crop((int(p["sx"] - r / p["mag"]), int(p["sy"] - r / p["mag"]), int(p["sx"] + r / p["mag"]), int(p["sy"] + r / p["mag"]))).resize((2 * r, 2 * r), Image.BICUBIC)
                    m = Image.new("L", (2 * r, 2 * r), 0); ImageDraw.Draw(m).ellipse([0, 0, 2 * r - 1, 2 * r - 1], fill=255); src.putalpha(m)
                    d = ImageDraw.Draw(c); x, y = p["x"], p["y"]
                    d.line([(x + r * .7, y + r * .7), (x + r * 1.35, y + r * 1.35)], fill=(60, 40, 26, 255), width=int(34 * s_))
                    c.alpha_composite(shadow(src, off=(8, 10), blur=10), (int(x - r - 10), int(y - r - 10)))
                    d.ellipse([x - r, y - r, x + r, y + r], outline=(150, 112, 54, 255), width=int(16 * s_)); d.ellipse([x - r + 8, y - r + 8, x + r - 8, y + r - 8], outline=(230, 200, 130, 200), width=3)
            elif kind == "bars":
                for j, (lab, val, col) in enumerate(p["rows"]):
                    tj = t0 + j * p["dt"]
                    if t < tj: continue
                    pr = ease((t - tj) / .6); y = p["y0"] + j * p["gap"]; x1 = p["x0"] + val * p["scale"] * pr
                    L_ = Image.new("RGBA", c.size, (0, 0, 0, 0)); ImageDraw.Draw(L_).rectangle([p["x0"], y - p["h"] / 2, x1, y + p["h"] / 2], fill=col + (235,)); c.alpha_composite(L_)
                    place(c, TG(lab, "type"), p["x0"] + 10 + TG(lab, "type").width / 2, y - p["h"] / 2 - 34, scale=pop(t, tj), key=("bl", lab), f=f)
                    if pr > .98: place(c, TG(f"{val} m", "beb_dark"), x1 + 110, y, scale=pop(t, tj + .6), key=("bv", lab), f=f)
            elif kind == "pin":
                x, y = G(*s.GEO[p["name"]]); u = (t - t0) / .35
                yy = y - 65 - (1 - ease(u)) * 320 + (math.sin(min(u, 2.5) * 7) * 14 * max(0, 1 - (u - 1)) if u > 1 else 0)
                ImageDraw.Draw(c).ellipse([x - 22, y - 6, x + 22, y + 6], fill=(0, 0, 0, 90))
                place(c, pin_img(p["col"]), x, yy, jitter=False)
                if p["label"] and u > 1: place(c, MK(p["label"], p["size"], INK), x + p["dx"], y + p["dy"], scale=pop(t, t0 + .4), key=("pin", p["name"]), f=f)
            elif kind == "icon":
                x, y = P(p["x"], p["y"], False, 1.0); x, y, sc = anim_xy(p["anim"], t, t0, x, y)
                place(c, icon_img(p["ik"], p["col"]), x, y, scale=sc * p["s"], rot=p["rot"], key=("ic", p["ik"], p["x"]), f=f)
            elif kind == "rain":
                rr = random.Random(f); L_ = Image.new("RGBA", c.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L_)
                for q in range(p["n"]):
                    x = rr.uniform(-100, W); y = rr.uniform(-60, H); d.line([(x, y), (x + 26, y + 70)], fill=p["col"] + (150,), width=3)
                c.alpha_composite(L_)
            elif kind == "vid":
                x, y = P(p["x"], p["y"], False, .4)
                place(c, vid_frame(p["key"], (t - t0) * FPS * p["speed"], p["w"], p["h"], p["mode"], p["seed"]), x, y, scale=pop(t, t0), rot=p["rot"], jitter=False)
            elif kind == "flash":
                q = (t - t0) / p["d"]
                if q < 1: c.alpha_composite(Image.new("RGBA", c.size, p["col"] + (int(200 * (1 - q)),)))
        # câmera: movimento do plano + zoom de impacto + tremor de mão
        z0, z1, fx, fy, px, py = sh.cam if sh.cam else (1.0, 1.0, W / 2, H / 2, 0, 0)
        u = ease(min(tl / dur, 1)) * .6 + min(tl / dur, 1) * .4
        zz = z0 + (z1 - z0) * u; ox, oy = px * u, py * u
        if sh.trans == "punch": zz *= 1 + .22 * (1 - ease(tl / .45))
        amp = 4.0 if sh.shake is None else sh.shake
        if amp:
            ox += amp * (math.sin(t * 1.7) + .6 * math.sin(t * 3.1 + 2)); oy += amp * (math.cos(t * 1.3) + .5 * math.sin(t * 2.3 + 1))
            zz = max(zz, 1 + 4 * amp / W * 2.2)
        if abs(zz - 1) > .002 or abs(ox) > .5 or abs(oy) > .5:
            cw, ch = W / zz, H / zz; x0 = fx - cw * (fx / W) - ox / zz; y0 = fy - ch * (fy / H) - oy / zz
            x0 = min(max(x0, 0), W - cw); y0 = min(max(y0, 0), H - ch)
            c = c.transform((W, H), Image.AFFINE, (1 / zz, 0, x0, 0, 1 / zz, y0), Image.BICUBIC)
        return c

    def wipe(s):
        k = ("wipe",)
        if k not in _cache: _cache[k] = shadow(torn(paper_tex(W + 500, H + 400, (240, 231, 210), 23), amp=14, step=12, rim=8, seed=15), off=(-14, 0), blur=14, op=.45)
        return _cache[k]

    def shot_frame(s, idx, t, fi):
        SH = s.SH; sh = SH[idx]; t_end = SH[idx + 1].t0 if idx + 1 < len(SH) else s.TL.TOTAL
        return s.render_shot(sh, t, fi, t_end)

    def frame_at(s, fi):
        t = fi / FPS; SH = s.SH; TOTAL = s.TL.TOTAL
        idx = max([i for i, x in enumerate(SH) if x.t0 <= t] or [0])
        c = s.shot_frame(idx, t, fi)
        for w, tr, j in s.WIPES:
            if tr == "wipe" and w - 0.25 <= t < w + 0.25:
                p = (t - (w - 0.25)) / 0.5
                if W > H: place(c, s.wipe(), W + 900 - p * (2 * W + 1300), H / 2, rot=-4, jitter=False)
                else: place(c, s.wipe(), W / 2, H + 900 - p * (2 * H + 1300), rot=-4, jitter=False)
            elif tr == "whip" and w - 0.17 <= t < w + 0.17:
                p = (t - (w - 0.17)) / 0.34; e = ease(p) if p > .5 else p * p * 2
                a_ = s.shot_frame(j - 1, min(t, w - .01), fi); b_ = s.shot_frame(j, max(t, w), fi)
                L = W if W > H else H; off = int(e * L)
                out = Image.new("RGB", (W, H))
                if W > H: out.paste(a_.convert("RGB"), (-off, 0)); out.paste(b_.convert("RGB"), (W - off, 0))
                else: out.paste(a_.convert("RGB"), (0, -off)); out.paste(b_.convert("RGB"), (0, H - off))
                arr = np.asarray(out.convert("RGB")).astype(np.float32); acc = np.zeros_like(arr); n = 9; st = int(10 + 50 * math.sin(math.pi * p))
                pd = n * st; ax = 1 if W > H else 0
                pad = np.pad(arr, ((0, 0), (pd, pd), (0, 0)) if ax == 1 else ((pd, pd), (0, 0), (0, 0)), mode="edge")
                for q in range(n):
                    o = pd + (q - n // 2) * st // 2
                    acc += pad[:, o:o + W] if ax == 1 else pad[o:o + H]
                c = Image.fromarray((acc / n).astype(np.uint8)).convert("RGBA")
            elif tr == "cut" and w <= t < w + .12:
                c.alpha_composite(Image.new("RGBA", c.size, (255, 248, 230, int(150 * (1 - (t - w) / .12)))))
        if t < 0.4: c.alpha_composite(Image.new("RGBA", c.size, (0, 0, 0, int(255 * (1 - t / .4)))))
        if t > TOTAL - 0.8: c.alpha_composite(Image.new("RGBA", c.size, (0, 0, 0, int(255 * min(1, (t - TOTAL + .8) / .8)))))
        # poeira e riscos de filme
        rr = random.Random(fi * 7 + 3); d = ImageDraw.Draw(c)
        for q in range(rr.randint(0, 5)):
            x, y, r_ = rr.uniform(0, W), rr.uniform(0, H), rr.uniform(1, 3.2); d.ellipse([x - r_, y - r_, x + r_, y + r_], fill=(30, 24, 20, rr.randint(70, 150)))
        if rr.random() < .12:
            x = rr.uniform(0, W); d.line([(x, 0), (x + rr.uniform(-8, 8), H)], fill=(250, 244, 230, 60), width=1)
        a = np.asarray(c.convert("RGB")).astype(np.float32) * VIG + GRAIN[fi % 4]
        if rr.random() < .3: a *= rr.uniform(.985, 1.015)
        return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

    def events(s):
        """momentos de efeito sonoro: troca de cena (papel) e marcador"""
        ev = [("whoosh" if x.trans == "whip" else "thump" if x.trans == "punch" else "paper", x.t0) for x in s.SH[1:] if x.trans != "cut"]
        for sh in s.SH:
            for kind, t0, p in sh.items:
                if kind in ("mk", "ell", "x", "check", "line", "arrow", "scatter"): ev.append(("marker", t0))
                elif kind in ("spr", "tag", "pnl", "stele", "icon", "news", "vid"): ev.append(("pop", t0))
                elif kind == "stamp": ev.append(("thump", t0))
                elif kind == "counter": ev.append(("tick", t0))
                elif kind == "pin": ev.append(("pop", t0 + .35))
                elif kind == "bars": ev.extend(("marker", t0 + j * p["dt"]) for j in range(len(p["rows"])))
        return sorted(ev, key=lambda e: e[1])

def run_cli(E, name):
    from multiprocessing import Pool
    global _E; _E = E
    cmd = sys.argv[1]
    if cmd == "info":
        for b in E.TL.ORDER: print(b, round(E.TL.START[b], 1), round(E.TL.DUR[b], 1), "whisper" if b in E.TL.WORDS else "estimado")
        print("TOTAL", round(E.TL.TOTAL, 1), "shots", len(E.SH), "faltando", E.TL.missing, "estimados", sorted(set(E.TL.fallback)))
        gaps = [round(b_.t0 - a_.t0, 1) for a_, b_ in zip(E.SH, E.SH[1:])]; print("duração média de cena", round(sum(gaps) / len(gaps), 1), "máx", max(gaps))
    elif cmd == "timing":
        json.dump({"START": E.TL.START, "DUR": E.TL.DUR, "TOTAL": E.TL.TOTAL, "ORDER": E.TL.ORDER, "BT": E.TL.BT,
                   "WORDS": E.TL.WORDS, "events": E.events()}, open(sys.argv[2], "w"), ensure_ascii=False)
    elif cmd == "events":
        json.dump(E.events(), open(sys.argv[2], "w"))
    elif cmd == "check":
        os.makedirs(sys.argv[2], exist_ok=True)
        for x in sys.argv[3].split(","):
            t = float(x); E.frame_at(int(t * FPS)).save(f"{sys.argv[2]}/c_{t:06.1f}.jpg", quality=85)
    elif cmd == "render":
        os.makedirs(sys.argv[2], exist_ok=True)
        t0 = float(sys.argv[3]) if len(sys.argv) > 3 else 0; t1 = float(sys.argv[4]) if len(sys.argv) > 4 else E.TL.TOTAL
        fr = list(range(int(t0 * FPS), int(t1 * FPS)))
        chunks = [fr[i::4] for i in range(4)]
        with Pool(4) as pool: pool.map(_work, [(sys.argv[2], ch) for ch in chunks])
        print("rendered", len(fr))

_E = None
def _work(a):
    out, rng_ = a
    for fi in rng_:
        p = f"{out}/f{fi:05d}.png"
        if os.path.exists(p): continue
        _E.frame_at(fi).save(p, compress_level=1)
