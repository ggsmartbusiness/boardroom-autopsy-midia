# Boardroom Autopsy · motor documentário (estilo aprovado pela pessoa em 22/12/2026: teste v4 do Nokia)
# Fotos reais com licença livre (Commons) com movimento, closes dentro da mesma foto, datas "datilografadas",
# cartões de dados desenhados, cortes de 2-3 s, efeitos sonoros sintetizados e trilha real que abaixa sob a voz.
#
# Uso num caso (ver casos/c003-nokia/teste/v4/v4.py como exemplo de ritmo):
#   from doc import *
#   TL = Timeline(BL, HERE + "/audio", ORDER, gaps={...}, tail=3.0); A = TL.A
#   D = Doc(HERE, TL, "longo")                 # ou Doc(HERE, TL, "s1", vertical=True) para short 1080x1920
#   D.shots = [(A("c1", "In 2007"), "photo", "n95", dict(z=(1.0, 1.14), pan=(0, 0)), None), ...]
#   D.main()
# Comandos: check | still t1 t2 ... | render | mix trilha1.mp3 [trilha2.mp3 ...] | tm
# Tipos de cena (tupla: início, tipo, fonte, parâmetros, legenda (linha1, linha2) ou None):
#   photo    : img/<fonte>.jpg em tela cheia. z=(zoom ini, fim), pan=(x, y) de -1 a 1, c=(cx, cy) centro inicial 0-1 (close),
#              color=True mantém a cor (padrão: meio dessaturada).
#   portrait : foto pequena ou vertical numa moldura sobre fundo escuro desfocado.
#   card     : fonte = função f(p, t, W, H) -> imagem RGBA (gráficos, números, manchetes desenhadas com bae.py).
#   title    : fonte = ("CHAPTER 2", "The Pivot"): cartão de capítulo com título datilografado e impacto.
#   clip     : fonte = caminho de um filme (archive.org, domínio público); parâmetros ss=segundo inicial, vf=filtro extra opcional.
import sys, os, json, glob, subprocess, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bae import *
from bae import Timeline
import numpy as np

FPS = 24
MAXSHOT = 4.5  # nenhuma cena deve passar disso (o "check" avisa); a média deve ficar em 2-3 s

_CUR = None
def _work(rng): _CUR._work(rng)

