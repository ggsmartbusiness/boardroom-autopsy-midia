"""Capa do longo (1280x720): foto do estande no Web Summit + previsão contra venda real."""
import os
from PIL import Image, ImageDraw, ImageEnhance, ImageFont, ImageOps
P = os.path.dirname(os.path.abspath(__file__)); F = P + "/../../canal/fonts/"
W, H = 1280, 720; OURO, VERM, PAPEL = (226, 172, 64), (230, 62, 48), (245, 240, 230)
im = ImageEnhance.Brightness(ImageOps.fit(Image.open(P + "/imagens/bo6.jpg").convert("RGB"), (W, H), centering=(.8, .4))).enhance(.95)
sombra = Image.linear_gradient("L").rotate(-90).resize((W, H)).point(lambda v: min(255, int(v * 1.25)))
im = Image.composite(Image.new("RGB", (W, H), (10, 12, 18)), im, sombra)
d = ImageDraw.Draw(im); f = lambda n: ImageFont.truetype(F + "ArchivoBlack-Regular.ttf", n)
d.text((60, 70), "FORECAST", font=f(62), fill=PAPEL)
d.text((56, 135), "$220M", font=f(190), fill=OURO)
d.text((60, 375), "ACTUAL SALES", font=f(62), fill=PAPEL)
d.text((56, 440), "$50M", font=f(190), fill=VERM)
im.save(P + "/capa_longo.jpg", quality=92)
