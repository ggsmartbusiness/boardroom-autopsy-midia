import sys
sys.path.insert(0, "../../motor"); sys.path.insert(0, "."); from bae import *
import icons_enron  # noqa
W, H = 1280, 720
im = grid_bg(W, H, step=54).convert("RGBA"); d = ImageDraw.Draw(im)
paste(im, ICONS["tower"](None), 1060, 400, "mm", 1, .95, 0)
paste(im, ICONS["shredder"](None), 860, 520, "mm", 1, .55, -8)
d.text((60, 70), "$90.75", font=font(AB, 130), fill=GREEN)
d.text((60, 230), "→ 61¢", font=font(AB, 170), fill=RED)
d.text((66, 440), "IN 15 MONTHS", font=font(AB, 72), fill=PAPER)
st = stamp_layer("COOKED BOOKS", 56, RED).rotate(-6, expand=True, resample=Image.BICUBIC); paste(im, st, 330, 590, "mm")
paste(im, logo_layer(.6), 60, 675, "lm"); d.text((W - 40, 40), "CASE #005", font=font(PB, 34), fill=GOLD, anchor="ra")
im.convert("RGB").save("capa_longo.jpg", quality=92); print("ok")
