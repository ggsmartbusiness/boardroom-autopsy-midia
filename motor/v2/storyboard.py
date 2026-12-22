# Motor v2 · folha do storyboard para aprovação: cada cena com miniatura 9:16 e 16:9, enquadramento, câmera, duração e fala.
import math, textwrap
from cenas import *
PT = dict(aproxima="aproxima", afasta="afasta", esquerda="corre p/ esquerda", direita="corre p/ direita", sobe="sobe", desce="desce", soco="soco (zoom rápido)", parada="parada")
MOD = dict(numero="número contando", titulo="letreiro", impacto="frase de impacto", comparacao="comparação", barras="barras", linha="gráfico de linha", tempo="linha do tempo", lista="lista", citacao="citação", selo="carimbo")
def fala(C, c):
    T = C.TL; b = c["bloco"]; ws = T.BT[b].split(); W = T.WORDS.get(b)
    pos = [len(" ".join(ws[:k])) + bool(k) for k in range(len(ws))]   # antes da voz: mesma estimativa da Timeline
    tempo = lambda k: T.START[b] + (W[k][1] if W and k < len(W) else .05 + T.DUR[b] * pos[k] / max(1, len(T.BT[b])))
    return " ".join(w for k, w in enumerate(ws) if c["t0"] - .05 <= tempo(k) < c["t1"] - .05)
def folha(pasta, por_pagina=8):
    Cs = {f: Cenas(pasta, f) for f in FORMATOS}; mins = {}
    for f, C in Cs.items():
        ts = [min(c["t0"] + max(c["dur"] * .8, c["dur"] - .4), c["t1"] - .05) for c in C.cenas]; C.prepara(ts); L = []
        for i, t in enumerate(ts):
            random.seed(1); im = C.shot_frame(i, t).convert("RGB")
            L.append(im.resize((225, 400), Image.LANCZOS) if C.vert else im.resize((480, 270), Image.LANCZOS))
        mins[f] = L
    C = Cs["9x16"]; n = len(C.cenas); out = []; cw, ch = 760, 560; pg = math.ceil(n / por_pagina)
    for p in range(pg):
        ids = range(p * por_pagina, min(n, (p + 1) * por_pagina)); rows = math.ceil(len(ids) / 2); im = Image.new("RGB", (2 * cw + 60, rows * ch + 130), (246, 243, 236)); d = ImageDraw.Draw(im)
        d.text((40, 30), C.sb.get("titulo", ""), font=font(DM, 50), fill=INK)
        d.text((40, 92), f"{n} cenas · {C.TOTAL:.0f} s{'' if C.TL.WORDS else ' (estimado, antes da voz)'} · página {p + 1} de {pg}", font=font(PM, 24), fill=(120, 60, 40))
        for q, i in enumerate(ids):
            c = C.cenas[i]; x, y = 40 + (q % 2) * cw, 140 + (q // 2) * ch
            im.paste(mins["9x16"][i], (x, y)); im.paste(mins["16x9"][i], (x + 240, y))
            d.text((x + 240, y + 282), f"{i + 1}", font=font(AB, 44), fill=RED); d.text((x + 320, y + 286), f"{c['t0']:.1f}s, dura {c['dur']:.1f}s", font=font(PB, 26), fill=INK)
            oque = {"foto": f"Foto · {c['quadro']} · {PT[c['camera']]}", "retrato": "Retrato em moldura", "filme": "Filme de arquivo", "anima": "Animação · " + MOD.get(c.get("modelo"), "")}[c["tipo"]]
            d.text((x + 240, y + 334), oque, font=font(PM, 21), fill=INK); d.text((x + 240, y + 364), "Entrada: " + c["transicao"], font=font(PM, 21), fill=(90, 90, 100))
            for k, l in enumerate(textwrap.wrap("“" + fala(C, c) + "”", 52)[:4]): d.text((x, y + 415 + k * 34), l, font=font(PM, 23), fill=(60, 60, 66))
        o = f"{C.pasta}/storyboard/storyboard_{p + 1}.jpg"; im.save(o, quality=88); out.append(o)
    return out
