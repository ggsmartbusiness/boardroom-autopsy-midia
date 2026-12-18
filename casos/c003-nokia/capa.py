import sys
sys.path.insert(0, "../../motor"); sys.path.insert(0, "."); from bae import *
import icons_nokia  # noqa
W, H = 1280, 720
im = grid_bg(W, H, step=54).convert("RGBA"); d = ImageDraw.Draw(im)
paste(im, ICONS["candybar"](None), 1040, 330, "mm", 1, .95, -8)
d.text((60, 100), "1 IN 2", font=font(AB, 150), fill=GREEN); d.text((60, 270), "SMARTPHONES", font=font(AB, 76), fill=PAPER)
d.text((60, 360), "WERE NOKIA", font=font(AB, 76), fill=PAPER)
st = stamp_layer("TIME OF DEATH: 2013", 54, RED).rotate(-6, expand=True, resample=Image.BICUBIC); paste(im, st, 420, 560, "mm")
paste(im, logo_layer(.6), 60, 670, "lm"); d.text((W - 40, 40), "CASE #003", font=font(PB, 34), fill=GOLD, anchor="ra")
im.convert("RGB").save("capa_longo.jpg", quality=92); print("ok")
