# Case #005 · Enron · ilustrações próprias do caso (registradas em bae.ICONS). Nada de logo real: tudo genérico.
from bae import *
from bae import _cv
import math
STEEL = (150, 158, 170); GAS = (90, 150, 210)

def ic_pipeline(col=None):  # tubulação de gás com válvula
    im, d = _cv(720, 300); c = (col or STEEL) + (255,)
    d.rounded_rectangle([0, 120, 720, 200], radius=30, fill=c, outline=(90, 96, 108, 255), width=5)
    for x in (120, 360, 600): d.rectangle([x - 14, 108, x + 14, 212], fill=(110, 116, 128, 255))
    d.rectangle([330, 40, 390, 120], fill=(110, 116, 128, 255)); d.ellipse([290, 10, 430, 60], outline=RED + (255,), width=12)
    d.line([(360, 10), (360, 60)], fill=RED + (255,), width=10); d.line([(290, 35), (430, 35)], fill=RED + (255,), width=10)
    for k in range(4): d.line([(40 + k * 70, 230), (20 + k * 70, 280)], fill=(80, 84, 94, 255), width=8)
    return im

def ic_pylon(col=None):  # torre de transmissão elétrica
    im, d = _cv(360, 560); c = (col or (180, 186, 196)) + (255,)
    d.line([(180, 20), (60, 540)], fill=c, width=10); d.line([(180, 20), (300, 540)], fill=c, width=10)
    for y, w in ((120, 150), (200, 120)):
        d.line([(180 - w, y), (180 + w, y)], fill=c, width=10)
        for s in (-1, 1): d.line([(180 + s * w, y), (180 + s * w, y + 30)], fill=c, width=6)
    for k in range(6):
        y0 = 230 + k * 50; dx0 = 180 - (60 + 120 * (y0 - 20) / 520) * 0
        a = 180 - (120 * (y0 - 20) / 520); b = 180 + (120 * (y0 - 20) / 520); y1 = y0 + 50
        a2 = 180 - (120 * (y1 - 20) / 520); b2 = 180 + (120 * (y1 - 20) / 520)
        d.line([(a, y0), (b2, y1)], fill=c, width=5); d.line([(b, y0), (a2, y1)], fill=c, width=5)
    return im

def ic_bulb(col=None):  # lâmpada (acesa ou apagada)
    im, d = _cv(300, 420); c = (col or GOLD) + (255,)
    d.ellipse([30, 20, 270, 260], fill=c, outline=(120, 100, 40, 255), width=6)
    d.rectangle([100, 240, 200, 320], fill=c); d.rectangle([95, 320, 205, 400], fill=(150, 156, 166, 255))
    for y in (340, 365): d.line([(95, y), (205, y)], fill=(100, 104, 114, 255), width=5)
    d.line([(120, 200), (150, 120), (180, 200)], fill=(250, 240, 210, 255), width=6); return im

def ic_shredder(col=None):  # fragmentadora com tiras de papel
    im, d = _cv(420, 520)
    d.rounded_rectangle([20, 60, 400, 220], radius=18, fill=(60, 64, 74, 255), outline=(110, 116, 128, 255), width=6)
    d.rectangle([60, 40, 360, 70], fill=PAPER + (255,)); d.rectangle([80, 0, 340, 40], fill=PAPER + (255,))
    d.rectangle([60, 120, 360, 140], fill=(20, 22, 28, 255)); d.ellipse([340, 80, 370, 110], fill=GREEN + (255,))
    for k in range(12):
        x = 70 + k * 24; L = 180 + (k * 47) % 110
        d.line([(x, 220), (x + (k % 3 - 1) * 10, 220 + L)], fill=PAPER + (255,), width=12)
    return im

def ic_trophy(col=None):  # troféu genérico (prêmio de revista)
    im, d = _cv(360, 460); c = (col or GOLD) + (255,)
    d.pieslice([60, -80, 300, 260], 0, 180, fill=c); d.rectangle([60, 40, 300, 90], fill=c)
    for s in (-1, 1): d.arc([180 + s * 120 - 60, 60, 180 + s * 120 + 60, 180], 90 if s > 0 else -90 + 180, 270 if s > 0 else 90 + 180, fill=c, width=14)
    d.rectangle([160, 260, 200, 340], fill=c); d.rectangle([90, 340, 270, 390], fill=c); d.rectangle([60, 390, 300, 440], fill=(120, 90, 40, 255))
    d.text((180, 140), "#1", font=font(AB, 70), fill=INK + (255,), anchor="mm"); return im

def ic_shell(col=None):  # "caixa" de uma sociedade de fachada: pasta fechada com interrogação
    im, d = _cv(420, 340); c = (col or (196, 160, 104)) + (255,)
    d.polygon([(20, 60), (150, 60), (180, 90), (400, 90), (400, 320), (20, 320)], fill=c, outline=(120, 96, 60, 255))
    d.rectangle([20, 110, 400, 320], fill=(214, 180, 122, 255), outline=(120, 96, 60, 255), width=4)
    d.text((210, 215), "?", font=font(AB, 130), fill=INK + (255,), anchor="mm"); return im

