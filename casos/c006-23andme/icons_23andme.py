# Case #006 · 23andMe · ilustrações próprias do caso (registradas em bae.ICONS). Nada de logo real: tudo genérico.
from bae import *
from bae import _cv
import math
TEAL = (70, 170, 180); PINK = (214, 92, 120); STEEL = (150, 158, 170)

def ic_tube(col=None):  # tubinho de saliva com tampa
    im, d = _cv(220, 600); c = (col or (205, 220, 230)) + (255,)
    d.rounded_rectangle([60, 120, 160, 560], radius=48, fill=c, outline=(120, 130, 140, 255), width=6)
    d.rounded_rectangle([66, 330, 154, 554], radius=42, fill=(236, 232, 214, 255))  # saliva
    d.rectangle([40, 40, 180, 130], fill=TEAL + (255,)); d.rectangle([40, 30, 180, 50], fill=(50, 130, 140, 255))
    for y in (200, 260, 320): d.line([(70, y), (100, y)], fill=(120, 130, 140, 255), width=4)
    return im

def ic_helix(col=None):  # dupla hélice
    im, d = _cv(360, 700); a = (col or TEAL); b = PINK
    pts1, pts2 = [], []
    for k in range(0, 141):
        y = 20 + k * 4.7; ph = k / 140 * 4 * math.pi
        pts1.append((180 + 120 * math.sin(ph), y)); pts2.append((180 - 120 * math.sin(ph), y))
    for k in range(0, 141, 7):
        (x1, y1), (x2, _) = pts1[k], pts2[k]
        d.line([(x1, y1), (x2, y1)], fill=(GOLD if (k // 7) % 2 else PAPER) + (255,), width=8)
    d.line(pts1, fill=a + (255,), width=16, joint="curve"); d.line(pts2, fill=b + (255,), width=16, joint="curve")
    return im

def ic_kit(col=None):  # caixinha do kit
    im, d = _cv(520, 420); c = (col or PAPER) + (255,)
    d.polygon([(40, 140), (300, 90), (480, 140), (220, 190)], fill=(255, 252, 244, 255))
    d.polygon([(40, 140), (220, 190), (220, 400), (40, 340)], fill=c); d.polygon([(220, 190), (480, 140), (480, 340), (220, 400)], fill=(210, 204, 192, 255))
    d.line([(40, 140), (220, 190), (480, 140)], fill=(150, 145, 135, 255), width=4); d.line([(220, 190), (220, 400)], fill=(150, 145, 135, 255), width=4)
    for i in range(4): d.line([(70, 230 + i * 26), (190, 262 + i * 26)], fill=TEAL + (255,), width=10)
    return im

def ic_lock(col=None):  # cadeado aberto/quebrado
    im, d = _cv(360, 460); c = (col or GOLD) + (255,)
    d.arc([70, 20, 290, 260], 180, 330, fill=(170, 176, 186, 255), width=34)
    d.rounded_rectangle([40, 190, 320, 440], radius=24, fill=c); d.ellipse([155, 270, 205, 320], fill=INK + (255,)); d.rectangle([170, 300, 190, 380], fill=INK + (255,))
    d.line([(60, 230), (150, 330), (110, 380), (200, 440)], fill=RED + (255,), width=10)
    return im

def ic_person(col=None):  # silhueta
    im, d = _cv(200, 320); c = (col or PAPER) + (255,)
    d.ellipse([60, 10, 140, 90], fill=c); d.rounded_rectangle([30, 100, 170, 310], radius=60, fill=c)
    return im

def ic_chair(col=None):  # cadeira vazia de conselho
    im, d = _cv(300, 420); c = (col or (110, 80, 60)) + (255,)
    d.rounded_rectangle([60, 20, 240, 230], radius=30, fill=c); d.rounded_rectangle([40, 220, 260, 280], radius=14, fill=c)
    for x in (60, 225): d.rectangle([x, 270, x + 16, 410], fill=(70, 50, 38, 255))
    d.rounded_rectangle([80, 40, 220, 200], radius=22, outline=(140, 104, 80, 255), width=6)
    return im

def ic_gavel(col=None):  # martelo de juiz
    im, d = _cv(520, 420); c = (col or (140, 96, 60)) + (255,)
    g = Image.new("RGBA", (420, 140), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    gd.rounded_rectangle([0, 20, 200, 120], radius=20, fill=c); gd.rectangle([180, 55, 420, 85], fill=(110, 76, 48, 255))
    gd.rectangle([30, 20, 50, 120], fill=GOLD + (255,)); gd.rectangle([150, 20, 170, 120], fill=GOLD + (255,))
    g = g.rotate(28, expand=True, resample=Image.BICUBIC); im.paste(g, (40, 0), g)
    d.rounded_rectangle([60, 340, 340, 400], radius=14, fill=(110, 76, 48, 255))
    return im

def ic_report(col=None):  # laudo com barras de resultado
    im, d = _cv(460, 600); d.rectangle([0, 0, 460, 600], fill=(col or PAPER) + (255,)); d.rectangle([0, 0, 460, 70], fill=TEAL + (255,))
    for i, w in enumerate((300, 220, 360, 140, 260, 320)):
        y = 120 + i * 75; d.rectangle([40, y, 40 + w, y + 28], fill=(GREEN if i % 3 else RED) + (255,)); d.line([(40, y + 48), (420, y + 48)], fill=(200, 194, 182, 255), width=3)
    return im

def ic_cursor(col=None):  # janela de login
    im, d = _cv(560, 380); d.rounded_rectangle([0, 0, 560, 380], radius=20, fill=(34, 40, 52, 255), outline=(90, 96, 108, 255), width=4)
    d.rectangle([0, 0, 560, 50], fill=(50, 56, 70, 255))
    for i, cc in enumerate((RED, GOLD, GREEN)): d.ellipse([20 + i * 34, 15, 40 + i * 34, 35], fill=cc + (255,))
    d.rounded_rectangle([60, 110, 500, 170], radius=10, fill=(242, 237, 228, 255)); d.rounded_rectangle([60, 200, 500, 260], radius=10, fill=(242, 237, 228, 255))
    for k in range(8): d.ellipse([84 + k * 40, 220, 104 + k * 40, 240], fill=INK + (255,))
    d.rounded_rectangle([60, 290, 260, 345], radius=10, fill=GREEN + (255,))
    return im

for k, f in {"tube": ic_tube, "helix": ic_helix, "kit": ic_kit, "lock": ic_lock, "person": ic_person, "chair": ic_chair, "gavel": ic_gavel, "report": ic_report, "login": ic_cursor}.items():
    ICONS[k] = f
