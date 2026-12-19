import sys
sys.path.insert(0, "../../motor"); sys.path.insert(0, "."); from bae import *
import icons_rl  # noqa
W, H = 1280, 720
im = grid_bg(W, H, step=54).convert("RGBA"); d = ImageDraw.Draw(im)
paste(im, ICONS["plate"](None), 1000, 470, "mm", 1, .85, -6)
paste(im, ICONS["lobster"](None), 1080, 210, "mm", 1, .42, 18)
d.text((60, 90), "$11M", font=font(AB, 120), fill=GREY); d.line([(55, 165), (400, 165)], fill=RED, width=10)
d.text((60, 230), "$190M", font=font(AB, 150), fill=RED); d.text((66, 400), "A YEAR IN RENT", font=font(AB, 64), fill=PAPER)
st = stamp_layer("THE REAL BILL", 56, RED).rotate(-6, expand=True, resample=Image.BICUBIC); paste(im, st, 330, 560, "mm")
paste(im, logo_layer(.6), 60, 670, "lm"); d.text((W - 40, 40), "CASE #004", font=font(PB, 34), fill=GOLD, anchor="ra")
im.convert("RGB").save("capa_longo.jpg", quality=92); print("ok")