class Doc:
    def __init__(s, here, TL, name, vertical=False, desat=.5):
        s.here, s.TL, s.name, s.vert, s.desat = here, TL, name, vertical, desat
        s.W, s.H = (1080, 1920) if vertical else (1920, 1080)
        s.img = here + "/img"; cp = s.img + "/credits.json"
        s.cred = json.load(open(cp)) if os.path.exists(cp) else {}
        s.TOTAL = TL.TOTAL; s.shots = []; s._ph = {}; s._pt = {}; s._grad = None; s._vig = None

    # ---------- utilidades ----------
    def ends(s): return [x[0] for x in s.shots[1:]] + [s.TOTAL]
    def type_t(s, txt): return min(.6, .045 * len(txt))
    def _open(s, name): return Image.open(glob.glob(f"{s.img}/{name}.*")[0]).convert("RGB")

    def photo(s, name, color=False):
        k = (name, color)
        if k not in s._ph:
            im = s._open(name); r = max(s.W / im.width, s.H / im.height) * 1.2
            im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.LANCZOS)
            if not color: im = Image.blend(im, im.convert("L").convert("RGB"), s.desat)
            s._ph[k] = im
        return s._ph[k]

    def kb(s, im, p, z, pan, c=(.5, .5)):
        W, H = s.W, s.H; e = ease_io(p); zz = lerp(z[0], z[1], e); ww, hh = W * 1.2 / zz, H * 1.2 / zz
        cx = c[0] * im.width + pan[0] * e * W * .12 / zz; cy = c[1] * im.height + pan[1] * e * H * .12 / zz
        cx = min(max(cx, ww / 2), im.width - ww / 2); cy = min(max(cy, hh / 2), im.height - hh / 2)
        return im.crop((int(cx - ww / 2), int(cy - hh / 2), int(cx + ww / 2), int(cy + hh / 2))).resize((W, H), Image.BILINEAR)

    def portrait(s, name, p, side):
        W, H = s.W, s.H
        if name not in s._pt:
            im = s._open(name); im = Image.blend(im, im.convert("L").convert("RGB"), s.desat * .8)
            r = min((H * (.6 if s.vert else .76)) / im.height, (W * .8 if s.vert else W * .55) / im.width); im = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
            fr = Image.new("RGB", (im.width + 28, im.height + 28), (226, 218, 200)); fr.paste(im, (14, 14))
            bg = im.convert("L").resize((max(1, W // 8), max(1, H // 8))).filter(ImageFilter.GaussianBlur(6)).resize((W, H))
            bg = Image.blend(bg.convert("RGB"), Image.new("RGB", (W, H), (12, 12, 14)), .72)
            s._pt[name] = (bg, fr.convert("RGBA"))
        bg, fr = s._pt[name]; im = bg.convert("RGBA")
        x, y = (W // 2, int(H * .53)) if s.vert else ((W // 2 + 300) if side else W // 2, H // 2 - 20)
        paste(im, fr, x, y, "mm", 1, lerp(1.0, 1.1, ease_io(p)), 0)
        return im

    def title(s, src, t, t0):
        W, H = s.W, s.H; im = grid_bg(W, H, step=60).convert("RGBA"); d = ImageDraw.Draw(im)
        a = int(255 * ease((t - t0) / .4)); cx = W // 2
        d.text((cx, H // 2 - 110), src[0], font=font(PM, 40), fill=GOLD + (a,), anchor="mm")
        n = int(len(src[1]) * min(1, max(0, (t - t0 - .3)) / s.type_t(src[1])) + .999)
        if n: d.text((cx, H // 2 + 10), src[1][:n], font=font(DM, 110 if not s.vert else 90), fill=PAPER, anchor="mm")
        return im

    def clip(s, i, src, par, dur, t, t0):
        d = f"/tmp/doc_shots/{s.name}_{i:03d}"
        if not glob.glob(d + "/*.jpg"):
            os.makedirs(d, exist_ok=True)
            vf = f"fps={FPS},scale={s.W}:{s.H}:force_original_aspect_ratio=increase,crop={s.W}:{s.H},eq=contrast=1.12:brightness=-0.02"
            if par.get("vf"): vf = par["vf"] + "," + vf
            subprocess.run(["ffmpeg", "-v", "error", "-ss", str(par.get("ss", 0)), "-t", f"{dur + .5:.2f}", "-i", src, "-vf", vf, "-q:v", "3", d + "/%04d.jpg"], check=True)
        fs = sorted(glob.glob(d + "/*.jpg")); im = Image.open(fs[min(int((t - t0) * FPS), len(fs) - 1)]).convert("RGB")
        z = lerp(1.0, 1.06, (t - t0) / max(dur, .1)); ww, hh = s.W / z, s.H / z
        return im.crop((int((s.W - ww) / 2), int((s.H - hh) / 2), int((s.W + ww) / 2), int((s.H + hh) / 2))).resize((s.W, s.H), Image.BILINEAR)

    def grad(s):
        if s._grad is None:
            W, H = s.W, s.H; g = Image.new("L", (1, H))
            for y in range(H):
                f = (H * .22 - y) / (H * .22) if s.vert else (y - H * .5) / (H * .5)
                g.putpixel((0, y), int(235 * max(0, f) ** 1.1))
            s._grad = Image.merge("RGBA", [Image.new("L", (W, H), 4)] * 3 + [g.resize((W, H))])
        return s._grad

    def vignette(s):
        if s._vig is None:
            W, H = s.W, s.H; y, x = np.mgrid[0:H, 0:W]; d = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2)
            a = (np.clip(d - .55, 0, 1) ** 1.6 * 230).astype(np.uint8); s._vig = Image.merge("RGBA", [Image.new("L", (W, H), 0)] * 3 + [Image.fromarray(a)])
        return s._vig

    # ---------- quadros ----------
    def shot_frame(s, i, t):
        t0, kind, src, par, lab = s.shots[i]; par = par or {}; t1 = s.ends()[i]; p = (t - t0) / max(t1 - t0, .1)
        if kind == "photo": im = s.kb(s.photo(src, par.get("color", False)), p, par.get("z", (1.0, 1.12)), par.get("pan", (0, 0)), par.get("c", (.5, .5))).convert("RGBA")
        elif kind == "portrait": im = s.portrait(src, p, bool(lab))
        elif kind == "card": im = src(p, t, s.W, s.H).convert("RGBA")
        elif kind == "title": im = s.title(src, t, t0)
        elif kind == "clip": im = s.clip(i, src, par, t1 - t0, t, t0).convert("RGBA")
        else: raise ValueError(kind)
        if kind in ("photo", "portrait") and src in s.cred:
            c = s.cred[src]; who = c["author"].replace("Unknown author", "").replace("Unknown photographer", "").strip() or "unknown"
            y = int(s.H * .055) if s.vert else s.H - 34
            paste(im, text_layer(f"Photo: {who[:40]} / {c['license']} / Wikimedia Commons", PM, 20, (200, 196, 186)), s.W - 40, y, "rm", .75)
        if lab and t - t0 > .3:
            im.alpha_composite(s.grad()); x, y1, y2 = (70, int(s.H * .11), int(s.H * .11) + 72) if s.vert else (90, 905, 975)
            n = int(len(lab[0]) * min(1, (t - t0 - .3) / s.type_t(lab[0])) + .999)
            if n > 0: paste(im, text_layer(lab[0][:n], DM, 66 if not s.vert else 60, PAPER), x, y1, "lm", 1)
            if lab[1]: paste(im, text_layer(lab[1], PM, 30, GOLD), x + 2, y2, "lm", ease((t - t0 - .3 - s.type_t(lab[0])) / .4))
        return im

    def frame(s, t):
        i = max(k for k, x in enumerate(s.shots) if x[0] <= t); im = s.shot_frame(i, t)
        if i > 0 and t - s.shots[i][0] < .25 and s.shots[i][1] != s.shots[i - 1][1]:
            im = Image.blend(s.shot_frame(i - 1, t), im, ease((t - s.shots[i][0]) / .25))
        im.alpha_composite(s.vignette()); blk = Image.new("RGBA", (s.W, s.H), (0, 0, 0, 255))
        if t < .8: im = Image.blend(blk, im, t / .8)
        if t > s.TOTAL - 1.2: im = Image.blend(im, blk, min(1, (t - s.TOTAL + 1.2) / 1.2))
        return grain(im.convert("RGB"), 9)

    def _work(s, rng):
        for f in rng:
            p = f"{s.here}/frames_{s.name}/f{f:05d}.jpg"
            if not os.path.exists(p): random.seed(f); s.frame(f / FPS).save(p, quality=90)

    # ---------- conferência ----------
    def check(s):
        s.shots.sort(key=lambda x: x[0]); e = s.ends(); L = [b - a[0] for a, b in zip(s.shots, e)]
        print(f"{s.name}: {len(s.shots)} cenas, total {s.TOTAL:.1f} s, média {sum(L) / len(L):.2f} s por cena")
        for a, l in zip(s.shots, L):
            if l > MAXSHOT: print(f"  LONGA {l:.1f} s em {a[0]:.1f}: {a[1]} {a[2] if isinstance(a[2], str) else ''}")
            if l < .6: print(f"  CURTA {l:.1f} s em {a[0]:.1f}: {a[1]}")
            if a[1] in ("photo", "portrait") and not glob.glob(f"{s.img}/{a[2]}.*"): print(f"  FALTA FOTO img/{a[2]}")
        if s.TL.missing: print("  frases não encontradas:", s.TL.missing)
        if s.TL.fallback: print("  frases com tempo estimado:", s.TL.fallback)

    # ---------- som ----------
    def sfx(s):
        SR = 48000; N = int((s.TOTAL + 1) * SR); out = np.zeros(N); rng = np.random.default_rng(3)
        def add(t, sig, g):
            i = int(max(0, t) * SR); j = min(N, i + len(sig)); out[i:j] += sig[:j - i] * g
        def lpf(x, a):
            y = np.empty_like(x); v = 0.0
            for k, xv in enumerate(x): v += a * (xv - v); y[k] = v
            return y
        def click(d=.012, a=.6):
            n = int(d * SR); return lpf(rng.standard_normal(n), a) * np.exp(-np.linspace(0, 8, n))
        n = int(.38 * SR); x = rng.standard_normal(n); av = np.linspace(.02, .25, n); wh = np.empty(n); v = 0.0
        for k in range(n): v += av[k] * (x[k] - v); wh[k] = v
        wh *= np.sin(np.linspace(0, np.pi, n)) ** 2
        tt = np.arange(SR) / SR; boom = np.sin(2 * np.pi * np.cumsum(70 * np.exp(-tt * 2) + 35) / SR) * np.exp(-tt * 3.5)
        sh = np.concatenate([click(.015, .5), np.zeros(int(.05 * SR)), click(.02, .35)])
        for i, (t0, kind, src, par, lab) in enumerate(s.shots):
            if i > 0: add(t0 - .2, wh, .22)
            if kind in ("photo", "portrait") and (i == 0 or s.shots[i - 1][2] != src): add(t0, sh, .16)
            if kind == "title" or (par or {}).get("boom"): add(t0, boom, .5)
            txt = src[1] if kind == "title" else (lab[0] if lab else "")
            if txt:
                T = s.type_t(txt); st = t0 + .3
                for k, ch in enumerate(txt):
                    if ch != " ": add(st + T * k / len(txt), click(.01, .7), .1 + .04 * rng.random())
        out = out / max(1e-9, np.abs(out).max()) * .5
        return out, SR

    def mix(s, tracks):
        """narração (blocos nos tempos da Timeline) + trilha(s) em sequência com crossfade, abaixando sob a voz + efeitos"""
        import wave
        SR = 48000; N = int((s.TOTAL + 1) * SR); narr = np.zeros(N, np.float32)
        for b in s.TL.ORDER:
            x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{s.here}/audio/{b}.wav", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                             capture_output=True, check=True).stdout, np.float32)
            i = int(s.TL.START[b] * SR); x = x[:max(0, N - i)]; narr[i:i + len(x)] += x
        fx, _ = s.sfx(); tmp = f"/tmp/doc_{s.name}"
        for nm, arr in (("narr", narr), ("fx", fx)):
            with wave.open(f"{tmp}_{nm}.wav", "wb") as f:
                f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(arr, -1, 1) * 32767).astype(np.int16).tobytes())
        # trilha: encadeia as faixas (repetindo a lista) com crossfade de 3 s até cobrir o vídeo
        lens = [float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", t], capture_output=True, text=True).stdout) for t in tracks]
        seq, tot, k = [], 0.0, 0
        while tot < s.TOTAL + 2: seq.append(tracks[k % len(tracks)]); tot += lens[k % len(tracks)] - 3; k += 1
        inp = sum([["-i", t] for t in seq], []); fc = "".join(f"[{q}]aresample=48000,aformat=channel_layouts=stereo[m{q}];" for q in range(len(seq)))
        last = "m0"
        for q in range(1, len(seq)): fc += f"[{last}][m{q}]acrossfade=d=3[x{q}];"; last = f"x{q}"
        subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", fc + f"[{last}]atrim=0:{s.TOTAL:.2f}[o]", "-map", "[o]", f"{tmp}_music.wav"], check=True)
        T = s.TOTAL
        fc = (f"[0]loudnorm=I=-16:TP=-1.5,aresample=48000,apad=whole_dur={T:.2f},asplit[v][sc];"
              f"[1]volume=0.32,afade=t=in:d=1.5,afade=t=out:st={T - 3:.2f}:d=3[m];[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[md];"
              f"[2]aresample=48000,volume=0.55[f];[v][md][f]amix=inputs=3:normalize=0:duration=first,alimiter=limit=0.95[a]")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{tmp}_narr.wav", "-i", f"{tmp}_music.wav", "-i", f"{tmp}_fx.wav", "-filter_complex", fc,
                        "-map", "[a]", "-ac", "2", f"{s.here}/mix_{s.name}.wav"], check=True)
        print("mix ok", f"mix_{s.name}.wav", round(T, 1), "s")

    def tm(s):  # mesmo formato do motor antigo: serve para motor/caps.py gerar .srt (longo) e .ass (shorts)
        TL = s.TL
        json.dump({"TOTAL": s.TOTAL, "ORDER": TL.ORDER, "START": TL.START, "DUR": TL.DUR, "BT": TL.BT, "WORDS": TL.WORDS, "events": []},
                  open(f"{s.here}/tm_{s.name}.json", "w"))
        print("tm ok", f"tm_{s.name}.json")

    def credits_text(s, tracks=()):
        L = ["Photos (Wikimedia Commons, free licenses):"] + [f"- {c['file']} by {c['author']} ({c['license']}) {c['page']}" for c in s.cred.values()]
        names = {"covert-affair": "Covert Affair", "investigations": "Investigations", "rising-tide-faster": "Rising Tide (faster)", "immersed": "Immersed"}
        if tracks: L += ["Music by Kevin MacLeod (incompetech.com), licensed under CC BY 4.0: " + ", ".join(names.get(os.path.basename(t)[:-4], os.path.basename(t)) for t in tracks)]
        return "\n".join(L)

    def main(s):
        s.shots.sort(key=lambda x: x[0]); cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
        if cmd == "check": s.check()
        elif cmd == "still":
            for t in map(float, sys.argv[2:]): random.seed(1); s.frame(t).save(f"/tmp/{s.name}_{t:.1f}.jpg", quality=88); print(f"/tmp/{s.name}_{t:.1f}.jpg")
        elif cmd == "render":
            s.check(); os.makedirs(f"{s.here}/frames_{s.name}", exist_ok=True); n = int(s.TOTAL * FPS); e = s.ends()
            for i, x in enumerate(s.shots):
                if x[1] == "clip": s.clip(i, x[2], x[3] or {}, e[i] - x[0], x[0], x[0])
            import multiprocessing as mp
            chunks = [range(a, min(a + 48, n)) for a in range(0, n, 48)]
            global _CUR; _CUR = s  # o fork copia o objeto; só o intervalo de quadros passa pelo pickle
            with mp.get_context("fork").Pool(4) as pool: list(pool.imap_unordered(_work, chunks))
            print("frames", n, "total", round(s.TOTAL, 2))
        elif cmd == "mix": s.mix(sys.argv[2:])
        elif cmd == "tm": s.tm()
        elif cmd == "credits": print(s.credits_text(sys.argv[2:]))

# ---------- cartões prontos (devolvem f(p, t, W, H) para usar como fonte de uma cena "card") ----------
def card_number(big, sub="", color=None):
    """número grande que entra com impacto, ex.: card_number("$1.5B", "valuation in 2023")"""
    def f(p, t, W, H):
        im = grid_bg(W, H, step=60).convert("RGBA"); d = ImageDraw.Draw(im); a = ease(p * 4)
        sz = int((170 if W > H else 150) * lerp(1.15, 1.0, ease(p * 3)))
        d.text((W // 2, H // 2 - 30), big, font=font(DM, sz), fill=(color or PAPER) + (int(255 * a),), anchor="mm")
        if sub: d.text((W // 2, H // 2 + 110), sub, font=font(PM, 40 if W > H else 36), fill=GOLD + (int(255 * ease(p * 4 - .6)),), anchor="mm")
        return im
    return f

def card_quote(text, source, quotes=True):
    """citação ou trecho de documento real, em papel, com a fonte embaixo; quotes=False quando for resumo e não a frase literal (nunca imitar logotipo de jornal)"""
    def f(p, t, W, H):
        im = Image.new("RGBA", (W, H), (233, 226, 210, 255)); d = ImageDraw.Draw(im)
        maxw = int(W * (.72 if W > H else .82)); fn = font(DM, 64 if W > H else 58); words = text.split(); lines, cur = [], ""
        for w_ in words:
            tst = (cur + " " + w_).strip()
            if d.textlength(tst, font=fn) > maxw and cur: lines.append(cur); cur = w_
            else: cur = tst
        lines.append(cur); n = int(len(text) * min(1, p * 2.2)); shown = 0; y = H // 2 - len(lines) * 42
        for ln in lines:
            k = max(0, min(len(ln), n - shown)); shown += len(ln) + 1
            d.text(((W - maxw) // 2, y), "\u201c" * (quotes and ln is lines[0]) + ln[:k] + "\u201d" * (quotes and ln is lines[-1] and k == len(ln)), font=fn, fill=(28, 28, 32)); y += 84
        fs = 32
        while fs > 20 and d.textlength("\u2014 " + source, font=font(PM, fs)) > maxw: fs -= 2
        d.text(((W - maxw) // 2, y + 30), "\u2014 " + source, font=font(PM, fs), fill=(140, 60, 40, int(255 * ease(p * 3 - 1.5))))
        return im
    return f
