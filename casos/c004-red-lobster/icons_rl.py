# Case #004 · Red Lobster · ilustrações próprias do caso (registradas em bae.ICONS)
from bae import *
from bae import _cv
import math
LOB = (200, 52, 38)

def ic_lobster(col=None):  # lagosta estilizada, vista de cima
    im, d = _cv(420, 560); c = (col or LOB) + (255,)
    d.ellipse([150, 150, 270, 330], fill=c)                      # corpo
    for k in range(5): d.ellipse([160 + k * 2, 300 + k * 40, 260 - k * 2, 360 + k * 40], fill=c, outline=(120, 30, 22, 255), width=3)  # cauda
    d.polygon([(150, 500), (210, 470), (270, 500), (240, 545), (180, 545)], fill=c)
    for s in (-1, 1):
        x = 210 + s * 60
        d.line([(x, 190), (210 + s * 120, 120)], fill=c, width=16)
        d.ellipse([210 + s * 120 - 55, 30, 210 + s * 120 + 55, 140], fill=c)                    # garra
        d.polygon([(210 + s * 120, 30), (210 + s * 120 + s * 20, 85), (210 + s * 120 - s * 20, 85)], fill=(0, 0, 0, 0))
        for j in range(3): d.line([(210 + s * 55, 250 + j * 28), (210 + s * 140, 230 + j * 40)], fill=c, width=7)
        d.line([(210 + s * 20, 160), (210 + s * 150, 10)], fill=c, width=4)
    d.ellipse([186, 170, 200, 184], fill=INK + (255,)); d.ellipse([220, 170, 234, 184], fill=INK + (255,)); return im

def ic_shrimp(col=None):  # camarão em arco
    im, d = _cv(360, 300); c = (col or (240, 140, 90)) + (255,)
    for k in range(7):
        a = math.radians(200 - k * 26); r = 110 - k * 6
        x, y = 180 + r * math.cos(a), 170 - r * math.sin(a)
        d.ellipse([x - 34 + k * 2, y - 34 + k * 2, x + 34 - k * 2, y + 34 - k * 2], fill=c, outline=(190, 90, 60, 255), width=3)
    d.polygon([(240, 112), (300, 62), (298, 128)], fill=c); d.ellipse([70, 160, 84, 174], fill=INK + (255,))
    d.line([(60, 150), (10, 60)], fill=c, width=4); d.line([(66, 146), (30, 40)], fill=c, width=4); return im

def ic_plate(col=None):  # prato cheio de camarão
    im, d = _cv(560, 360)
    d.ellipse([20, 120, 540, 340], fill=(230, 228, 222, 255), outline=(180, 176, 170, 255), width=6); d.ellipse([90, 150, 470, 310], outline=(200, 196, 190, 255), width=4)
    sh = ic_shrimp()
    for k, (x, y, r) in enumerate([(160, 170, -20), (280, 150, 10), (390, 175, 30), (220, 230, -5), (340, 230, 15)]):
        paste(im, sh, x, y, "mm", 1, .5, r)
    return im

def ic_biscuit(col=None):  # Cheddar Bay Biscuit (genérico)
    im, d = _cv(360, 280); c = (col or (222, 170, 80)) + (255,)
    d.ellipse([20, 60, 340, 270], fill=(170, 120, 50, 255)); d.ellipse([20, 40, 340, 250], fill=c)
    for k in range(18):
        x = 60 + (k * 53) % 240; y = 70 + (k * 37) % 150
        d.ellipse([x, y, x + 26, y + 18], fill=(240, 200, 100, 255))
    for k in range(10):
        x = 70 + (k * 71) % 220; y = 90 + (k * 43) % 120
        d.line([(x, y), (x + 10, y - 6)], fill=(60, 120, 50, 255), width=4)
    return im

def ic_restaurant(col=None):  # restaurante de beira de estrada com telhado vermelho
    im, d = _cv(640, 440); c = (col or LOB) + (255,)
    d.rectangle([60, 200, 580, 420], fill=(200, 186, 160, 255), outline=(120, 110, 96, 255), width=6)
    d.polygon([(30, 210), (320, 70), (610, 210)], fill=c)
    for i in range(4): d.rectangle([100 + i * 125, 260, 170 + i * 125, 340], fill=GOLD + (255,), outline=(90, 80, 70, 255), width=4)
    d.rectangle([290, 330, 350, 420], fill=(70, 50, 40, 255))
    d.rounded_rectangle([200, 150, 440, 200], radius=8, fill=INK + (255,)); d.text((320, 175), "SEAFOOD", font=font(PB, 30), fill=PAPER + (255,), anchor="mm")
    d.line([(0, 425), (640, 425)], fill=(60, 64, 72, 255), width=10); return im

