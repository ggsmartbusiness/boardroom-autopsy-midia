# Case #007 · BlackBerry · ilustrações e elementos próprios do caso (balões de mensagem e luz vermelha piscando)
from bae import *
from bae import _cv

BLUE = (74, 136, 214); NIGHT = (30, 36, 50)

def ic_berry(col=None):  # smartphone genérico com teclado físico
    im, d = _cv(360, 600); d.rounded_rectangle([10, 10, 350, 590], radius=56, fill=(32, 35, 43, 255), outline=(col or GREY) + (255,), width=8)
    d.rectangle([40, 70, 320, 290], fill=(36, 70, 120, 255))
    for i in range(4): d.rounded_rectangle([58 + i * 64, 220, 104 + i * 64, 266], radius=8, fill=[PAPER, GOLD, GREEN, RED][i] + (255,))
    d.text((180, 140), "12:45", font=font(PB, 58), fill=PAPER + (255,), anchor="mm")
    d.ellipse([286, 32, 308, 54], fill=RED + (255,)); d.ellipse([155, 304, 205, 354], fill=PAPER + (255,))
    for j in range(4):
        for i in range(8): d.rounded_rectangle([36 + i * 36.5, 374 + j * 48, 68 + i * 36.5, 412 + j * 48], radius=8, fill=(212, 215, 224, 255))
    return im
def ic_pager(col=None):  # primeiro aparelho de 1999, deitado
    im, d = _cv(520, 380); d.rounded_rectangle([10, 10, 510, 370], radius=44, fill=(44, 48, 60, 255), outline=GREY + (255,), width=7)
    d.rectangle([60, 45, 460, 165], fill=(150, 176, 128, 255)); d.text((260, 90), "1 NEW MESSAGE", font=font(PB, 38), fill=(30, 48, 30, 255), anchor="mm"); d.line([(90, 130), (430, 130)], fill=(30, 48, 30, 255), width=5)
    for j in range(4):
        for i in range(10): d.ellipse([52 + i * 42, 188 + j * 42, 86 + i * 42, 218 + j * 42], fill=PAPER + (255,))
    return im
def ic_glass(col=None):  # celular só de tela
    im, d = _cv(320, 600); d.rounded_rectangle([10, 10, 310, 590], radius=44, fill=(20, 22, 28, 255), outline=(col or PAPER) + (255,), width=8)
    d.rectangle([30, 74, 290, 500], fill=(38, 96, 138, 255)); d.rectangle([30, 74, 290, 130], fill=PAPER + (255,)); d.text((160, 102), "www", font=font(PB, 34), fill=INK + (255,), anchor="mm")
    d.rectangle([50, 154, 270, 264], fill=GOLD + (255,))
    for y in range(292, 480, 32): d.line([(50, y), (270 - (y * 7) % 70, y)], fill=(190, 214, 230, 255), width=9)
    d.ellipse([136, 518, 184, 566], outline=PAPER + (255,), width=5); return im
def ic_tablet(col=None):
    im, d = _cv(660, 440); d.rounded_rectangle([10, 10, 650, 430], radius=34, fill=(20, 22, 28, 255), outline=PAPER + (255,), width=8); d.rectangle([56, 56, 604, 384], fill=(38, 58, 96, 255))
    d.rectangle([210, 140, 450, 300], outline=PAPER + (255,), width=8); d.line([(210, 140), (330, 232), (450, 140)], fill=PAPER + (255,), width=8)
    d.line([(180, 330), (480, 110)], fill=RED + (255,), width=18); return im
