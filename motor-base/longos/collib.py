# Bíblia em Mapas — teste de colagem estilo explainer (abertura ep. 1)
# Renderiza quadros a 12 fps (stop-motion) em 1920x1080.
import json, math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops, ImageOps

W, H = (1080, 1920) if os.environ.get("VERT") else (1920, 1080)
FPS = 12
DUR = 31.2
BASE = "/home/user/w"
CUT, SRC, GEO, FON = BASE + "/cut/", BASE + "/src/", BASE + "/geo/", BASE + "/fonts/"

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
    bb = a.getbbox()
    if bb: im = im.crop(bb); a = a.crop(bb)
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
    if n in ("Tigris", "Euphrates", "Shatt al Arab", "Jordan", "Nile"):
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

