import sys
sys.path.insert(0, "../../motor"); sys.path.insert(0, "."); from bae import *
import icons_bb  # noqa
from icons_bb import LED
W, H = 1280, 720
im = grid_bg(W, H, step=54).convert("RGBA"); d = ImageDraw.Draw(im)
paste(im, ICONS["berry"](None), 1010, 375, "mm", 1, 1.08, -9)
LED(0, 1178, 121, 17).draw(im, 0)
d.text((60, 50), "$83B", font=font(AB, 210), fill=GREEN)
d.text((60, 275), "→ 0.0%", font=font(AB, 165), fill=RED)
d.text((66, 475), "ITS BEST YEAR CAME", font=font(AB, 48), fill=PAPER); d.text((66, 535), "AFTER THE IPHONE", font=font(AB, 48), fill=GOLD)
paste(im, logo_layer(.6), 60, 670, "lm"); d.text((380, 670), "CASE #007", font=font(PB, 34), fill=GOLD, anchor="lm")
im.convert("RGB").save("capa_longo.jpg", quality=92); print("ok")