def ic_locked(col=None):  # porta trancada com aviso
    im, d = _cv(420, 560)
    d.rectangle([20, 20, 400, 540], fill=(60, 44, 36, 255), outline=(110, 84, 64, 255), width=10)
    d.rectangle([70, 70, 350, 300], fill=(30, 36, 46, 255)); d.rounded_rectangle([90, 140, 330, 230], radius=6, fill=PAPER + (255,))
    d.text((210, 185), "CLOSED", font=font(AB, 52), fill=RED + (255,), anchor="mm")
    d.rounded_rectangle([290, 340, 340, 440], radius=10, fill=GOLD + (255,))
    d.line([(150, 330), (270, 330)], fill=(160, 160, 166, 255), width=14); d.arc([170, 280, 250, 380], 180, 360, fill=(160, 160, 166, 255), width=14)
    d.rounded_rectangle([160, 330, 260, 420], radius=10, fill=(150, 150, 156, 255)); return im

def ic_tag(col=None):  # etiqueta de leilão
    im, d = _cv(420, 260); c = (col or GOLD) + (255,)
    d.polygon([(0, 130), (90, 20), (410, 20), (410, 240), (90, 240)], fill=c); d.ellipse([60, 110, 100, 150], fill=INK + (255,))
    d.text((250, 95), "LOT #", font=font(PB, 40), fill=INK + (255,), anchor="mm"); d.text((250, 170), "SOLD", font=font(AB, 60), fill=INK + (255,), anchor="mm"); return im

def ic_crab(col=None):  # caranguejo (snow crab)
    im, d = _cv(520, 380); c = (col or (220, 110, 70)) + (255,)
    d.ellipse([150, 150, 370, 290], fill=c, outline=(160, 70, 40, 255), width=4)
    for s in (-1, 1):
        for j in range(4):
            x0 = 260 + s * 90; y0 = 210 + j * 22
            d.line([(x0, y0), (260 + s * (190 + j * 10), 170 + j * 50), (260 + s * (240 + j * 4), 260 + j * 30)], fill=c, width=12, joint="curve")
        d.line([(260 + s * 70, 160), (260 + s * 130, 70)], fill=c, width=14); d.ellipse([260 + s * 130 - 40, 20, 260 + s * 130 + 40, 100], fill=c)
    d.ellipse([228, 160, 244, 176], fill=INK + (255,)); d.ellipse([276, 160, 292, 176], fill=INK + (255,)); return im

def ic_can(col=None):  # lata de atum genérica + navio
    im, d = _cv(360, 300); c = (col or (40, 90, 150)) + (255,)
    d.ellipse([40, 230, 320, 290], fill=(150, 156, 166, 255)); d.rectangle([40, 120, 320, 260], fill=c); d.ellipse([40, 90, 320, 150], fill=(190, 196, 206, 255))
    d.ellipse([70, 100, 290, 140], outline=(140, 146, 156, 255), width=4); d.text((180, 200), "TUNA", font=font(AB, 54), fill=PAPER + (255,), anchor="mm"); return im

def ic_house(col=None):  # casa (metáfora do sale-leaseback)
    im, d = _cv(420, 380); c = (col or (90, 110, 140)) + (255,)
    d.rectangle([60, 170, 360, 370], fill=c, outline=PAPER + (255,), width=6); d.polygon([(30, 180), (210, 30), (390, 180)], fill=(160, 60, 50, 255))
    d.rectangle([180, 260, 240, 370], fill=(60, 44, 36, 255)); d.rectangle([90, 210, 150, 260], fill=GOLD + (255,)); d.rectangle([270, 210, 330, 260], fill=GOLD + (255,)); return im

def ic_gavel(col=None):  # martelo de juiz
    im, d = _cv(460, 360)
    hd = Image.new("RGBA", (240, 110), (0, 0, 0, 0)); hdd = ImageDraw.Draw(hd)
    hdd.rounded_rectangle([0, 0, 240, 110], radius=20, fill=(120, 76, 44, 255)); hdd.rectangle([30, 0, 50, 110], fill=GOLD + (255,)); hdd.rectangle([190, 0, 210, 110], fill=GOLD + (255,))
    d.line([(150, 140), (380, 300)], fill=(140, 92, 54, 255), width=26); paste(im, hd.rotate(35, expand=True, resample=Image.BICUBIC), 150, 130, "mm")
    d.rounded_rectangle([40, 300, 300, 350], radius=12, fill=(100, 64, 36, 255)); return im

ICONS.update({"lobster": ic_lobster, "shrimp": ic_shrimp, "plate": ic_plate, "biscuit": ic_biscuit, "restaurant": ic_restaurant, "locked": ic_locked,
              "tag": ic_tag, "crab": ic_crab, "can": ic_can, "house": ic_house, "gavel": ic_gavel})
