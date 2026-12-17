# Bíblia em Mapas — teste de colagem estilo explainer (abertura ep. 1)
# Renderiza quadros a 12 fps (stop-motion) em 1920x1080.
import json, math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops, ImageOps

W, H = 1920, 1080
FPS = 12
DUR = 31.2
BASE = os.path.dirname(os.path.abspath(__file__)) + "/.."
CUT, SRC, GEO, FON = BASE + "/cut/", BASE + "/src/", BASE + "/geo/", BASE + "/fonts/"
OUT = sys.argv[1] if len(sys.argv) > 1 else BASE + "/frames"
ONLY = [float(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else None
os.makedirs(OUT, exist_ok=True)

PAPER = (236, 226, 204)
INK = (31, 26, 23)
TERRA = (192, 83, 47)
RED = (214, 52, 42)
BLUE = (44, 106, 160)
CREAM = (248, 242, 228)
GOLD = (214, 168, 60)

def F(name, size):
    return ImageFont.truetype(FON + name, size)
ABRIL = "AbrilFatface-Regular.ttf"; TYPE = "SpecialElite-Regular.ttf"; MARK = "PermanentMarker-Regular.ttf"

# ---------------- textures ----------------
rng = np.random.default_rng(7)
def blur_noise(h, w, s, seed):
    r = np.random.default_rng(seed).random((h // s + 2, w // s + 2)).astype(np.float32)
    im = Image.fromarray((r * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
    return np.asarray(im).astype(np.float32) / 255.0

def paper_tex(w, h, color, seed=1, fibers=True):
    a = np.zeros((h, w, 3), np.float32) + np.array(color, np.float32)
    lo = blur_noise(h, w, 160, seed) - 0.5
    mid = blur_noise(h, w, 24, seed + 1) - 0.5
    hi = np.random.default_rng(seed + 2).random((h, w)).astype(np.float32) - 0.5
    a += (lo * 22 + mid * 8 + hi * 9)[..., None]
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    if fibers:
        d = ImageDraw.Draw(im, "RGBA"); r = random.Random(seed)
        for _ in range(int(w * h / 9000)):
            x, y = r.uniform(0, w), r.uniform(0, h); L = r.uniform(6, 26); ang = r.uniform(0, math.pi)
            c = (255, 255, 255, r.randint(18, 45)) if r.random() < .6 else (90, 70, 50, r.randint(10, 25))
            d.line([(x, y), (x + L * math.cos(ang), y + L * math.sin(ang))], fill=c, width=1)
    return im

BG = paper_tex(W, H, PAPER, 3)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = 1 - 0.28 * (((xx - W / 2) / (W / 1.6)) ** 2 + ((yy - H / 2) / (H / 1.4)) ** 2)
VIG = np.clip(VIG, 0.6, 1)[..., None]
GRAIN = [np.random.default_rng(100 + i).normal(0, 5.5, (H, W, 1)).astype(np.float32) for i in range(4)]

def halftone(img, cell, ink, paper, gamma=1.0, angle=0.0):
    g = np.asarray(ImageOps.grayscale(img)).astype(np.float32) / 255.0
    h, w = g.shape
    yy_, xx_ = np.mgrid[0:h, 0:w].astype(np.float32)
    ca, sa = math.cos(angle), math.sin(angle)
    u = xx_ * ca + yy_ * sa; v = -xx_ * sa + yy_ * ca
    fu = (u / cell) % 1 - .5; fv = (v / cell) % 1 - .5
    dist = np.sqrt(fu ** 2 + fv ** 2) * cell
    gb = np.asarray(Image.fromarray((g * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(cell * .4))).astype(np.float32) / 255
    rad = cell * 0.72 * np.sqrt(np.clip(1 - gb, 0, 1)) ** gamma
    dot = np.clip(rad - dist + .5, 0, 1)[..., None]
    out = np.array(paper, np.float32) * (1 - dot) + np.array(ink, np.float32) * dot
    return Image.fromarray(out.astype(np.uint8))

def tint(img, dark, light):
    g = np.asarray(ImageOps.grayscale(img)).astype(np.float32)[..., None] / 255
    out = np.array(dark, np.float32) * (1 - g) + np.array(light, np.float32) * g
    return Image.fromarray(out.astype(np.uint8))

# ---------------- torn paper ----------------
def jag(n, amp, r):
    v = 0; out = []
    for _ in range(n):
        v = v * 0.55 + r.uniform(-1, 1) * amp
        out.append(v)
    return out

def torn_poly(w, h, amp, step, r, off=0):
    pts = []
    for edge in range(4):
        L = w if edge % 2 == 0 else h
        n = max(2, int(L / step)); j = jag(n, amp, r)
        for i in range(n):
            t = i / n * L; d = j[i] - off
            if edge == 0: pts.append((t, d))
            elif edge == 1: pts.append((w - d, t))
            elif edge == 2: pts.append((w - t, h - d))
            else: pts.append((d, h - t))
    return pts

def torn(content, amp=5, step=6, rim=5, seed=0, rimcol=(250, 247, 238)):
    """content: RGB/RGBA image -> RGBA with torn edge and white paper core"""
    r = random.Random(seed)
    w, h = content.size; P = rim + int(amp * 3) + 4
    S = Image.new("RGBA", (w + 2 * P, h + 2 * P), (0, 0, 0, 0))
    m1 = Image.new("L", S.size, 0); d1 = ImageDraw.Draw(m1)
    d1.polygon([(x + P, y + P) for x, y in torn_poly(w, h, amp * 1.6, step, r, off=rim)], fill=255)
    m2 = Image.new("L", S.size, 0); d2 = ImageDraw.Draw(m2)
    d2.polygon([(x + P, y + P) for x, y in torn_poly(w, h, amp, step, r, off=0)], fill=255)
    m2 = ImageChops.multiply(m2, m1)
    rimimg = Image.new("RGBA", S.size, rimcol + (255,))
    S.paste(rimimg, (0, 0), m1)
    c = content.convert("RGBA"); cl = Image.new("RGBA", S.size, (0, 0, 0, 0)); cl.paste(c, (P, P))
    ca = ImageChops.multiply(cl.getchannel("A"), m2); cl.putalpha(ca)
    S.alpha_composite(cl)
    return S

def shadow(S, off=(7, 9), blur=7, op=0.38):
    P = blur * 3
    out = Image.new("RGBA", (S.width + 2 * P + abs(off[0]), S.height + 2 * P + abs(off[1])), (0, 0, 0, 0))
    a = S.getchannel("A").point(lambda v: int(v * op))
    sh = Image.new("RGBA", S.size, (20, 12, 5, 255)); sh.putalpha(a)
    tmp = Image.new("RGBA", out.size, (0, 0, 0, 0)); tmp.paste(sh, (P + off[0], P + off[1]))
    tmp = tmp.filter(ImageFilter.GaussianBlur(blur))
    tmp.alpha_composite(S, (P, P))
    return tmp

def sticker(path, maxw, maxh, border=9):
    im = Image.open(path).convert("RGBA"); sc = min(maxw / im.width, maxh / im.height); im = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
    a = im.getchannel("A").point(lambda v: 255 if v > 120 else 0).filter(ImageFilter.MedianFilter(5))
    im.putalpha(a)
    P = border + 4
    S = Image.new("RGBA", (im.width + 2 * P, im.height + 2 * P), (0, 0, 0, 0))
    big = Image.new("L", S.size, 0); big.paste(a, (P, P))
    big = big.filter(ImageFilter.MaxFilter(2 * border + 1)).filter(ImageFilter.GaussianBlur(1.2)).point(lambda v: 255 if v > 100 else 0)
    S.paste(Image.new("RGBA", S.size, (251, 248, 240, 255)), (0, 0), big)
    S.alpha_composite(im, (P, P))
    return shadow(S)

def text_img(text, font, color, spacing=0):
    f = font; bb = f.getbbox(text)
    if spacing == 0:
        im = Image.new("RGBA", (bb[2] - bb[0] + 4, bb[3] - bb[1] + 4), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((2 - bb[0], 2 - bb[1]), text, font=f, fill=color)
        return im
    ws = [f.getlength(c) for c in text]; tw = int(sum(ws) + spacing * (len(text) - 1)) + 4
    im = Image.new("RGBA", (tw, bb[3] - bb[1] + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 2
    for c, cw in zip(text, ws):
        d.text((x, 2 - bb[1]), c, font=f, fill=color); x += cw + spacing
    return im

def tag(text, font, fg, bg, padx=26, pady=16, seed=0, amp=4, rim=4, spacing=0):
    t = text_img(text, font, fg, spacing)
    base = paper_tex(t.width + 2 * padx, t.height + 2 * pady, bg, seed, fibers=False)
    base = base.convert("RGBA"); base.alpha_composite(t, (padx, pady))
    return shadow(torn(base, amp=amp, rim=rim, seed=seed), off=(4, 6), blur=5, op=.35)

def tape(w=150, h=46, seed=0):
    r = random.Random(seed)
    im = Image.new("RGBA", (w, h), (232, 222, 190, 170))
    d = ImageDraw.Draw(im)
    for i in range(0, w, 3): d.line([(i, 0), (i, h)], fill=(255, 255, 255, r.randint(0, 30)))
    m = Image.new("L", (w, h), 0); dm = ImageDraw.Draw(m)
    pts = [(0, 0)] + [(w, 0)] + [(w - abs(r.gauss(0, 3)), y) for y in range(0, h, 4)] + [(w, h), (0, h)] + [(abs(r.gauss(0, 3)), y) for y in range(h, 0, -4)]
    dm.polygon(pts, fill=255); im.putalpha(ImageChops.multiply(im.getchannel("A"), m))
    return im

# ---------------- placement ----------------
def jit(key, f, px=1.6, rot=0.35):
    r = random.Random(hash((key, f)) & 0xffffffff)
    return r.uniform(-px, px), r.uniform(-px, px), r.uniform(-rot, rot)

def place(canvas, S, cx, cy, scale=1.0, rot=0.0, key=None, f=0, alpha=1.0, jitter=True):
    if scale <= 0.01 or alpha <= 0: return
    dx = dy = dr = 0
    if jitter and key is not None: dx, dy, dr = jit(key, f)
    im = S
    if abs(scale - 1) > 0.003: im = im.resize((max(1, int(S.width * scale)), max(1, int(S.height * scale))), Image.BICUBIC)
    a = rot + dr
    if abs(a) > 0.05: im = im.rotate(a, Image.BICUBIC, expand=True)
    if alpha < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * alpha)))
    canvas.alpha_composite(im, (int(cx - im.width / 2 + dx), int(cy - im.height / 2 + dy))) if \
        0 <= int(cx - im.width / 2 + dx) and 0 <= int(cy - im.height / 2 + dy) and int(cx - im.width / 2 + dx) + im.width <= canvas.width and int(cy - im.height / 2 + dy) + im.height <= canvas.height \
        else paste_clip(canvas, im, int(cx - im.width / 2 + dx), int(cy - im.height / 2 + dy))

def paste_clip(canvas, im, x, y):
    x0, y0 = max(0, x), max(0, y); x1, y1 = min(canvas.width, x + im.width), min(canvas.height, y + im.height)
    if x1 <= x0 or y1 <= y0: return
    canvas.alpha_composite(im.crop((x0 - x, y0 - y, x1 - x, y1 - y)), (x0, y0))

def pop(t, t0):
    """stop-motion pop scale curve (12 fps steps)"""
    if t < t0: return 0
    k = int((t - t0) * FPS)
    return [0.55, 1.12, 0.96, 1.02][k] if k < 4 else 1.0

def ease(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3
def slide(t, t0, d, a, b):
    p = ease((t - t0) / d); return a + (b - a) * p

# ---------------- marker strokes ----------------
def wobble_ellipse(cx, cy, rx, ry, seed, turns=1.12, n=90):
    r = random.Random(seed); pts = []; ph = r.uniform(0, 6.28)
    for i in range(n + 1):
        u = i / n; a = ph + u * turns * 2 * math.pi
        k = 1 + 0.05 * math.sin(a * 2 + seed) + 0.03 * (u - .5)
        pts.append((cx + rx * k * math.cos(a), cy + ry * k * math.sin(a) * (1 + .06 * u)))
    return pts

def draw_stroke(canvas, pts, p, color, width=9, alpha=235):
    if p <= 0 or len(pts) < 2: return
    n = max(2, int(len(pts) * min(p, 1)))
    lay = Image.new("RGBA", canvas.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    seg = pts[:n]
    d.line(seg, fill=color + (alpha,), width=width, joint="curve")
    for q in (seg[0], seg[-1]):
        d.ellipse([q[0] - width / 2, q[1] - width / 2, q[0] + width / 2, q[1] + width / 2], fill=color + (alpha,))
    canvas.alpha_composite(lay)

def draw_dashes(canvas, pts, p, color, width=7, dash=22, gap=14):
    if p <= 0: return
    L = [0]
    for a, b in zip(pts, pts[1:]): L.append(L[-1] + math.dist(a, b))
    tot = L[-1] * min(p, 1)
    lay = Image.new("RGBA", canvas.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    s = 0
    def at(dist):
        for i in range(1, len(L)):
            if L[i] >= dist:
                u = (dist - L[i - 1]) / max(L[i] - L[i - 1], 1e-6); a, b = pts[i - 1], pts[i]
                return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
        return pts[-1]
    while s < tot:
        e = min(s + dash, tot); seg = [at(s + (e - s) * k / 4) for k in range(5)]
        d.line(seg, fill=color + (240,), width=width, joint="curve"); s += dash + gap
    canvas.alpha_composite(lay)

# ---------------- map ----------------
LAND = json.load(open(GEO + "ne_50m_land.geojson"))
LAKES = json.load(open(GEO + "ne_50m_lakes.geojson"))
RIV = {}
for ft in json.load(open(GEO + "ne_10m_rivers_lake_centerlines.geojson"))["features"]:
    n = ft["properties"].get("name") or ""
    if n in ("Tigris", "Euphrates", "Shatt al Arab"):
        g = ft["geometry"]; lines = g["coordinates"] if g["type"] == "MultiLineString" else [g["coordinates"]]
        RIV.setdefault(n, []).extend(lines)
RIV["Tigris"] = RIV["Tigris"] + RIV.get("Shatt al Arab", [])

class View:
    def __init__(s, lon0, lon1, lat0, lat1, w=W, h=H):
        s.lon0, s.lon1, s.lat0, s.lat1, s.w, s.h = lon0, lon1, lat0, lat1, w, h
        s.k = math.cos(math.radians((lat0 + lat1) / 2))
    def xy(s, lon, lat):
        return ((lon - s.lon0) / (s.lon1 - s.lon0) * s.w, (s.lat1 - lat) / (s.lat1 - s.lat0) * s.h)

def polys(geo):
    for ft in geo["features"]:
        g = ft["geometry"]
        for poly in (g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]):
            yield poly[0]

def map_base(v, seed):
    SS = 2; vv = View(v.lon0, v.lon1, v.lat0, v.lat1, v.w * SS, v.h * SS)
    sea = Image.new("RGB", (vv.w, vv.h), (178, 203, 204))
    sea = Image.blend(sea, halftone(Image.new("RGB", (vv.w, vv.h), (150, 150, 150)), 18, (150, 182, 186), (184, 208, 208)), 0.6)
    landm = Image.new("L", (vv.w, vv.h), 0); dm = ImageDraw.Draw(landm)
    for ring in polys(LAND):
        if max(p[0] for p in ring) < v.lon0 - 5 or min(p[0] for p in ring) > v.lon1 + 5: continue
        dm.polygon([vv.xy(*p) for p in ring], fill=255)
    for ring in polys(LAKES):
        dm.polygon([vv.xy(*p) for p in ring], fill=0)
    land = paper_tex(vv.w, vv.h, (233, 220, 190), seed, fibers=False)
    img = sea.copy(); img.paste(land, (0, 0), landm)
    edge = landm.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.MaxFilter(5))
    img.paste(Image.new("RGB", img.size, (92, 78, 62)), (0, 0), edge.point(lambda x: 170 if x > 40 else 0))
    # inner coastal tint
    glow = landm.filter(ImageFilter.GaussianBlur(14))
    gl = ImageChops.subtract(landm, glow).point(lambda x: min(255, x * 2))
    img.paste(Image.new("RGB", img.size, (205, 188, 150)), (0, 0), gl.point(lambda x: int(x * .5)))
    img = img.resize((v.w, v.h), Image.LANCZOS)
    return img

def river_pts(name, v):
    out = []
    for line in RIV[name]:
        pts = [(v.xy(*p), p[0] - p[1]) for p in line]
        out.append(pts)
    ks = [k for l in out for _, k in l]
    return out, min(ks), max(ks)

def draw_river(canvas, name, v, p, color=BLUE, width=8):
    if p <= 0: return
    lines, k0, k1 = river_pts(name, v)
    kc = k0 + (k1 - k0) * min(p, 1)
    lay = Image.new("RGBA", canvas.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for l in lines:
        seg = [q for q, k in l if k <= kc]
        if len(seg) > 1: d.line(seg, fill=color + (235,), width=width, joint="curve")
    canvas.alpha_composite(lay)

# ---------------- assets ----------------
print("building assets", flush=True)
A = {}
A["gudea"] = sticker(CUT + "gudea.png", 520, 760)
z_ = Image.open(CUT + "ziggurat.png"); z_ = z_.crop((0, 0, int(z_.width * .9), z_.height)); z_.save(CUT + "ziggurat_c.png")
A["zig"] = sticker(CUT + "ziggurat_c.png", 1180, 600)
A["tablet"] = sticker(CUT + "tablet.png", 470, 470)
seal = Image.open(CUT + "seal.png"); seal = seal.crop((int(seal.width * .5), 0, seal.width, seal.height)); seal = seal.crop(seal.getchannel("A").point(lambda v: 255 if v > 120 else 0).getbbox()); seal.save(CUT + "seal_r.png")
A["seal"] = sticker(CUT + "seal_r.png", 400, 400)
A["head"] = sticker(CUT + "headdress.png", 640, 520)
A["neck"] = sticker(CUT + "necklace.png", 620, 160)
A["bull"] = sticker(CUT + "bull.png", 360, 520)
A["camels"] = sticker(CUT + "camels.png", 560, 360)
A["abram"] = sticker(CUT + "abram_pair.png", 640, 720)

simp = Image.open(SRC + "simpson.jpg").convert("RGB"); simp = simp.crop((int(simp.width*.42), 0, simp.width, simp.height)); simp = ImageOps.fit(simp, (1700, 900), Image.LANCZOS, centering=(.5, .5))
sht = halftone(simp, 9, (40, 70, 92), (226, 222, 204))
simp_mix = Image.blend(Image.blend(simp, ImageOps.grayscale(simp).convert("RGB"), .7), sht, .7)
A["simp"] = shadow(torn(simp_mix, amp=7, rim=7, seed=11), off=(9, 12), blur=10)

dal = Image.open(SRC + "dalziel_bottom.jpg").convert("RGB"); dal = ImageOps.fit(dal, (1640, 980), Image.LANCZOS)
dal = tint(ImageOps.autocontrast(dal, cutoff=1), (58, 38, 24), (232, 214, 180))
A["dal"] = shadow(torn(dal, amp=7, rim=7, seed=12), off=(9, 12), blur=10)

blk = paper_tex(W + 300, H + 300, (28, 24, 22), 21, fibers=False)
A["black"] = torn(blk, amp=12, step=10, rim=6, seed=13)
terra_strip = paper_tex(2300, 300, TERRA, 22, fibers=False)
A["terra_strip"] = shadow(torn(terra_strip, amp=9, rim=6, seed=14), blur=9)
wipe = paper_tex(W + 500, H + 400, (240, 231, 210), 23)
A["wipe"] = shadow(torn(wipe, amp=14, step=12, rim=8, seed=15), off=(-14, 0), blur=14, op=.45)

A["t_porvolta"] = tag("POR VOLTA DE", F(TYPE, 54), CREAM, (28, 24, 22), seed=31)
A["t_2000"] = tag("2000 a.C.", F(ABRIL, 220), CREAM, TERRA, padx=44, pady=20, seed=32, amp=6)
A["t_ur"] = tag("UR", F(ABRIL, 190), INK, CREAM, padx=40, pady=8, seed=33, amp=6)
A["t_rica"] = tag("uma das cidades mais ricas do planeta", F(TYPE, 40), INK, (244, 238, 220), seed=34)
A["t_templos"] = tag("TEMPLOS GIGANTES", F(ABRIL, 74), CREAM, (28, 24, 22), seed=35)
A["t_escribas"] = tag("ESCOLAS DE ESCRIBAS", F(ABRIL, 64), INK, CREAM, seed=36)
A["t_india"] = tag("COMÉRCIO COM A ÍNDIA", F(ABRIL, 64), CREAM, (28, 24, 22), seed=37)
A["t_indo"] = tag("selo do vale do Indo, c. 2600–1900 a.C.", F(TYPE, 30), INK, (244, 238, 220), seed=38, padx=18, pady=10)
A["t_ouro"] = tag("TÚMULOS CHEIOS DE OURO", F(ABRIL, 64), INK, GOLD, seed=39)
A["t_ourocap"] = tag("joias do Cemitério Real de Ur", F(TYPE, 30), INK, (244, 238, 220), seed=40, padx=18, pady=10)
A["t_genesis"] = tag("GÊNESIS 11–12", F(TYPE, 46), CREAM, TERRA, seed=41)
A["t_abrao"] = text_img("ABRÃO", F(MARK, 96), RED)
A["t_familia"] = tag("pegou a família e foi embora", F(TYPE, 40), INK, (244, 238, 220), seed=42)
A["t_pergunta"] = text_img("A PERGUNTA É:", F(TYPE, 76), CREAM)
A["t_porque"] = tag("POR QUÊ?", F(ABRIL, 250), CREAM, TERRA, padx=60, pady=10, seed=43, amp=7)
A["t_mapa"] = tag("1 · O MAPA", F(ABRIL, 84), CREAM, (28, 24, 22), seed=44)
A["t_meso"] = text_img("MESOPOTÂMIA", F(ABRIL, 92), (60, 48, 38), spacing=14)
A["t_sul"] = text_img("sul", F(MARK, 64), RED)
A["t_tigre"] = tag("TIGRE", F(ABRIL, 54), CREAM, BLUE, seed=45, padx=18, pady=8)
A["t_eufrates"] = tag("EUFRATES", F(ABRIL, 54), CREAM, BLUE, seed=46, padx=18, pady=8)
A["t_q"] = text_img("?", F(MARK, 190), RED)
A["t_urdot"] = text_img("Ur", F(MARK, 58), INK)
A["t_canaa"] = text_img("uma terra desconhecida", F(MARK, 46), RED)
A["t_mar1"] = text_img("Mar Mediterrâneo", F(TYPE, 34), (70, 98, 104))
A["t_golfo"] = text_img("Golfo Pérsico", F(TYPE, 34), (70, 98, 104))
A["t_mar2"] = text_img("Golfo Pérsico", F(TYPE, 40), (70, 98, 104))
for i in range(6): A[f"tape{i}"] = tape(150 + i * 8, 44, seed=60 + i)
A["credit"] = text_img("Imagens: The Metropolitan Museum of Art (domínio público)", F(TYPE, 22), (90, 80, 70))

V1 = View(20.5, 58.5, 23.5, 42.0)       # mapa amplo
V2 = View(37.0, 55.0, 28.4, 37.4)       # mapa próximo
MAP1 = map_base(V1, 5); MAP2 = map_base(V2, 6)

def mapzoom(img, v, t, t0, t1, z0, z1, fx, fy):
    """slow push with focus (fx,fy) in screen coords; returns canvas + transform"""
    p = min(max((t - t0) / (t1 - t0), 0), 1); z = z0 + (z1 - z0) * p
    cw, ch = W / z, H / z; x0 = fx - cw * (fx / W); y0 = fy - ch * (fy / H)
    im = img.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.BICUBIC)
    T = lambda q: ((q[0] - x0) * z, (q[1] - y0) * z)
    return im.convert("RGBA"), T, z

UR = (46.10, 30.96); HARAN = (39.03, 36.87); CANAAN = (35.3, 31.9)
ROUTE = [UR, (45.0, 32.0), (44.0, 33.0), (42.4, 34.4), (40.6, 35.3), (39.6, 36.2), HARAN, (37.6, 36.3), (36.8, 35.0), (36.2, 33.6), CANAAN]
def smooth(pts, n=12):
    out = []
    for i in range(len(pts) - 1):
        p0 = pts[max(i - 1, 0)]; p1 = pts[i]; p2 = pts[i + 1]; p3 = pts[min(i + 2, len(pts) - 1)]
        for k in range(n):
            t = k / n; t2, t3 = t * t, t * t * t
            out.append(tuple(.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in range(2)))
    out.append(pts[-1]); return out
ROUTE_S = smooth(ROUTE)

# ---------------- scenes ----------------
def bg(f, color_bg=None):
    return (color_bg or BG).copy().convert("RGBA")

def scene1(t, f):  # 0 - 2.55  "Por volta de 2000 a.C."
    c = bg(f)
    x = slide(t, 0.05, 0.35, -500, 560)
    place(c, A["t_porvolta"], x, 300, rot=-2.5, key="pv", f=f)
    place(c, A["t_2000"], 720, 520, scale=pop(t, 0.55), rot=1.5, key="2000", f=f)
    gy = slide(t, 1.0, 0.5, 1500, 600)
    place(c, A["gudea"], 1500, gy, rot=3, key="gud", f=f)
    if t > 1.2: place(c, A["tape0"], 1500, gy - 360, rot=-8, key="tp0", f=f)
    return c

def scene2(t, f):  # 2.55 - 9.9  Ur / templos / escribas
    c = bg(f)
    place(c, A["simp"], W / 2, H / 2 + 10, scale=1.0 + 0.012 * (t - 2.55), rot=-1.2, key="simp", f=f, jitter=False)
    place(c, A["tape1"], 230, 140, rot=-35, key="t1", f=f); place(c, A["tape2"], 1700, 960, rot=-30, key="t2", f=f)
    # ziggurat: pops center, then shifts left at 6.75
    zx = slide(t, 6.75, 0.5, 980, 700); zs = pop(t, 2.75) * slide(t, 6.75, 0.5, 1.0, 0.85)
    place(c, A["zig"], zx, 600, scale=zs, rot=-1.5, key="zig", f=f)
    # UR tag + marker circle
    ux = slide(t, 6.75, 0.5, 520, 330); uy = slide(t, 6.75, 0.5, 250, 190)
    place(c, A["t_ur"], ux, uy, scale=pop(t, 3.0), rot=-4, key="ur", f=f)
    if t > 3.5:
        pts = wobble_ellipse(ux, uy, 190, 140, seed=3)
        draw_stroke(c, pts, (t - 3.5) / 0.55, RED, 11)
    if 4.0 < t:
        place(c, A["t_rica"], slide(t, 6.75, 0.5, 980, 720), slide(t, 6.75, 0.3, 960, 1300), scale=pop(t, 4.0), rot=1.2, key="rica", f=f)
    if t > 6.9:
        place(c, A["t_templos"], 700, 930, scale=pop(t, 6.95), rot=-2, key="templos", f=f)
    tx = slide(t, 8.25, 0.45, 2300, 1480)
    if t > 8.25:
        place(c, A["tablet"], tx, 540, rot=6, key="tab", f=f)
        place(c, A["tape3"], tx - 20, 300, rot=4, key="t3", f=f)
        place(c, A["t_escribas"], 1450, 860, scale=pop(t, 8.55), rot=2.5, key="esc", f=f)
        if t > 8.9:
            draw_stroke(c, [(1160 + i * 14, 930 + 5 * math.sin(i / 3)) for i in range(44)], (t - 8.9) / .35, RED, 9)
    return c

def scene3(t, f):  # 9.9 - 13.25  Índia / ouro
    c = bg(f)
    place(c, A["terra_strip"], W / 2, 560, rot=-3, key="strip", f=f, jitter=False)
    sx = slide(t, 9.95, 0.4, -400, 470)
    place(c, A["seal"], sx, 470, rot=-5, key="seal", f=f)
    if t > 10.2: place(c, A["tape4"], sx + 10, 260, rot=6, key="t4", f=f)
    place(c, A["t_india"], 470, 790, scale=pop(t, 10.85), rot=-2.5, key="india", f=f)
    if t > 11.1: place(c, A["t_indo"], 470, 880, scale=pop(t, 11.1), rot=1, key="indo", f=f)
    # gold
    place(c, A["head"], 1360, 360, scale=pop(t, 11.5), rot=4, key="head", f=f)
    place(c, A["bull"], 1720, 560, scale=pop(t, 11.75), rot=-6, key="bull", f=f)
    place(c, A["neck"], 1300, 640, scale=pop(t, 11.95), rot=-3, key="neck", f=f)
    place(c, A["t_ouro"], 1360, 820, scale=pop(t, 12.25), rot=2, key="ouro", f=f)
    if t > 12.5: place(c, A["t_ourocap"], 1400, 910, scale=pop(t, 12.5), rot=-1, key="oc", f=f)
    if t > 12.7:  # brilho (marcador)
        for i, (x, y) in enumerate([(1080, 180), (1620, 230), (1150, 520)]):
            p = (t - 12.7 - i * .1) / .25
            for ang in (0, 60, 120):
                a = math.radians(ang); L = 34
                draw_stroke(c, [(x - L * math.cos(a), y - L * math.sin(a)), (x + L * math.cos(a), y + L * math.sin(a))], p, GOLD, 7)
    return c

def scene4(t, f):  # 13.25 - 18.85  Abrão
    c = bg(f)
    z = 1.0 + 0.01 * (t - 13.25)
    place(c, A["dal"], W / 2 - 40, H / 2, scale=z, rot=1.0, key="dal", f=f, jitter=False)
    place(c, A["tape5"], 260, 130, rot=-25, key="t5", f=f); place(c, A["tape0"], 1650, 120, rot=20, key="t0b", f=f)
    place(c, A["t_genesis"], 380, 210, scale=pop(t, 13.45), rot=-3, key="gen", f=f)
    ax = slide(t, 13.6, 0.4, 2400, 1200)
    place(c, A["abram"], ax, 560, rot=-1, key="abr", f=f)
    if t > 15.75:
        pts = wobble_ellipse(1340, 470, 175, 330, seed=8)
        draw_stroke(c, pts, (t - 15.75) / .55, RED, 11)
    if t > 16.0:
        place(c, A["t_abrao"], 1640, 190, scale=pop(t, 16.0), rot=-6, key="abt", f=f)
        draw_stroke(c, [(1560, 250), (1500, 290), (1460, 330)], (t - 16.15) / .2, RED, 9)
    if t > 16.4:
        k = int((t - 16.4) * FPS)
        cx = 2200 - k * 34  # caminha em passos de stop-motion
        bob = 6 if k % 2 else 0
        place(c, A["camels"], cx, 900 - bob, rot=-1, key="cam", f=f, jitter=False)
    if t > 17.55: place(c, A["t_familia"], 560, 950, scale=pop(t, 17.55), rot=-2, key="fam", f=f)
    return c

def scene5(t, f):  # 18.85 - 21.42  terra desconhecida (mapa amplo)
    c, T, z = mapzoom(MAP1, V1, t, 18.85, 21.42, 1.0, 1.07, *V1.xy(*UR))
    place(c, A["t_mar1"], *T(V1.xy(27.5, 33.6)), rot=-4, jitter=False)
    place(c, A["t_golfo"], *T(V1.xy(51.5, 26.4)), rot=-35, jitter=False)
    ux, uy = T(V1.xy(*UR))
    d = ImageDraw.Draw(c); d.ellipse([ux - 13, uy - 13, ux + 13, uy + 13], fill=INK + (255,), outline=CREAM + (255,), width=4)
    place(c, A["t_urdot"], ux + 70, uy + 30, key="ud", f=f)
    rp = [T(V1.xy(*p)) for p in ROUTE_S]
    draw_dashes(c, rp, (t - 19.05) / 1.6, RED, 8)
    if t > 20.55:
        qx, qy = T(V1.xy(*CANAAN))
        place(c, A["t_q"], qx - 60, qy - 40, scale=pop(t, 20.55), rot=-8, key="q", f=f)
        place(c, A["t_canaa"], qx + 40, qy + 110, scale=pop(t, 20.8), rot=-4, key="cn", f=f)
    place(c, A["credit"], W - 380, H - 30, jitter=False, alpha=0)
    return c

def scene6(t, f):  # 21.42 - 23.6  "A pergunta é: por quê?"
    c = bg(f)
    y = slide(t, 21.42, 0.25, -H, H / 2)
    place(c, A["black"], W / 2, y, key="blk", f=f, jitter=False)
    if t > 21.55: place(c, A["t_pergunta"], W / 2, 330, key="perg", f=f)
    if t > 22.38:
        k = int((t - 22.38) * FPS); sh = [18, -12, 7, -3][k] if k < 4 else 0
        place(c, A["t_porque"], W / 2 + sh, 600, scale=pop(t, 22.38), rot=-2.5, key="pq", f=f)
    return c

def scene7(t, f):  # 23.6 - 31.2  "Primeiro, o mapa... Tigre e Eufrates"
    c, T, z = mapzoom(MAP2, V2, t, 23.6, 31.2, 1.0, 1.09, *V2.xy(45.4, 32.0))
    place(c, A["t_mar2"], *T(V2.xy(50.8, 28.9)), rot=-33, jitter=False)
    draw_river(c, "Euphrates", V2, 0, BLUE)  # noop placeholder
    # sul da Mesopotâmia
    if t > 26.15:
        mx, my = T(V2.xy(43.3, 34.15))
        place(c, A["t_meso"], mx, my, scale=pop(t, 26.15) * z, rot=-9, key="meso", f=f)
    if t > 26.7:
        ex, ey = T(V2.xy(45.6, 31.3))
        draw_stroke(c, wobble_ellipse(ex, ey, 300 * z, 170 * z, seed=21), (t - 26.7) / .55, RED, 11)
        if t > 27.05: place(c, A["t_sul"], ex + 300 * z, ey - 150 * z, scale=pop(t, 27.05), rot=-8, key="sul", f=f)
    # rios
    lay_p = (t - 27.35) / 1.5
    if lay_p > 0:
        for name in ("Euphrates", "Tigris"):
            lines, k0, k1 = river_pts(name, V2)
            kc = k0 + (k1 - k0) * min(lay_p, 1)
            L = Image.new("RGBA", c.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L)
            for l in lines:
                seg = [T(q) for q, k in l if k <= kc]
                if len(seg) > 1: d.line(seg, fill=BLUE + (235,), width=int(9 * z), joint="curve")
            c.alpha_composite(L)
    if t > 29.05: place(c, A["t_tigre"], *T(V2.xy(46.6, 33.3)), scale=pop(t, 29.05), rot=-6, key="tig", f=f)
    if t > 29.75: place(c, A["t_eufrates"], *T(V2.xy(41.3, 32.7)), scale=pop(t, 29.75), rot=-4, key="euf", f=f)
    # Ur
    ux, uy = T(V2.xy(*UR))
    if t > 24.9:
        d = ImageDraw.Draw(c); r = 15 * pop(t, 24.9)
        d.ellipse([ux - r, uy - r, ux + r, uy + r], fill=INK + (255,), outline=CREAM + (255,), width=4)
        place(c, A["t_urdot"], ux + 40, uy + 50, scale=pop(t, 25.0), key="ud2", f=f)
    # title tag
    tx = slide(t, 23.65, 0.35, -400, 330)
    place(c, A["t_mapa"], tx, 120, rot=-3, key="mapa", f=f)
    place(c, A["tape1"], tx - 150, 85, rot=-30, key="tm", f=f)
    return c

SC = [(0, 2.55, scene1), (2.55, 9.9, scene2), (9.9, 13.25, scene3), (13.25, 18.85, scene4),
      (18.85, 21.42, scene5), (21.42, 23.6, scene6), (23.6, 99, scene7)]
WIPES = [2.55, 9.9, 13.25, 18.85, 23.6]

def frame(t, f):
    for a, b, fn in SC:
        if a <= t < b: c = fn(t, f); break
    for w in WIPES:
        if w - 0.25 <= t < w + 0.25:
            p = (t - (w - 0.25)) / 0.5
            x = W + 900 - p * (2 * W + 1300)
            place(c, A["wipe"], x, H / 2, rot=-4, key="wp", f=f, jitter=False)
    a = np.asarray(c.convert("RGB")).astype(np.float32)
    a = a * VIG + GRAIN[f % 4]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

N = int(DUR * FPS)
frames = range(N) if ONLY is None else [int(x * FPS) for x in ONLY]
for f in frames:
    t = f / FPS
    frame(t, f).save(f"{OUT}/f{f:04d}.png" if ONLY is None else f"{OUT}/check_{t:05.2f}.jpg")
    if f % 24 == 0: print("frame", f, flush=True)
print("done")
