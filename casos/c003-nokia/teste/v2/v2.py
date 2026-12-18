# Teste 2: estilo documentário (filmes de arquivo em domínio público + fotos com movimento + trilha real + voz de narrador)
import sys, os, json, subprocess, glob, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE + "/../../../../motor"); sys.path.insert(0, HERE + "/../..")
from bae import *
import icons_nokia  # noqa
W, H_ = 1920, 1080; FPS = 24; OFF = 1.0
IA = "/tmp/ia"; IMG = HERE + "/../img"
w = json.load(open(HERE + "/audio/t2.words.json"))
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
 (0.0, "clip", "TreestoT1937", 272, None),
 (T("In"), "photo", "03810", dict(z=(1.05, 1.15), pan=(.4, 0)), ("Finland, 1865", "")),
 (T("named"), "clip", "TreestoT1937", 301, None),
 (T("rapids"), "clip", "TreestoT1937", 496, None),
 (T("in", 1) if False else T("Finland"), "photo", "03806", dict(z=(1.12, 1.03), pan=(.3, 0)), ("Grand Duchy of Finland", "part of the Russian Empire")),
 (T("A"), "clip", "TreestoT1937", 541, None),
 (T("small"), "photo", "03811", dict(z=(1.03, 1.12), pan=(-.3, .2)), ("Nokia, Finland", "the town that named the company")),
 (T("For"), "clip", "TreestoT1937", 661, None),
 (T("kind"), "clip", "TreestoT1937", 752, None),
 (T("Paper"), "clip", "TreestoT1937", 812, None),
 (T("rubber"), "clip", "WhiteAmm1942", 209, None),
 (T("car"), "clip", "WhiteAmm1942", 214, None),
 (T("electrical"), "clip", "SingingW1951", 41, None),
 (T("Plenty"), "clip", "PatheNew1936", 736, None),
 (T("long", 2), "clip", "PatheNew1936", 121, None),
 (T("The"), "clip", "SingingW1951", 3, None),
 (T("radio"), "clip", "SingingW1951", 44, None),
 (T("eighties"), "card", "cityman", None, ("Mobira Cityman", "one of the first handheld phones")),
 (T("It"), "card", "weight", None, None),
 (T("In", 3), "photo", "03809", dict(z=(1.02, 1.12), pan=(0, -.3)), ("Helsinki", "1989: Gorbachev calls Moscow on a Cityman")),
 (T("After"), "card", "gorba", None, None),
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
        im = Image.open(f"{IMG}/{name}.jpg").convert("RGB"); ww, hh = im.size; c = int(min(ww, hh) * .045)
        im = im.crop((c, c, ww - c, hh - int(c * 2.2)))
        r = max(W / im.width, H_ / im.height) * 1.2; im = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
        # meio-termo entre cor e P&B para combinar com os filmes de arquivo
        g = im.convert("L").convert("RGB"); im = Image.blend(im, g, .55)
        PH[name] = im
    return PH[name]
def kb(im, p, z, pan):
    zz = lerp(z[0], z[1], ease_io(p)); ww, hh = W * 1.2 / zz * (im.width / (W * 1.2)), H_ * 1.2 / zz * (im.height / (H_ * 1.2))
    ww, hh = min(ww, im.width), min(hh, im.height)
    cx = im.width / 2 + pan[0] * p * (im.width - ww) / 2; cy = im.height / 2 + pan[1] * p * (im.height - hh) / 2
    return im.crop((int(cx - ww / 2), int(cy - hh / 2), int(cx + ww / 2), int(cy + hh / 2))).resize((W, H_), Image.BILINEAR)

GRAD = None
def grad():
    global GRAD
    if GRAD is None:
        g = Image.new("L", (1, H_)); [g.putpixel((0, y), int(210 * max(0, (y - H_ * .55) / (H_ * .45)) ** 1.3)) for y in range(H_)]
        GRAD = Image.merge("RGBA", [Image.new("L", (W, H_), 4)] * 3 + [g.resize((W, H_))])
    return GRAD
VIG = None
def vignette():
    global VIG
    if VIG is None:
        y, x = np.mgrid[0:H_, 0:W]; d = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H_ / 2) / (H_ / 2)) ** 2)
        a = (np.clip(d - .55, 0, 1) ** 1.6 * 230).astype(np.uint8); VIG = Image.merge("RGBA", [Image.new("L", (W, H_), 0)] * 3 + [Image.fromarray(a)])
    return VIG

def card(kind, p, t):
    im = grid_bg(W, H_, step=60).convert("RGBA")
    if kind == "cityman":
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

def shot_frame(i, t):
    t0, kind, src, par, lab = S[i]; t1 = ENDS[i]; p = (t - t0) / max(t1 - t0, .1)
    if kind == "clip":
        d = f"/tmp/shots/{i:02d}_{src}"; extract(src, par, t1 - t0, d)
        fs = sorted(glob.glob(d + "/*.jpg")); k = min(int((t - t0) * FPS), len(fs) - 1)
        im = Image.open(fs[k]).convert("RGB")
        z = lerp(1.0, 1.06, p); ww, hh = W / z, H_ / z
        im = im.crop((int((W - ww) / 2), int((H_ - hh) / 2), int((W + ww) / 2), int((H_ + hh) / 2))).resize((W, H_), Image.BILINEAR).convert("RGBA")
    elif kind == "photo":
        im = kb(photo(src), p, par["z"], par["pan"]).convert("RGBA")
    else:
        im = card(src, p, t)
    if lab:
        im.alpha_composite(grad()); a = ease((t - t0 - .4) / .8)
        if a > 0:
            paste(im, text_layer(lab[0], DM, 66, PAPER), 90, 905, "lm", a)
            if lab[1]: paste(im, text_layer(lab[1], PM, 30, GOLD), 92, 975, "lm", a)
    return im

def frame(t):
    i = max(k for k, s in enumerate(S) if s[0] <= t); im = shot_frame(i, t)
    # dissolve curto quando a cena muda de tipo (filme -> foto/cartão), corte seco entre filmes
    if i > 0 and t - S[i][0] < .5 and S[i][1] != S[i - 1][1]:
        prev = shot_frame(i - 1, t); im = Image.blend(prev, im, ease((t - S[i][0]) / .5))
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
        for t in map(float, sys.argv[2:]): random.seed(1); frame(t).save(f"/tmp/v2_{t:.1f}.jpg", quality=88)
    elif cmd == "render":
        os.makedirs(HERE + "/frames", exist_ok=True); n = int(TOTAL * FPS)
        # extrai os trechos antes (em série) e depois desenha os quadros em paralelo
        for i, s in enumerate(S):
            if s[1] == "clip": extract(s[2], s[3], ENDS[i] - s[0], f"/tmp/shots/{i:02d}_{s[2]}")
        import multiprocessing as mp
        chunks = [range(a, min(a + 48, n)) for a in range(0, n, 48)]
        with mp.get_context("fork").Pool(4) as pool: list(pool.imap_unordered(work, chunks))
        print("frames", n, "total", round(TOTAL, 2))
