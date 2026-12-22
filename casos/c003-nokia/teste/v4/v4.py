# Teste 4: v3 mais dinâmico (gancho no início, voz mais firme, cortes de 2-3 s com detalhes das fotos, datas datilografadas)
import sys, os, json, subprocess, glob, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE + "/../../../../motor"); sys.path.insert(0, HERE + "/../..")
from bae import *
import icons_nokia  # noqa
W, H_ = 1920, 1080; FPS = 24; OFF = 1.0
IA = "/tmp/ia"; IMG = HERE + "/../img"; IMG3 = HERE + "/img"
CRED = json.load(open(IMG3 + "/credits.json"))
w = json.load(open(HERE + "/audio/t4.words.json"))
def T(word, nth=1):  # instante em que a palavra é dita (linha do tempo do vídeo)
    k = 0
    for x in w:
        if x[0].strip(".,'") == word or (word[0].isdigit() and x[0].strip(".,") == word):
            k += 1
            if k == nth: return x[1] + OFF
    raise KeyError(word)
NARR_END = w[-1][2] + OFF; TOTAL = NARR_END + 2.5

# ---- plano de cortes: (início, tipo, fonte, parâmetros, legenda de lugar) ----
S = [
 (0.0, "photo", "n95", dict(z=(1.0, 1.14), pan=(0, 0)), None),
 (2.3, "card", "share", None, None),
 (6.3, "photo", "elop", dict(z=(1.0, 1.12), pan=(.5, 0)), ("2013", "Nokia sells its phone business to Microsoft")),
 (8.4, "photo", "lumia", dict(z=(1.05, 1.2), pan=(-.4, 0)), None),
 (10.1, "photo", "hq", dict(z=(1.0, 1.15), pan=(.4, 0)), ("Espoo, Finland", "Nokia headquarters")),
 (12.1, "photo", "n95b", dict(z=(1.15, 1.0), pan=(0, 0)), None),
 (14.2, "clip", "TreestoT1937", 812, None),
 (16.4, "portrait", "idestam", None, ("1865", "")),
 (18.5, "portrait", "idestam", None, ("Fredrik Idestam", "mining engineer, founder of Nokia")),
 (20.2, "photo", "puuhiomo", dict(z=(1.0, 1.14), pan=(-.5, 0)), ("Tampere, 1870s", "Idestam's wood pulp mill on the rapids")),
 (22.8, "portrait", "mechelin", None, ("Nokia mill, 1913", "the second mill, on the Nokianvirta river")),
 (25.2, "photo", "virta", dict(z=(1.0, 1.15), pan=(.5, 0)), ("Nokia, Finland", "the town that named the company")),
 (28.4, "photo", "kumi59", dict(z=(1.0, 1.1), pan=(-.4, 0)), ("Nokia rubber factory, 1959", "")),
 (30.1, "photo", "kumi59", dict(z=(1.9, 2.05), pan=(0, 0), c=(.6, .36)), None),
 (31.7, "clip", "TreestoT1937", 661, None),
 (32.5, "portrait", "gummi33", None, ("Finnish Rubber Works, 1933", "")),
 (33.3, "clip", "WhiteAmm1942", 214, None),
 (34.2, "photo", "kaapeli21", dict(z=(1.0, 1.12), pan=(.4, 0)), ("Finnish Cable Works, 1921", "later merged into Nokia")),
 (35.3, "photo", "ad36", dict(z=(1.0, 1.1), pan=(.4, 0)), ("Helsinki, 1936", "a Nokia rubber ad on the street")),
 (37.4, "photo", "ad36", dict(z=(1.8, 1.95), pan=(0, 0), c=(.23, .3)), None),
 (39.9, "clip", "SingingW1951", 3, None),
 (41.1, "clip", "SingingW1951", 44, None),
 (42.3, "portrait", "cityman", None, ("1987", "")),
 (45.3, "portrait", "cityman", None, ("Mobira Cityman", "one of the first handheld phones")),
 (48.5, "card", "weight", None, None),
 (52.4, "photo", "gorba", dict(z=(1.0, 1.12), pan=(.3, 0)), ("Mikhail Gorbachev in Finland", "state visit, October 1989")),
 (55.3, "photo", "gorba", dict(z=(1.8, 1.95), pan=(.3, 0), c=(.28, .62)), None),
 (58.0, "card", "gorba", None, None),
]
S = [(a, *r) for a, *r in S]
ENDS = [s[0] for s in S[1:]] + [TOTAL]

def extract(src, ss, dur, out):
    os.makedirs(out, exist_ok=True)
    if glob.glob(out + "/*.jpg"): return
    subprocess.run(["ffmpeg", "-v", "error", "-ss", str(ss), "-t", f"{dur + .5:.2f}", "-i", f"{IA}/{src}.mp4", "-vf",
                    "fps=24,crop=600:338:20:71,scale=1920:1080:flags=lanczos,eq=contrast=1.12:brightness=-0.02", "-q:v", "3", out + "/%04d.jpg"], check=True)

