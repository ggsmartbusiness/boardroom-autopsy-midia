# Motor v2 · cenas: camada por cima do motor/doc.py (nada lá foi alterado).
# Lê storyboard.json e entrega quadros em 9:16 ou 16:9. Acrescenta: abertura sem tela preta, texto de gancho,
# enquadramento + movimento de câmera por nome, transições, tarja de lugar/data legível e cenas animadas (cenas.html).
import sys, os, json, glob, hashlib, subprocess, random, copy
V2 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(V2)); sys.path.insert(0, V2)
from doc import *
from doc import Doc

FORMATOS = {"9x16": (1080, 1920), "16x9": (1920, 1080)}
SAFE = {"9x16": (80, 250, 1000, 1290), "16x9": (140, 90, 1780, 960)}   # área útil dos textos; no 9:16 a legenda fica em y 1330-1470
LEG = (80, 1330, 1000, 1470)
QUADRO = {"geral": 1.0, "medio": 1.3, "close": 1.6, "detalhe": 1.9}
CAMERA = ["aproxima", "afasta", "esquerda", "direita", "sobe", "desce", "soco", "parada"]
TRANS = {"corte": 0, "dissolver": .3, "zoom": .28, "deslizar": .3, "flash": .2, "cortina": .36}
VOZ_PPS = 2.8   # palavras por segundo usadas só enquanto a voz não foi gravada

def carrega(pasta):
    sb = json.load(open(f"{pasta}/storyboard/storyboard.json")); bl = json.load(open(f"{pasta}/roteiro/blocks.json"))
    return sb, bl

def _enc(txt, fn, size, maxw):
    while size > 20 and ImageDraw.Draw(Image.new("L", (1, 1))).textlength(txt, font=font(fn, size)) > maxw: size -= 2
    return size