def ic_bagel(col=None):  # sobrado com loja embaixo e escritório em cima
    im, d = _cv(620, 520); d.rectangle([50, 50, 570, 510], fill=(74, 56, 48, 255), outline=(120, 92, 76, 255), width=7)
    for x in (100, 260, 420): d.rectangle([x, 90, x + 100, 200], fill=GOLD + (255,)); d.line([(x + 50, 90), (x + 50, 200)], fill=(74, 56, 48, 255), width=6)
    for k in range(10): d.rectangle([40 + k * 54, 240, 94 + k * 54, 300], fill=(PAPER if k % 2 else RED) + (255,))
    d.rectangle([90, 320, 380, 470], fill=(52, 92, 112, 255)); d.rectangle([420, 320, 530, 510], fill=(40, 30, 26, 255))
    d.ellipse([170, 330, 300, 460], fill=(198, 146, 84, 255)); d.ellipse([213, 373, 257, 417], fill=(52, 92, 112, 255)); return im
def ic_car(col=None):
    im, d = _cv(720, 340); c = col or BLUE
    d.polygon([(170, 140), (250, 40), (480, 40), (580, 140)], fill=c + (255,)); d.polygon([(210, 135), (268, 62), (360, 62), (360, 135)], fill=NIGHT + (255,)); d.polygon([(380, 62), (470, 62), (536, 135), (380, 135)], fill=NIGHT + (255,))
    d.rounded_rectangle([40, 135, 690, 265], radius=44, fill=c + (255,)); d.ellipse([640, 165, 684, 205], fill=GOLD + (255,)); d.rectangle([44, 170, 66, 210], fill=RED + (255,))
    for x in (180, 550): d.ellipse([x - 66, 195, x + 66, 327], fill=(18, 20, 26, 255), outline=GREY + (255,), width=8); d.ellipse([x - 24, 237, x + 24, 285], fill=GREY + (255,))
    return im
def ic_rack(col=None):  # servidores
    im, d = _cv(360, 520); d.rounded_rectangle([10, 10, 350, 510], radius=16, fill=(34, 38, 48, 255), outline=GREY + (255,), width=7); c = col or GREEN
    for j in range(6):
        y = 40 + j * 76; d.rectangle([36, y, 324, y + 54], fill=(56, 62, 76, 255)); d.line([(56, y + 27), (200, y + 27)], fill=(30, 34, 42, 255), width=10)
        for i in range(3): d.ellipse([228 + i * 30, y + 18, 246 + i * 30, y + 36], fill=c + (255,))
    return im
def ic_person(col=None):
    im, d = _cv(300, 380); c = col or PAPER; d.ellipse([85, 20, 215, 160], fill=c + (255,)); d.pieslice([20, 180, 280, 560], 180, 360, fill=c + (255,)); return im
def ic_gavel(col=None):
    im, d = _cv(480, 360); L = Image.new("RGBA", (480, 360), (0, 0, 0, 0)); e = ImageDraw.Draw(L)
    e.rounded_rectangle([130, 60, 330, 160], radius=16, fill=(128, 84, 50, 255)); e.rectangle([150, 50, 172, 170], fill=GOLD + (255,)); e.rectangle([288, 50, 310, 170], fill=GOLD + (255,)); e.rectangle([216, 160, 244, 340], fill=(150, 104, 66, 255))
    im.alpha_composite(L.rotate(38, resample=Image.BICUBIC, center=(230, 150))); d.rounded_rectangle([40, 306, 260, 346], radius=10, fill=(96, 62, 38, 255)); return im
def ic_capitol(col=None):  # prédio público genérico
    im, d = _cv(620, 440); c = (col or PAPER) + (255,); d.pieslice([210, 40, 410, 260], 180, 360, fill=c); d.rectangle([298, 8, 322, 50], fill=c); d.rectangle([190, 150, 430, 190], fill=c)
    d.rectangle([60, 200, 560, 236], fill=c); d.rectangle([40, 390, 580, 428], fill=c)
    for i in range(9): d.rectangle([80 + i * 55, 236, 106 + i * 55, 390], fill=c)
    return im