PH = {}
def photo(name):
    if name not in PH:
        if name in CRED:
            im = Image.open(glob.glob(f"{IMG3}/{name}.*")[0]).convert("RGB")
        else:
            im = Image.open(f"{IMG}/{name}.jpg").convert("RGB"); ww, hh = im.size; c = int(min(ww, hh) * .045)
            im = im.crop((c, c, ww - c, hh - int(c * 2.2)))
        r = max(W / im.width, H_ / im.height) * 1.2; im = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
        # meio-termo entre cor e P&B para combinar com os filmes de arquivo
        g = im.convert("L").convert("RGB"); im = Image.blend(im, g, .55)
        PH[name] = im
    return PH[name]
def kb(im, p, z, pan, c=(.5, .5)):
    e = ease_io(p); zz = lerp(z[0], z[1], e); ww, hh = W * 1.2 / zz, H_ * 1.2 / zz
    cx = c[0] * im.width + pan[0] * e * W * .12 / zz; cy = c[1] * im.height + pan[1] * e * H_ * .12 / zz
    cx = min(max(cx, ww / 2), im.width - ww / 2); cy = min(max(cy, hh / 2), im.height - hh / 2)
    return im.crop((int(cx - ww / 2), int(cy - hh / 2), int(cx + ww / 2), int(cy + hh / 2))).resize((W, H_), Image.BILINEAR)

GRAD = None
def grad():
    global GRAD
    if GRAD is None:
        g = Image.new("L", (1, H_)); [g.putpixel((0, y), int(245 * max(0, (y - H_ * .5) / (H_ * .5)) ** 1.1)) for y in range(H_)]
        GRAD = Image.merge("RGBA", [Image.new("L", (W, H_), 4)] * 3 + [g.resize((W, H_))])
    return GRAD
VIG = None
def vignette():
    global VIG
    if VIG is None:
        y, x = np.mgrid[0:H_, 0:W]; d = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H_ / 2) / (H_ / 2)) ** 2)
        a = (np.clip(d - .55, 0, 1) ** 1.6 * 230).astype(np.uint8); VIG = Image.merge("RGBA", [Image.new("L", (W, H_), 0)] * 3 + [Image.fromarray(a)])
    return VIG

