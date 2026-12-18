# Case #003 · Nokia · ilustrações próprias do caso (registradas em bae.ICONS)
from bae import *
from bae import _cv

def ic_brick(col=None):  # Mobira Cityman, o "tijolo"
    im, d = _cv(240, 620); c = col or (52, 56, 66)
    d.rectangle([100, 0, 124, 130], fill=(30, 30, 34, 255))  # antena
    d.rounded_rectangle([20, 110, 220, 610], radius=26, fill=c + (255,), outline=(100, 106, 120, 255), width=6)
    d.rectangle([50, 150, 190, 230], fill=(90, 140, 90, 255)); d.text((120, 190), "88:88", font=font(PB, 30), fill=(30, 50, 30, 255), anchor="mm")
    for i in range(3):
        for j in range(5): d.rounded_rectangle([48 + i * 52, 260 + j * 62, 90 + i * 52, 300 + j * 62], radius=6, fill=(PAPER if j < 4 else GOLD) + (255,))
    d.text((120, 585), "CITYMAN", font=font(PB, 22), fill=GOLD + (255,), anchor="mm"); return im

def ic_candybar(col=None):  # celular clássico de teclado
    im, d = _cv(260, 560); c = col or (40, 60, 110)
    d.rounded_rectangle([10, 10, 250, 550], radius=70, fill=c + (255,), outline=PAPER + (255,), width=6)
    d.rounded_rectangle([45, 70, 215, 230], radius=10, fill=(150, 180, 120, 255))
    for k in range(6): d.rectangle([70 + k * 16, 150, 82 + k * 16, 162], fill=(30, 50, 30, 255))  # a "cobrinha"
    d.rectangle([150, 120, 162, 162], fill=(30, 50, 30, 255)); d.rectangle([110, 110, 122, 122], fill=(30, 50, 30, 255))
    d.ellipse([95, 250, 165, 300], fill=PAPER + (255,))
    for i in range(3):
        for j in range(4): d.rounded_rectangle([50 + i * 58, 320 + j * 52, 96 + i * 58, 356 + j * 52], radius=14, fill=(210, 214, 224, 255))
    return im

def ic_touch(col=None):  # protótipo de tela grande
    im, d = _cv(320, 560); d.rounded_rectangle([10, 10, 310, 550], radius=30, fill=(26, 28, 34, 255), outline=(col or GOLD) + (255,), width=8)
    d.rectangle([32, 50, 288, 470], fill=(30, 80, 110, 255))
    d.text((160, 120), "www", font=font(PB, 44), fill=PAPER + (255,), anchor="mm")
    for y in range(170, 440, 36): d.line([(55, y), (265 - (y * 13) % 80, y)], fill=(120, 170, 200, 255), width=10)
    d.rounded_rectangle([130, 490, 190, 530], radius=10, outline=PAPER + (255,), width=4); return im

def ic_platform(col=None):  # plataforma de petróleo em chamas
    im, d = _cv(640, 520)
    d.rectangle([0, 430, 640, 520], fill=(20, 40, 70, 255))
    for x in range(0, 640, 60): d.arc([x, 420, x + 60, 450], 180, 360, fill=(70, 110, 160, 255), width=4)
    for x in (150, 460): d.rectangle([x, 260, x + 26, 470], fill=(80, 86, 100, 255))
    d.rectangle([110, 230, 530, 270], fill=(90, 96, 110, 255)); d.rectangle([380, 90, 410, 230], fill=(90, 96, 110, 255))
    d.polygon([(395, 60), (440, 90), (350, 90)], fill=(90, 96, 110, 255)); d.rectangle([160, 170, 330, 230], fill=(60, 64, 76, 255))
    for k, (x, h) in enumerate([(190, 120), (240, 180), (290, 140), (330, 100), (215, 90)]):
        d.polygon([(x - 40, 230), (x, 230 - h), (x + 40, 230)], fill=(RED if k % 2 == 0 else GOLD) + (235,))
    return im

def ic_mill(col=None):  # moinho/fábrica de 1865
    im, d = _cv(560, 420); c = col or (90, 70, 56)
    d.rectangle([40, 160, 380, 400], fill=c + (255,), outline=(130, 100, 80, 255), width=6)
    d.polygon([(30, 170), (210, 70), (390, 170)], fill=(70, 54, 44, 255)); d.rectangle([420, 40, 470, 400], fill=(110, 84, 66, 255))
    for i in range(4): d.rectangle([70 + i * 80, 220, 110 + i * 80, 290], fill=GOLD + (255,))
    d.rectangle([170, 320, 250, 400], fill=(40, 30, 24, 255))
    for k in range(3): d.ellipse([430 + k * 30, 0 - k * 10 + 20, 480 + k * 30, 40 - k * 10 + 20], fill=(150, 150, 150, 160))
    d.line([(0, 405), (560, 405)], fill=(70, 110, 160, 255), width=10); return im

def ic_boot(col=None):  # bota de borracha
    im, d = _cv(360, 420); c = col or (40, 40, 44)
    d.polygon([(90, 10), (210, 10), (210, 300), (340, 330), (340, 400), (60, 400), (60, 300)], fill=c + (255,), outline=(90, 90, 96, 255))
    d.rectangle([80, 10, 220, 50], fill=RED + (255,)); d.rectangle([55, 380, 345, 410], fill=(20, 20, 22, 255)); return im

def ic_drawer(col=None):  # gaveta
    im, d = _cv(620, 380); d.rectangle([20, 20, 600, 360], fill=(70, 52, 40, 255), outline=(110, 84, 64, 255), width=8)
    d.rectangle([60, 140, 560, 330], fill=(90, 68, 52, 255), outline=(40, 30, 24, 255), width=6); d.rounded_rectangle([250, 210, 370, 245], radius=12, fill=GOLD + (255,))
    d.text((310, 80), "NOT FOR RELEASE", font=font(PB, 34), fill=PAPER + (255,), anchor="mm"); return im

def ic_tower(col=None):  # torre de rede / antena 5G
    im, d = _cv(420, 560); c = col or GREY
    d.line([(210, 60), (90, 540)], fill=c + (255,), width=10); d.line([(210, 60), (330, 540)], fill=c + (255,), width=10)
    for y in range(140, 540, 80):
        x = 120 * (y - 60) / 480; d.line([(210 - x, y), (210 + x, y)], fill=c + (255,), width=6)
    for r in (40, 80, 120): d.arc([210 - r, 60 - r, 210 + r, 60 + r], 220, 320, fill=GREEN + (255,), width=8)
    d.ellipse([195, 45, 225, 75], fill=GOLD + (255,)); return im

def ic_android(col=None):  # robozinho genérico (sem logo)
    im, d = _cv(320, 380); c = col or GREEN
    d.pieslice([40, 20, 280, 240], 180, 360, fill=c + (255,)); d.rectangle([40, 140, 280, 320], fill=c + (255,))
    d.ellipse([100, 70, 124, 94], fill=INK + (255,)); d.ellipse([196, 70, 220, 94], fill=INK + (255,))
    d.line([(90, 40), (70, 0)], fill=c + (255,), width=8); d.line([(230, 40), (250, 0)], fill=c + (255,), width=8)
    d.rounded_rectangle([90, 300, 140, 380], radius=20, fill=c + (255,)); d.rounded_rectangle([180, 300, 230, 380], radius=20, fill=c + (255,)); return im

ICONS.update({"brick": ic_brick, "candybar": ic_candybar, "touch": ic_touch, "platform": ic_platform, "mill": ic_mill, "boot": ic_boot,
              "drawer": ic_drawer, "tower": ic_tower, "android": ic_android})
