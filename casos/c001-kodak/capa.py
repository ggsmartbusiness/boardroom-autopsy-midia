import sys, os
sys.path.insert(0, "../../motor"); from bae import *
W, H = 1280, 720
im = grid_bg(W, H, step=54).convert("RGBA"); d = ImageDraw.Draw(im)
cam = ICONS["camera75"](None); paste(im, cam, 960, 330, "mm", 1, .95, -4)
d.text((60, 110), "THEY", font=font(AB, 130), fill=PAPER); d.text((60, 250), "INVENTED", font=font(AB, 118), fill=GOLD); d.text((60, 390), "IT FIRST.", font=font(AB, 130), fill=PAPER)
st = stamp_layer("BANKRUPT", 96, RED).rotate(-10, expand=True, resample=Image.BICUBIC); paste(im, st, 940, 560, "mm")
lg = logo_layer(.8); paste(im, lg, 60, 640, "lm")
d.text((W - 40, 40), "CASE #001", font=font(PB, 34), fill=GOLD, anchor="ra")
im.convert("RGB").save("capa_longo.jpg", quality=92); print("ok")
