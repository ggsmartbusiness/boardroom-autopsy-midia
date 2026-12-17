# thumbnail do especial de Natal: palácio de Herodes (Herodium) x presépio, a 5 km
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eng import *
from PIL import ImageEnhance
SRC = EP + "/src/"; Wt, Ht = 1920, 1080
def fill(path, w, h, center=(.5, .5), crop=None):
    im = Image.open(path).convert("RGB")
    if crop: im = im.crop(crop)
    s = max(w / im.width, h / im.height); im = im.resize((int(im.width * s + 1), int(im.height * s + 1)), Image.LANCZOS)
    x = int((im.width - w) * center[0]); y = int((im.height - h) * center[1]); return im.crop((x, y, x + w, y + h))
c = bgimg("black").convert("RGBA").resize((Wt, Ht))
L = fill(SRC + "loc_frank.jpg", 900, 760, center=(.5, .3))
L = ImageEnhance.Contrast(ImageEnhance.Color(L).enhance(.3)).enhance(1.35)
Lp = torn(L.convert("RGBA"), amp=7, rim=9, seed=3).rotate(2.5, expand=True, resample=Image.BICUBIC)
c.alpha_composite(shadow(Lp, off=(8, 10), blur=8, op=.45), (30, 220))
im = Image.open(SRC + "met_436104.jpg").convert("RGB"); w, h = im.size
R = fill(SRC + "met_436104.jpg", 860, 760, crop=(0, int(h * .45), int(w * .62), h), center=(.3, .5))
R = ImageEnhance.Contrast(R).enhance(1.15)
Rp = torn(R.convert("RGBA"), amp=7, rim=9, seed=5).rotate(-2.5, expand=True, resample=Image.BICUBIC)
c.alpha_composite(shadow(Rp, off=(8, 10), blur=8, op=.45), (975, 230))
d = ImageDraw.Draw(c)
for x in range(760, 1160, 46): d.line([(x, 600), (x + 26, 600)], fill=RED + (255,), width=14)
k = TG("5 KM", "huge_gold").rotate(-4, expand=True, resample=Image.BICUBIC); c.alpha_composite(k, (Wt // 2 - k.width // 2, 470))
q = TG("O REI", "big_brick").rotate(3, expand=True, resample=Image.BICUBIC); c.alpha_composite(q, (110, 880))
q2 = TG("O BEBÊ", "big_gold").rotate(-3, expand=True, resample=Image.BICUBIC); c.alpha_composite(q2, (1450, 890))
q3 = TG("ONDE JESUS NASCEU?", "big_light").rotate(-1.5, expand=True, resample=Image.BICUBIC); q3 = q3.resize((int(q3.width * 1.25), int(q3.height * 1.25)))
c.alpha_composite(q3, (Wt // 2 - q3.width // 2, 30))
c.convert("RGB").resize((1280, 720), Image.LANCZOS).save(sys.argv[1], quality=92); print("ok")