class Cenas(Doc):
    def __init__(s, pasta, formato):
        s.pasta = os.path.abspath(pasta); s.fmt = formato; sb, bl = carrega(s.pasta); s.sb = sb
        ordem = sb.get("blocos") or [b for b, _ in bl]
        TL = Timeline(bl, s.pasta + "/audios", ordem, start=.08, tail=sb.get("respiro", 1.0), gaps=sb.get("pausas"), wps=VOZ_PPS)
        super().__init__(s.pasta, TL, formato, vertical=formato == "9x16")
        s.img = s.pasta + "/imagens"; cp = s.img + "/credits.json"; s.cred = json.load(open(cp)) if os.path.exists(cp) else {}
        s.tmp = f"/tmp/motor_v2/{os.path.basename(s.pasta)}_{formato}"; os.makedirs(s.tmp, exist_ok=True)
        s._gl = {}; s._monta()

    def clip(s, i, src, par, dur, t, t0):
        # o motor/doc.py guarda o clipe só por formato + número da cena; aqui a chave inclui o arquivo, para um vídeo não herdar o desenho de outro
        st = os.stat(src); k = f"{os.path.abspath(src)}|{st.st_mtime_ns}|{st.st_size}|{par}|{dur:.3f}"; n = s.name
        s.name = f"{n}_{hashlib.md5(k.encode()).hexdigest()[:12]}"
        try: return super().clip(i, src, par, dur, t, t0)
        finally: s.name = n

    # ---------- storyboard -> cenas ----------
    def quando(s, em, bloco):
        return 0.0 if em in ("inicio", 0) else s.TL.A(bloco, em) if em else s.TL.START[bloco]
    def _monta(s):
        b = s.TL.ORDER[0]; s.cenas = []
        for c in s.sb["cenas"]:
            c = copy.deepcopy(c); b = c.get("bloco", b); c["bloco"] = b
            c["t0"] = 0.0 if not s.cenas else s.quando(c.get("em"), b); s.cenas.append(c)
        for k, c in enumerate(s.cenas[1:], 1):
            if c["t0"] <= s.cenas[k - 1]["t0"]: raise SystemExit(f"storyboard fora de ordem: cena {k + 1} ({c.get('em')!r}) começa em {c['t0']:.1f} s, antes da anterior")
        for k, c in enumerate(s.cenas):
            c["t1"] = s.cenas[k + 1]["t0"] if k + 1 < len(s.cenas) else s.TOTAL; c["dur"] = c["t1"] - c["t0"]
            c.setdefault("transicao", "corte"); c.setdefault("quadro", "geral"); c.setdefault("camera", "aproxima")
            for campo, ok in (("transicao", TRANS), ("quadro", QUADRO), ("camera", CAMERA)):
                if c[campo] not in ok: raise SystemExit(f"cena {k + 1}: {campo} {c[campo]!r} não existe (use {', '.join(ok)})")
            if c["tipo"] == "anima": s._tempos(c["dados"], c)
        s.shots = [(c["t0"], c["tipo"], c.get("imagem") or c.get("modelo") or c.get("video"), c, c.get("legenda")) for c in s.cenas]
    def _tempos(s, o, c):   # "em": "frase" dentro dos dados vira o instante relativo em que a frase é dita
        if isinstance(o, dict):
            for a, b in (("em", "t"), ("risca_em", "risca")):
                if a in o: o[b] = round(max(0, s.TL.A(c["bloco"], o.pop(a)) - c["t0"]), 3)
            for v in list(o.values()): s._tempos(v, c)
        elif isinstance(o, list):
            for v in o: s._tempos(v, c)

    # ---------- cenas animadas ----------
    def _dir(s, c):
        k = json.dumps([c["modelo"], c["dados"], c.get("fundo"), c.get("nitido"), round(c["dur"], 2)], sort_keys=True) + open(V2 + "/cenas.html").read()
        return f"{s.tmp}/anima_{hashlib.md5(k.encode()).hexdigest()[:12]}"
    def anima(s, pedidos):
        """filma os quadros que faltam; pedidos = {índice da cena: [quadros]}"""
        L = []
        for i, qs in pedidos.items():
            c = s.cenas[i]; d = s._dir(c); qs = [q for q in qs if not os.path.exists(f"{d}/{q:05d}.jpg")]
            if not qs and os.path.exists(d + "/caixas.json"): continue
            f = c.get("fundo"); f = "file://" + glob.glob(f"{s.img}/{f}.*")[0] if f else None
            L.append(dict(modelo=c["modelo"], dados=c["dados"], dur=c["dur"], fundo=f, nitido=c.get("nitido"), out=d, quadros=qs))
        if not L: return
        L.sort(key=lambda x: -len(x["quadros"])); j = s.tmp + "/job.json"
        json.dump(dict(W=s.W, H=s.H, fps=FPS, safe=SAFE[s.fmt], cenas=L), open(j, "w"))
        subprocess.run(["node", V2 + "/anima.js", j], check=True)
    def q_anima(s, i, t):   # quadros da cena mostrados na tela, contando a sobra usada na transição seguinte
        return max(0, int(round((t - s.cenas[i]["t0"]) * FPS)))

    # ---------- câmera ----------
    def camera(s, c, p, t):
        im = s.photo(c["imagem"], c.get("cor", False)); z = QUADRO[c["quadro"]] * c.get("zoom", 1); m = c["camera"]
        e = min(1.1, .75 * p + .25 * ease_io(p)); f = c.get("foco_vertical" if s.vert else "foco_horizontal") or c.get("foco") or (.5, .5); dx = dy = 0
        if m == "aproxima": z *= 1 + .14 * e
        elif m == "afasta": z *= 1.14 - .14 * min(e, 1)
        elif m == "soco": z *= 1 + .22 * ease((t - c["t0"] - .12) / .22) + .04 * e
        elif m != "parada": z = max(z, 1.16); dx, dy = {"esquerda": (-1, 0), "direita": (1, 0), "sobe": (0, -1), "desce": (0, 1)}[m]
        ww, hh = s.W * 1.2 / z, s.H * 1.2 / z; cx, cy = f[0] * im.width + dx * (e - .5) * ww * .14, f[1] * im.height + dy * (e - .5) * hh * .14
        cx = min(max(cx, ww / 2), im.width - ww / 2); cy = min(max(cy, hh / 2), im.height - hh / 2)
        return im.resize((s.W, s.H), Image.BILINEAR, box=(cx - ww / 2, cy - hh / 2, cx + ww / 2, cy + hh / 2))   # recorte fracionário: sem tremidinha

    # ---------- textos sobre a foto ----------
    def _escuro(s, onde):
        if onde not in s._gl:
            y = np.linspace(0, 1, s.H)[:, None]; a = np.clip(1 - y / .62, 0, 1) if s.vert else np.clip((y - .25) / .75, 0, 1)
            s._gl[onde] = Image.merge("RGBA", [Image.new("L", (s.W, s.H), 6)] * 3 + [Image.fromarray((np.repeat(a, s.W, 1) ** .7 * 215).astype(np.uint8))])
        return s._gl[onde]
    def gancho_layout(s, txt):
        size = 124 if s.vert else 130; maxw = SAFE[s.fmt][2] - SAFE[s.fmt][0]; ws = txt.upper().split()
        while True:
            fn = font(AB, size); L, cur = [], []; tam = lambda w: fn.getlength(" ".join(w).replace("*", ""))
            for w in ws:
                if cur and tam(cur + [w]) > maxw: L.append(cur); cur = []
                cur.append(w)
            L.append(cur); h = len(L) * size * 1.06
            if all(tam(l) <= maxw for l in L) and len(L) <= (4 if s.vert else 3): break
            size -= 4
        y = 330 if s.vert else s.H - 130 - h
        return size, L, SAFE[s.fmt][0], y, h
    def gancho(s, im, txt, dt, fim):
        size, L, x0, y0, h = s.gancho_layout(txt); a = min(1, max(0, (fim - dt) / .15)); fn = font(AB, size)
        if a <= 0: return
        g = s._escuro("g"); im.alpha_composite(g if a == 1 else Image.merge("RGBA", [*g.split()[:3], g.split()[3].point(lambda v: int(v * a))]))
        k = f"{txt}"; ly = s._gl.get(k)
        if ly is None:
            ly = Image.new("RGBA", (s.W, int(h) + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(ly); hot = False
            for n, l in enumerate(L):
                x = x0
                for w in l:
                    hot |= w.startswith("*"); w_ = w.replace("*", ""); d.text((x, n * size * 1.06), w_, font=fn, fill=GOLD if hot else PAPER, stroke_width=3, stroke_fill=(10, 10, 12)); x += fn.getlength(w_ + " ")
                    if w.rstrip(".,!?").endswith("*"): hot = False
            s._gl[k] = ly
        paste(im, ly, s.W / 2, y0 + ly.height / 2, "mm", a, 1 + .07 * (1 - ease(dt / .35)))
    def tarja_box(s, lab):
        maxw = SAFE[s.fmt][2] - SAFE[s.fmt][0] - 60; a = _enc(lab[0], DM, 68, maxw); b = _enc(lab[1], PM, 34, maxw) if lab[1] else 0
        w = max(font(DM, a).getlength(lab[0]), font(PM, b).getlength(lab[1]) if b else 0) + 60; h = 104 + (52 if b else 0)
        x = SAFE[s.fmt][0]; y = 250 if s.vert else s.H - 120 - h
        return x, y, x + w, y + h, a, b
    def tarja(s, im, lab, dt):
        if dt < .12: return
        x0, y0, x1, y1, a, b = s.tarja_box(lab); w = int((x1 - x0) * ease((dt - .12) / .35)); ly = Image.new("RGBA", (int(x1 - x0), y1 - y0), (12, 14, 20, 225)); d = ImageDraw.Draw(ly)
        n = int(len(lab[0]) * min(1, max(0, dt - .25) / s.type_t(lab[0])) + .999); d.text((36, 52), lab[0][:n], font=font(DM, a), fill=PAPER, anchor="lm")
        if b and dt > .45: d.text((36, 116), lab[1], font=font(PM, b), fill=GOLD, anchor="lm")
        d.rectangle([0, 0, 10, ly.height], fill=RED); im.alpha_composite(ly.crop((0, 0, max(1, w), ly.height)), (x0, y0))

    # ---------- quadro final ----------
    def shot_frame(s, i, t):
        c = s.cenas[i]; k = c["tipo"]; dt = t - c["t0"]; p = dt / max(c["dur"], .1)
        if k == "foto": im = s.camera(c, p, t).convert("RGBA")
        elif k == "retrato": im = s.portrait(c["imagem"], min(p, 1), bool(c.get("legenda")))
        elif k == "anima": im = Image.open(f"{s._dir(c)}/{s.q_anima(i, t):05d}.jpg").convert("RGBA")
        elif k == "filme": im = s.clip(i, f"{s.pasta}/videos/{c['video']}", dict(ss=c.get("ss", 0)), c["dur"], t, c["t0"]).convert("RGBA")
        else: raise SystemExit(f"tipo de cena desconhecido: {k}")
        if k != "anima": im.alpha_composite(s.vignette())
        if c.get("gancho"): s.gancho(im, c["gancho"], dt, c.get("gancho_ate", c["dur"] + 1))
        if c.get("legenda"): s.tarja(im, c["legenda"], dt)
        nome = c.get("imagem") or c.get("fundo")
        if nome in s.cred:
            r = s.cred[nome]; who = r["author"].replace("Unknown author", "").replace("Unknown photographer", "").strip() or "unknown"
            paste(im, text_layer(f"Photo: {who[:40]} / {r['license']} / Wikimedia Commons", PM, 20, (200, 196, 186)), s.W - 40, int(s.H * .055) if s.vert else s.H - 34, "rm", .75)
        return im
    def _z(s, im, z):
        w, h = s.W / z, s.H / z; return im.resize((s.W, s.H), Image.BILINEAR, box=((s.W - w) / 2, (s.H - h) / 2, (s.W + w) / 2, (s.H + h) / 2))
    def frame(s, t):
        i = max(k for k, x in enumerate(s.cenas) if x["t0"] <= t + 1e-6); c = s.cenas[i]; im = s.shot_frame(i, t); D = TRANS[c["transicao"]]
        x = (t - c["t0"]) / D if D and i else 1
        if x < 1:
            tr = c["transicao"]; e = ease_io(x)
            if tr == "flash": im = Image.blend(im, Image.new("RGBA", im.size, (244, 232, 208, 255)), .55 * (1 - x))
            else:
                a = s.shot_frame(i - 1, t)
                if tr == "dissolver": im = Image.blend(a, im, e)
                elif tr == "zoom": im = Image.blend(s._z(a, 1 + .5 * e), s._z(im, 1.25 - .25 * e), e)
                elif tr == "cortina":
                    xx = int(ease_io(x) * (s.W + 60)); r = a.copy(); r.paste(im.crop((0, 0, min(xx, s.W), s.H)), (0, 0)); ImageDraw.Draw(r).rectangle([xx - 60, 0, xx, s.H], fill=RED + (255,)); im = r
                else:   # deslizar, com borrão de movimento
                    e = ease_io(x); dx = int(e * s.W); r = Image.new("RGBA", im.size); r.paste(a, (-dx, 0)); r.paste(im, (s.W - dx, 0)); b = int(1 + 22 * np.sin(np.pi * x)); im = r.resize((max(1, s.W // b), s.H), Image.BOX).resize((s.W, s.H), Image.BILINEAR)
        f = s.sb.get("fecho", .3 if s.vert else 1.2)
        if t > s.TOTAL - f: im = Image.blend(im, Image.new("RGBA", im.size, (0, 0, 0, 255)), min(1, (t - s.TOTAL + f) / f))
        return grain(im.convert("RGB"), 6)

    def prepara(s, tempos=None):
        ped = {}
        for i, c in enumerate(s.cenas):
            if c["tipo"] != "anima": continue
            if tempos is None: ped[i] = range(int((c["dur"] + .4) * FPS) + 2)
            else: ped[i] = sorted({s.q_anima(i, t) for t in tempos if c["t0"] - 1e-6 <= t <= c["t1"] + .4})
        s.anima({i: list(q) for i, q in ped.items()})
    def still(s, t): s.prepara([t]); random.seed(1); return s.frame(t)
    def _work(s, rng):
        for f in rng: random.seed(f); s.frame(f / FPS).save(f"{s.tmp}/quadros/f{f:05d}.jpg", quality=92)
    def render(s):
        import shutil, doc, multiprocessing as mp
        s.prepara(); shutil.rmtree(s.tmp + "/quadros", ignore_errors=True); os.makedirs(s.tmp + "/quadros"); n = int(s.TOTAL * FPS)
        for i, c in enumerate(s.cenas):
            if c["tipo"] == "filme": s.clip(i, f"{s.pasta}/videos/{c['video']}", dict(ss=c.get("ss", 0)), c["dur"], c["t0"], c["t0"])
        doc._CUR = s
        with mp.get_context("fork").Pool(4) as pool: list(pool.imap_unordered(doc._work, [range(a, min(a + 24, n)) for a in range(0, n, 24)]))
        return n
