# vinheta de abertura (4,2 s) do Bíblia em Mapas
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eng import *
TL = Timeline(EP + "/intro.json", EP + "/audio", start=0.0, tail=0.6)
VIEWS = {"mundo": View(26.0, 50.0, 25.0, 39.0)}
GEO = {"Ur": (46.10, 30.96), "Babel": (44.42, 32.54), "Harã": (39.03, 36.86), "Jerusalém": (35.23, 31.78), "Egito": (31.25, 29.85), "Nínive": (43.15, 36.36)}
E = Engine(TL, VIEWS, GEO); add = E.add
CX, CY = W / 2, H / 2
add(0.0, mapv="mundo", z=(1.25, 1.0), focus=(38.5, 32.5), items=[
    pin("Ur", 0.05, label="Ur", dy=110, col=BRICK), pin("Jerusalém", 0.25, label="Jerusalém", dy=-150), pin("Egito", 0.45, label="Egito", dy=110, col=BLUE),
    pin("Babel", 0.35, label="Babel", dx=-150, dy=-60, col=BRICK), pin("Harã", 0.55, label="Harã", dx=140, dy=-60, col=BLUE),
    arrow([GEO["Ur"], GEO["Babel"], (41.5, 34.5), GEO["Harã"]], 0.1, d=.6, geo=True, color=RED, w=9),
    arrow([GEO["Harã"], (37.0, 35.0), GEO["Jerusalém"]], 0.6, d=.4, geo=True, color=RED, w=9),
    arrow([GEO["Jerusalém"], (34.3, 31.2), (32.6, 30.9), GEO["Egito"]], 0.9, d=.4, geo=True, color=RED, w=9)], trans="cut")
add(1.45, "lapis_d", [flash(1.45, (255, 240, 210), .2), logo(CX, 360, 1.5),
    tg("BÍBLIA EM MAPAS", "huge_gold", CX, 660, 1.75, anim="slam", sc=.7),
    mk("a história por trás de cada lugar", CX, 850, 2.3, size=70, color=CREAM, rot=-2),
    pnl("met_544548.jpg", 200, 960, 300, 230, 1.6, "sepia", seed=3, anim="slide_l", rot=-6),
    pnl("met_340218.jpg", 1640, 250, 300, 360, 1.65, "sepia", seed=4, anim="slide_r", rot=5)],
    cam=(1.0, 1.08, CX, CY, 0, 0), trans="punch", back=("met_544548.jpg", "ht", .12, None))
E.finalize()
if __name__ == "__main__": run_cli(E, "intro")
