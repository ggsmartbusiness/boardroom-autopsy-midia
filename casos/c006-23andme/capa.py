import sys
sys.path.insert(0, "../../motor"); sys.path.insert(0, "."); from bae import *
import icons_23andme  # noqa
W, H = 1280, 720
im = grid_bg(W, H, step=54).convert("RGBA"); d = ImageDraw.Draw(im)
paste(im, ICONS["helix"](None), 1060, 380, "mm", 1, .85, 12)
paste(im, ICONS["tube"](None), 870, 430, "mm", 1, .85, -14)
d.text((60, 60), "$6B", font=font(AB, 190), fill=GREEN)
d.text((60, 270), "→ $305M", font=font(AB, 130), fill=RED)
d.text((66, 450), "15 MILLION DNA SAMPLES", font=font(AB, 46), fill=PAPER)
st = stamp_layer("FOR SALE", 70, RED).rotate(-7, expand=True, resample=Image.BICUBIC); paste(im, st, 360, 580, "mm")
paste(im, logo_layer(.6), 60, 675, "lm"); d.text((W - 40, 40), "CASE #006", font=font(PB, 34), fill=GOLD, anchor="ra")
im.convert("RGB").save("capa_longo.jpg", quality=92); print("ok")