def ic_dish(col=None):  # antena parabólica (fibra/streaming em 2000)
    im, d = _cv(400, 420); c = (col or (200, 206, 216)) + (255,)
    d.chord([20, 20, 300, 300], 120, 300, fill=c, outline=(110, 116, 128, 255), width=6)
    d.line([(160, 160), (300, 60)], fill=c, width=8); d.ellipse([290, 45, 320, 75], fill=RED + (255,))
    d.line([(160, 200), (200, 400)], fill=(110, 116, 128, 255), width=14); d.rectangle([120, 390, 280, 415], fill=(110, 116, 128, 255)); return im

def ic_tape(col=None):  # fita de gravação (as fitas dos traders)
    im, d = _cv(460, 300)
    d.rounded_rectangle([10, 10, 450, 290], radius=20, fill=(40, 44, 54, 255), outline=(120, 126, 138, 255), width=6)
    d.rectangle([60, 40, 400, 110], fill=PAPER + (255,)); d.text((230, 75), "TRADING DESK · 2000", font=font(PB, 26), fill=INK + (255,), anchor="mm")
    for x in (140, 320):
        d.ellipse([x - 55, 140, x + 55, 250], fill=(20, 22, 28, 255), outline=PAPER + (255,), width=5)
        for k in range(6):
            a = math.radians(k * 60); d.line([(x, 195), (x + 30 * math.cos(a), 195 + 30 * math.sin(a))], fill=PAPER + (255,), width=5)
    return im

def ic_stadium(col=None):  # estádio de beisebol genérico
    im, d = _cv(640, 360); c = (col or (70, 80, 96)) + (255,)
    d.pieslice([40, 40, 600, 600], 200, 340, fill=c); d.pieslice([120, 120, 520, 520], 200, 340, fill=(40, 120, 70, 255))
    d.polygon([(320, 330), (270, 280), (320, 230), (370, 280)], fill=(190, 150, 100, 255))
    for x in (80, 560): d.line([(x, 60), (x, 300)], fill=PAPER + (255,), width=6); d.rectangle([x - 30, 40, x + 30, 70], fill=PAPER + (255,))
    return im

def ic_gavel(col=None):  # martelo de juiz
    im, d = _cv(460, 360)
    hd = Image.new("RGBA", (240, 110), (0, 0, 0, 0)); hdd = ImageDraw.Draw(hd)
    hdd.rounded_rectangle([0, 0, 240, 110], radius=20, fill=(120, 76, 44, 255)); hdd.rectangle([30, 0, 50, 110], fill=GOLD + (255,)); hdd.rectangle([190, 0, 210, 110], fill=GOLD + (255,))
    d.line([(150, 140), (380, 300)], fill=(140, 92, 54, 255), width=26); paste(im, hd.rotate(35, expand=True, resample=Image.BICUBIC), 150, 130, "mm")
    d.rounded_rectangle([40, 300, 300, 350], radius=12, fill=(100, 64, 36, 255)); return im

def ic_keys(col=None):  # molho de chaves (a metáfora do seguro pago com as próprias chaves)
    im, d = _cv(400, 300); c = (col or GOLD) + (255,)
    d.ellipse([20, 20, 140, 140], outline=(170, 176, 186, 255), width=12)
    for k, a in enumerate((20, 50, 80)):
        r = math.radians(a); x0, y0 = 80 + 60 * math.cos(r), 80 + 60 * math.sin(r)
        x1, y1 = x0 + 230 * math.cos(r), y0 + 230 * math.sin(r) * .6
        d.ellipse([x0 - 28, y0 - 28, x0 + 28, y0 + 28], fill=c); d.line([(x0, y0), (x1, y1)], fill=c, width=14)
        d.line([(x1 - 30, y1), (x1 - 30, y1 + 26)], fill=c, width=10)
    return im

ICONS.update({"pipeline": ic_pipeline, "pylon": ic_pylon, "bulb": ic_bulb, "shredder": ic_shredder, "trophy": ic_trophy, "shell": ic_shell,
              "dish": ic_dish, "tape": ic_tape, "stadium": ic_stadium, "gavel": ic_gavel, "keys": ic_keys})

def ic_tower(col=None):  # torre de escritórios de vidro (sede genérica)
    im, d = _cv(360, 620); c = (col or (60, 90, 120)) + (255,)
    d.polygon([(70, 600), (70, 80), (290, 30), (290, 600)], fill=c, outline=(150, 180, 210, 255))
    for r in range(16):
        for k in range(5):
            y = 100 + r * 31 - k * 9; x = 90 + k * 40
            d.rectangle([x, y, x + 28, y + 18], fill=((217, 164, 65, 255) if (r * 7 + k * 3) % 11 == 0 else (110, 150, 190, 255)))
    d.rectangle([40, 600, 320, 615], fill=(90, 96, 108, 255)); return im
ICONS["tower"] = ic_tower
