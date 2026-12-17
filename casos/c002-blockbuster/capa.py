import sys
sys.path.insert(0, "../../motor"); from bae import *
W, H = 1280, 720
im = grid_bg(W, H, step=54).convert("RGBA"); d = ImageDraw.Draw(im)
paste(im, ICONS["envelope"](None), 1090, 270, "mm", 1, .58, 6)
d.text((60, 110), "THEY COULD", font=font(AB, 100), fill=PAPER); d.text((60, 230), "HAVE BOUGHT", font=font(AB, 100), fill=PAPER); d.text((60, 350), "NETFLIX", font=font(AB, 150), fill=RED)
d.text((60, 530), "FOR $50M", font=font(AB, 90), fill=GREEN)
st = stamp_layer("REJECTED", 80, RED).rotate(-10, expand=True, resample=Image.BICUBIC); paste(im, st, 1000, 560, "mm")
paste(im, logo_layer(.6), 60, 670, "lm"); d.text((W - 40, 40), "CASE #002", font=font(PB, 34), fill=GOLD, anchor="ra")
im.convert("RGB").save("capa_longo.jpg", quality=92); print("ok")