def ic_boxes(col=None):  # estoque parado
    im, d = _cv(620, 460)
    for x, y in ((20, 310), (220, 310), (420, 310), (120, 165), (320, 165), (220, 20)):
        d.rectangle([x, y, x + 180, y + 135], fill=(150, 112, 72, 255), outline=(96, 70, 44, 255), width=6); d.rectangle([x + 76, y, x + 104, y + 135], fill=(196, 160, 112, 255)); d.text((x + 38, y + 104), "Z10", font=font(PB, 24), fill=INK + (255,), anchor="mm")
    return im
def ic_battery(col=None):  # bateria quase vazia
    im, d = _cv(460, 260); d.rounded_rectangle([10, 30, 410, 230], radius=30, outline=PAPER + (255,), width=12); d.rounded_rectangle([414, 95, 446, 165], radius=8, fill=PAPER + (255,)); d.rounded_rectangle([40, 60, 110, 200], radius=12, fill=RED + (255,)); return im
ICONS.update({"battery": ic_battery, "berry": ic_berry, "pager": ic_pager, "glass": ic_glass, "tablet": ic_tablet, "bagel": ic_bagel, "car": ic_car, "rack": ic_rack, "person": ic_person,
              "gavel": ic_gavel, "capitol": ic_capitol, "boxes": ic_boxes})

class LED(El):
    """luz vermelha de mensagem nova: pisca a cada 1,4 s"""
    def __init__(s, t0, x, y, r=16, t1=None):
        s.t0, s.x, s.y, s.t1 = t0, x, y, t1; k = r * 4; im = Image.new("RGBA", (2 * k, 2 * k), RED + (0,)); d = ImageDraw.Draw(im)
        d.ellipse([k - 2 * r, k - 2 * r, k + 2 * r, k + 2 * r], fill=RED + (110,)); s.on = im.filter(ImageFilter.GaussianBlur(r * .7)); ImageDraw.Draw(s.on).ellipse([k - r, k - r, k + r, k + r], fill=RED + (255,))
        s.off = Image.new("RGBA", (2 * k, 2 * k), (0, 0, 0, 0)); ImageDraw.Draw(s.off).ellipse([k - r, k - r, k + r, k + r], fill=(84, 30, 28, 255))
    def draw(s, c, t): paste(c, s.on if (t - s.t0) % 1.4 < .7 else s.off, s.x, s.y, "mm", s.out_a(t))

class Bubble(El):
    """balão de conversa; side 'l' (recebida) ou 'r' (enviada, com os sinais D e depois R)"""
    def __init__(s, txt, t0, x, y, side="l", size=44, fill=None, color=PAPER, tread=None, t1=None, ticks=True):
        s.t0, s.x, s.y, s.side, s.t1, s.tread, s.ticks = t0, x, y, side, t1, tread, ticks; f = font("Inter%5Bopsz,wght%5D.ttf", size); w, h, b = text_size(txt, f, 14)
        W, H = w + 80, h + 64; im = Image.new("RGBA", (W + 30, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = (fill or (BLUE if side == "r" else (52, 58, 74))) + (255,); o = 0 if side == "r" else 30
        d.rounded_rectangle([o, 0, o + W - 1, H - 1], radius=32, fill=c)
        d.polygon([(W - 34, H - 44), (W + 28, H - 2), (W - 60, H - 2)] if side == "r" else [(64, H - 44), (2, H - 2), (90, H - 2)], fill=c)
        d.multiline_text((o + 40 - b[0], 32 - b[1]), txt, font=f, fill=color + (255,), spacing=14); s.L = im
        s.D = text_layer("D", PB, 30, GREY); s.R = text_layer("R", PB, 30, GREEN)
    def draw(s, c, t):
        p = t - s.t0; k = ease(p / .3); dx = (60 if s.side == "r" else -60) * (1 - k); a = k * s.out_a(t)
        paste(c, s.L, s.x + dx, s.y, s.side + "m", a)
        if s.ticks and s.side == "r" and p > .7: paste(c, s.R if s.tread is not None and t >= s.tread else s.D, s.x - s.L.width - 34, s.y + s.L.height / 2 - 24, "mm", a)
    def events(s): return [("pop", s.t0)]