PT = {}
def portrait(name, p):
    # foto pequena ou vertical: moldura sobre fundo escuro desfocado, com leve aproximação
    if name not in PT:
        im = Image.open(glob.glob(f"{IMG3}/{name}.*")[0]).convert("RGB")
        g = im.convert("L").convert("RGB"); im = Image.blend(im, g, .4)
        r = 820 / im.height; im = im.resize((int(im.width * r), 820), Image.LANCZOS)
        fr = Image.new("RGB", (im.width + 28, im.height + 28), (226, 218, 200)); fr.paste(im, (14, 14))
        bg = im.convert("L").resize((W // 8, H_ // 8)).filter(ImageFilter.GaussianBlur(6)).resize((W, H_))
        bg = Image.blend(bg.convert("RGB"), Image.new("RGB", (W, H_), (12, 12, 14)), .72)
        PT[name] = (bg, fr)
    bg, fr = PT[name]; im = bg.convert("RGBA")
    paste(im, fr.convert("RGBA"), W // 2 + 300, H_ // 2 - 20, "mm", 1, lerp(1.0, 1.1, ease_io(p)), 0)
    return im

def card(kind, p, t):
    im = grid_bg(W, H_, step=60).convert("RGBA")
    if kind == "share":
        on = [T("one"), T("two"), T("Earth"), T("Nokia", 1), T("Nokia", 1) + .15]
        for k in range(10):
            x = 285 + k * 150; lit = k % 2 == 0 and t > on[k // 2]
            paste(im, ICONS["candybar"](GOLD if lit else (70, 78, 92)), x, 600, "mm", 1, .5 if not lit else lerp(.62, .5, ease((t - on[k // 2]) / .3)) , 0)
        d = ImageDraw.Draw(im); a = int(255 * ease((t - T("one")) / .4))
        d.text((W // 2, 330), "1 IN 2", font=font(DM, 170), fill=PAPER + (a,), anchor="mm")
        if t > T("smartphones"): d.text((W // 2, 850), "smartphones sold in 2007 were Nokias", font=font(PM, 40), fill=GOLD + (int(255 * ease((t - T("smartphones")) / .4)),), anchor="mm")
    elif kind == "cityman":
        paste(im, ICONS["brick"](None), 1340, 540, "mm", ease(p * 4), lerp(1.0, 1.08, p), -4)
        d = ImageDraw.Draw(im); d.text((260, 470), "1987", font=font(DM, 150), fill=GOLD + (int(255 * ease(p * 3)),), anchor="lm")
    elif kind == "weight":
        paste(im, ICONS["brick"](None), 1340, 540, "mm", 1, lerp(1.08, 1.14, p), -4)
        d = ImageDraw.Draw(im); v = int(800 * ease(min(1, p * 2.5)))
        d.text((260, 440), f"~{v} g", font=font(DM, 150), fill=PAPER, anchor="lm")
        if t > T("cost"): d.text((264, 580), "and a small fortune", font=font(DM, 64), fill=GOLD + (int(255 * ease((t - T("cost")) / .6)),), anchor="lm")
    elif kind == "gorba":
        paste(im, ICONS["brick"](None), 1460, 540, "mm", 1, lerp(1.0, 1.06, p), -8)
        if t > T("Gorba") - .2: d = ImageDraw.Draw(im); d.text((260, 540), "\u201cthe Gorba\u201d", font=font(DM, 170), fill=GOLD + (int(255 * ease((t - T("Gorba") + .2) / .7)),), anchor="lm")
    return im

def TYPE_T(txt): return min(.6, .045 * len(txt))

def shot_frame(i, t):
    t0, kind, src, par, lab = S[i]; t1 = ENDS[i]; p = (t - t0) / max(t1 - t0, .1)
    if kind == "clip":
        d = f"/tmp/shots/{i:02d}_{src}"; extract(src, par, t1 - t0, d)
        fs = sorted(glob.glob(d + "/*.jpg")); k = min(int((t - t0) * FPS), len(fs) - 1)
        im = Image.open(fs[k]).convert("RGB")
        z = lerp(1.0, 1.06, p); ww, hh = W / z, H_ / z
        im = im.crop((int((W - ww) / 2), int((H_ - hh) / 2), int((W + ww) / 2), int((H_ + hh) / 2))).resize((W, H_), Image.BILINEAR).convert("RGBA")
    elif kind == "photo":
        im = kb(photo(src), p, par["z"], par["pan"], par.get("c", (.5, .5))).convert("RGBA")
    elif kind == "portrait":
        im = portrait(src, p)
    else:
        im = card(src, p, t)
    if src in CRED and kind in ("photo", "portrait"):
        c = CRED[src]; who = c["author"].replace("Unknown author", "").replace("Unknown photographer", "").strip() or "unknown"
        paste(im, text_layer(f"Photo: {who[:40]} / {c['license']} / Wikimedia Commons", PM, 20, (200, 196, 186)), W - 40, H_ - 34, "rm", .75)
    if lab:
        im.alpha_composite(grad()); a = 1 if t - t0 > .3 else 0
        if a > 0:
            n = int(len(lab[0]) * min(1, (t - t0 - .3) / TYPE_T(lab[0])) + .999)
            if n > 0: paste(im, text_layer(lab[0][:n], DM, 66, PAPER), 90, 905, "lm", 1)
            if lab[1]: paste(im, text_layer(lab[1], PM, 30, GOLD), 92, 975, "lm", ease((t - t0 - .3 - TYPE_T(lab[0])) / .4))
    return im

def frame(t):
    i = max(k for k, s in enumerate(S) if s[0] <= t); im = shot_frame(i, t)
    # dissolve curto quando a cena muda de tipo (filme -> foto/cartão), corte seco entre filmes
    if i > 0 and t - S[i][0] < .25 and S[i][1] != S[i - 1][1]:
        prev = shot_frame(i - 1, t); im = Image.blend(prev, im, ease((t - S[i][0]) / .25))
    im.alpha_composite(vignette())
    if t < .8: im = Image.blend(Image.new("RGBA", (W, H_), (0, 0, 0, 255)), im, t / .8)
    if t > TOTAL - 1.2: im = Image.blend(im, Image.new("RGBA", (W, H_), (0, 0, 0, 255)), min(1, (t - TOTAL + 1.2) / 1.2))
    out = grain(im.convert("RGB"), 9); return out

def work(rng):
    for f in rng:
        p = f"{HERE}/frames/f{f:05d}.jpg"
        if not os.path.exists(p): random.seed(f); frame(f / FPS).save(p, quality=90)

if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "still":
        for t in map(float, sys.argv[2:]): random.seed(1); frame(t).save(f"/tmp/v4_{t:.1f}.jpg", quality=88)
    elif cmd == "render":
        os.makedirs(HERE + "/frames", exist_ok=True); n = int(TOTAL * FPS)
        # extrai os trechos antes (em série) e depois desenha os quadros em paralelo
        for i, s in enumerate(S):
            if s[1] == "clip": extract(s[2], s[3], ENDS[i] - s[0], f"/tmp/shots/{i:02d}_{s[2]}")
        import multiprocessing as mp
        chunks = [range(a, min(a + 48, n)) for a in range(0, n, 48)]
        with mp.get_context("fork").Pool(4) as pool: list(pool.imap_unordered(work, chunks))
        print("frames", n, "total", round(TOTAL, 2))
