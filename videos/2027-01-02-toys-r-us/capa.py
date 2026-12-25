"""Capa do longo (1280x720): loja em liquidação + a conta de juros por ano."""
import os
from PIL import Image, ImageDraw, ImageEnhance, ImageFont, ImageOps
P = os.path.dirname(os.path.abspath(__file__)); F = P + "/../../canal/fonts/"
W, H = 1280, 720; OURO, VERM, PAPEL = (226, 172, 64), (230, 62, 48), (245, 240, 230)
foto = Image.open(P + "/imagens/miami.jpg").convert("RGB")
im = ImageEnhance.Contrast(ImageOps.fit(foto, (W, H), centering=(.5, .2))).enhance(1.1)
sombra = Image.linear_gradient("L").resize((W, H)).point(lambda v: max(0, min(245, int((v - 95) * 3.2))))
im = Image.composite(Image.new("RGB", (W, H), (10, 12, 18)), im, sombra)
d = ImageDraw.Draw(im); f = lambda n: ImageFont.truetype(F + "ArchivoBlack-Regular.ttf", n)
d.text((56, 395), "$400M+", font=f(185), fill=OURO)
d.text((60, 600), "A YEAR, JUST IN INTEREST", font=f(64), fill=PAPEL)
im.save(P + "/capa_longo.jpg", quality=92)
