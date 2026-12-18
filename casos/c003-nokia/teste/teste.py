# Teste: trecho do capítulo 1 do Nokia com fotos reais (Library of Congress, domínio público), voz sem esticar e menos textos
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE + "/../../../motor"); sys.path.insert(0, HERE + "/..")
from bae import *
import icons_nokia  # noqa
BL = json.load(open(HERE + "/blocks.json"))
TL = Timeline(BL, HERE + "/audio", ["t1"], start=.8, tail=2.0); A = TL.A; b = "t1"
W, H_ = 1920, 1080; CX = 960

class Photo(El):
    """foto real em tela cheia: corte das bordas, leve tom, zoom/pan lento (Ken Burns) e crédito discreto"""
    def __init__(s, path, t0, credit, z=(1.04, 1.14), pan=(0, 0), crop=.045, dim=.18):
        s.t0, s.t1, s.z, s.pan = t0, None, z, pan
        im = Image.open(path).convert("RGB"); w, h = im.size; c = int(min(w, h) * crop)
        im = im.crop((c, c, w - c, h - int(c * 2.2)))
        r = max(W / im.width, H_ / im.height) * 1.2; im = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
        im = Image.blend(im, Image.new("RGB", im.size, INK), dim); s.im = im
        s.cr = text_layer(credit, PM, 22, (200, 200, 200))
    def draw(s, c, t):
        p = min(max((t - s.t0) / 9.0, 0), 1); z = lerp(s.z[0], s.z[1], ease_io(p))
        w, h = W / z * (s.im.width / (W * 1.2)) * 1.2, H_ / z * (s.im.height / (H_ * 1.2)) * 1.2
        w, h = min(w, s.im.width), min(h, s.im.height)
        cx = s.im.width / 2 + s.pan[0] * p * (s.im.width - w) / 2; cy = s.im.height / 2 + s.pan[1] * p * (s.im.height - h) / 2
        fr = s.im.crop((int(cx - w / 2), int(cy - h / 2), int(cx + w / 2), int(cy + h / 2))).resize((W, H_), Image.BILINEAR).convert("RGBA")
        if not hasattr(Photo, "_g"):
            g = Image.new("L", (1, H_)); [g.putpixel((0, y), int(200 * max(0, (y - H_ * .55) / (H_ * .45)) ** 1.4)) for y in range(H_)]
            Photo._g = Image.merge("RGBA", [Image.new("L", (W, H_), 6)] * 3 + [g.resize((W, H_))])
        fr.alpha_composite(Photo._g)
        al = ease((t - s.t0) / .8); c.alpha_composite(Image.blend(Image.new("RGBA", (W, H_), (6, 7, 10, 255)), fr, al))
        paste(c, s.cr, 40, H_ - 40, "lb", .85 * al)

def lower(txt, t0, sub=None):  # legenda de lugar/data no canto, sem "bater" na tela
    out = [Text(txt, t0, 80, 860, DM, 64, PAPER, "fade", anchor="lm")]
    if sub: out.append(Text(sub, t0 + .4, 82, 925, PM, 30, GOLD, "fade", anchor="lm"))
    return out

LOC = "Photo: Library of Congress, Photochrom Print Collection (public domain)"
E = Engine(case="CASE #003 · NOKIA", ticker=None); add = E.add
add(0, [Photo(HERE + "/img/03810.jpg", 0, LOC, pan=(.4, 0)), *lower("Finland, 1865", A(b, "In 1865,"), "a wood pulp mill on the rapids")], bg="black", cam=(1.0, 1.0), trans="cut")
add(A(b, "A few years later"), [Photo(HERE + "/img/03811.jpg", A(b, "A few years later"), LOC, pan=(-.3, .2)), *lower("Nokia", A(b, "near a small town called Nokia,"), "the town gave the company its name")],
    bg="black", cam=(1.0, 1.0), trans="fade")
add(A(b, "For about a hundred years"), [Photo(HERE + "/img/03806.jpg", A(b, "For about a hundred years"), LOC, z=(1.12, 1.02), pan=(.3, 0)), *lower("1865 to the 1960s", A(b, "For about a hundred years") + .5, "paper · rubber · tires · cable")],
    bg="black", cam=(1.0, 1.0), trans="fade")
add(A(b, "Plenty of Finnish kids"), [Pic("boot", A(b, "Plenty of Finnish kids"), 700, 540, 1.1, "fade"), Text("Nokia boots came first.", A(b, "wore Nokia boots") , 1300, 540, DM, 76, PAPER, "fade")],
    bg="paper", cam=(1.0, 1.04), trans="fade")
add(A(b, "The phones grew out"), [Pic("brick", A(b, "the Cityman."), 1350, 560, 1.15, "fade"), Text("1987", A(b, "In the eighties,"), 520, 420, AB, 150, GOLD, "fade"),
    Text("Mobira Cityman", A(b, "the Cityman."), 520, 580, DM, 80, PAPER, "fade"), Text("~800 g · a small fortune", A(b, "It weighed close to two pounds"), 520, 680, PM, 40, GREY, "fade")],
    bg="grid", cam=(1.0, 1.05), trans="fade")
add(A(b, "In 1989,"), [Pic("brick", A(b, "In 1989,"), 1500, 480, 1.0, "fade", rot=-6), *[x for x in lower("Helsinki, 1989", A(b, "In 1989,"), "Mikhail Gorbachev calls Moscow")],
    Text("\u201cthe Gorba\u201d", A(b, "They called it the Gorba."), 820, 480, DM, 130, GOLD, "fade")], bg="grid", cam=(1.0, 1.06), trans="fade")
E.finalize(TL.TOTAL)
if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "timing":
        json.dump({"TOTAL": TL.TOTAL, "ORDER": ["t1"], "START": TL.START, "DUR": TL.DUR, "BT": TL.BT, "WORDS": TL.WORDS, "events": [e for e in E.events() if e[0] in ("whoosh",)]}, open(HERE + "/tm_teste.json", "w"))
        print("total", round(TL.TOTAL, 1), TL.missing, TL.fallback)
    elif cmd == "still":
        for t in map(float, sys.argv[2:]): random.seed(1); E.frame(t).save(f"/tmp/t_{t:.1f}.jpg", quality=88)
    elif cmd == "render": render(E, HERE + "/frames", fps=24, procs=4)
