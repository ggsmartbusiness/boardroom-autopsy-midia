# Bíblia em Mapas · curto do especial de Natal: o rei que tinha medo de um bebê (vertical 1080x1920), estilo v3
import sys, os
os.environ["VERT"] = "1"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eng import *

SPR.update({"coin": ("coin_aug.png", 300, 270), "augustus": ("augustus.png", 420, 560), "herod": ("herod_king.png", 220, 640),
            "manger": ("manger.png", 520, 400), "incense": ("incense.png", 300, 440)})
TL = Timeline(EP + "/short.json", EP + "/audio", start=0.25, tail=11.3)
A = TL.A
VIEWS = {"beth": View(35.08, 35.40, 31.50, 31.95), "judeia": View(34.2, 36.2, 30.9, 32.9)}
GEO = {"Belém": (35.20, 31.705), "Herodium": (35.241, 31.666), "Jerusalém": (35.23, 31.78), "Cesareia": (34.89, 32.50), "Massada": (35.35, 31.31)}
E = Engine(TL, VIEWS, GEO); add = E.add
CX, CY = W / 2, H / 2
b = "s01"
add(0.0, "black", [pnl("loc_frank.jpg", CX, 760, 1000, 900, A(b) + .05, "sepia", seed=1, anim="none"), counter(0, 5, "{} KM", "huge_gold", CX, 330, A(b) + .1, d=.6, sc=.8),
    tg("DO LUGAR ONDE JESUS NASCEU", "beb_light", CX, 1260, A(b, "onde Jesus nasceu") - .2, rot=-2, anim="slam", sc=.8), flash(A(b) + .05, (255, 240, 210), .18)],
    cam=(1.0, 1.12, CX, 760, 0, 0), trans="cut", back=("loc_frank.jpg", "ht", .16, None))
add(A(b, "havia um morro"), "terra", [tg("UM MORRO\nFEITO À MÃO", "huge_light", CX, 420, A(b, "feito à mão") - .4, rot=-2, anim="slam", sc=.6),
    pnl("loc_frank_summit.jpg", CX, 900, 900, 600, A(b, "palácio-fortaleza") - .5, "sepia", seed=2, rot=2), stamp("PALÁCIO-FORTALEZA", CX, 1240, A(b, "palácio-fortaleza"), color=CREAM, rot=-5, size=90)],
    cam=(1.0, 1.1, CX, 760, 0, 0), trans="punch")
add(A(b, "O dono era"), "paper", [spr("herod", 300, 800, A(b, "O dono era") - .1, anim="slide_u", rot=-3, mw=260, mh=760), icon("crown", 300, 360, A(b, "Herodes"), s=.6, col=GOLDB, anim="slam"),
    tg("HERODES,\nO GRANDE", "huge_light", 720, 620, A(b, "Herodes, o Grande") - .1, rot=-2, anim="slam", sc=.5)], cam=(1.1, 1.0, CX, 760, 0, 0), trans="whip", back=("met_466649.jpg", "ht", .12, None))
add(A(b, "Herodes foi um"), "lapis_d", [tg("UM DOS MAIORES\nCONSTRUTORES DA\nANTIGUIDADE", "big_gold", CX, 420, A(b, "maiores construtores") - .5, rot=-1, anim="slam", sc=.8), pnl("loc_caes1.jpg", CX, 950, 900, 600, A(b, "Herodes foi um") + .3, "sepia", seed=6, rot=-2, anim="slide_u")],
    cam=(1.0, 1.08, CX, 760, 0, 0), trans="cut")
add(A(b, "Ampliou o Templo"), "black", [pnl("loc_wall2.jpg", CX, 820, 860, 900, A(b, "Ampliou o Templo") - .1, "sepia", seed=3, anim="slide_u", rot=2),
    tg("O TEMPLO DE JERUSALÉM", "big_gold", CX, 300, A(b, "Templo de Jerusalém") - .2, rot=-2, anim="slam", sc=.7), mk("o muro existe até hoje", CX, 1290, A(b, "Templo de Jerusalém") + .6, size=60, color=CREAM)],
    cam=(1.0, 1.12, CX, 800, 0, 0), trans="whip")
add(A(b, "criou uma cidade"), mapv="judeia", z=(1.0, 1.25), focus=(34.95, 31.9), items=[pin("Cesareia", A(b, "criou uma cidade"), label="Cesareia", dy=-150, col=BRICK),
    pin("Jerusalém", A(b, "criou uma cidade") + .3, label="Jerusalém", dx=200, dy=-40, col=BLUE), pin("Massada", A(b, "Massada") - .2, label="Massada", dx=-180, dy=-40, col=BRICK)], trans="punch")
add(A(b, "Mas ele vivia"), "terra", [stamp("MEDO DE PERDER O TRONO", CX, 420, A(b, "medo de perder") - .2, color=CREAM, rot=-5, size=80),
    icon("person", 280, 860, A(b, "a esposa") - .2, s=.6, col=(120, 60, 80)), xmark(280, 860, A(b, "Mariane"), s=110), tg("MARIANE", "beb_dark", 280, 1060, A(b, "Mariane"), sc=.7, rot=-3),
    icon("person", 620, 860, A(b, "três dos próprios") - .2, s=.45, col=(60, 80, 110)), icon("person", 760, 860, A(b, "três dos próprios"), s=.45, col=(60, 80, 110)),
    icon("person", 900, 860, A(b, "três dos próprios") + .2, s=.45, col=(60, 80, 110)), xmark(760, 860, A(b, "próprios filhos"), s=180),
    tg("3 FILHOS", "beb_red", 760, 1060, A(b, "próprios filhos"), sc=.7, rot=2)], cam=(1.0, 1.1, CX, 760, 0, 0), trans="whip")
add(A(b, "Conta-se que"), "paper", [spr("augustus", CX, 520, A(b, "Conta-se") - .1, anim="slide_u", rot=-3, mw=380, mh=500), tg("AUGUSTO BRINCOU:", "type", CX, 830, A(b, "brincou")),
    tg("“É MELHOR SER\nO PORCO DE HERODES\nDO QUE FILHO DELE”", "quote", CX, 1080, A(b, "é melhor ser") - .1, anim="type", cps=30, sc=1.2)], cam=(1.0, 1.1, CX, 800, 0, 0), trans="punch")
add(A(b, "porque Herodes"), "lapis_d", [tg("LEI JUDAICA", "big_gold", CX, 380, A(b, "lei judaica") - .3, rot=-2, anim="slam"), stamp("NÃO COMIA PORCO", CX, 640, A(b, "não comia porco") - .1, color=CREAM, rot=-5, size=100),
    check(300, 960, A(b, "não comia porco") + .6, s=70), tg("O PORCO: SEGURO", "beb_gold", 640, 960, A(b, "não comia porco") + .6, sc=.75),
    xmark(300, 1160, A(b, "não comia porco") + 1.0, s=90), tg("OS FILHOS: NÃO", "beb_red", 640, 1160, A(b, "não comia porco") + 1.0, sc=.75)],
    cam=(1.0, 1.08, CX, 760, 0, 0), trans="cut")
add(A(b, "Agora imagina"), "black", [spr("herod", 850, 1050, A(b, "Agora imagina"), anim="slide_r", rot=5, mw=200, mh=560),
    tg("“ONDE ESTÁ O REI\nDOS JUDEUS QUE\nACABOU DE NASCER?”", "quote", CX, 560, A(b, "onde está") - .2, anim="type", cps=32, sc=1.15, rot=-1),
    tg("estrangeiros perguntam", "type_dark", 380, 300, A(b, "estrangeiros"))], cam=(1.0, 1.12, CX, 700, 0, 0), trans="whip", back=("met_436104.jpg", "ht", .12, None))
add(A(b, "Segundo o Evangelho"), "lapis_d", [pnl("met_437611.jpg", CX, 820, 980, 720, A(b, "Segundo o Evangelho") - .2, "color", seed=4, anim="slide_u", rot=-2),
    tg("EVANGELHO DE MATEUS", "big_gold", CX, 330, A(b, "Mateus") - .2, rot=-2, anim="slam", sc=.75), tg("os magos, Sassetta, c. 1435 (Met)", "cap", CX, 1230, A(b, "Segundo o Evangelho"))],
    cam=(1.0, 1.1, CX, 800, 0, 0), trans="punch")
add(A(b, "E aquele bebê"), mapv="beth", z=(1.0, 1.3), focus=GEO["Belém"], items=[pin("Belém", A(b, "aquele bebê") - .1, label="Belém", dy=-150),
    pin("Herodium", A(b, "do alto do palácio") - .3, label="palácio de Herodes", dy=110, col=BRICK), line([GEO["Herodium"], GEO["Belém"]], A(b, "dava para ver") - .2, d=.6, color=RED, w=7, geo=True, dash=True),
    icon("star", 820, 420, A(b, "aquele bebê") + .2, s=.35, col=GOLDB), tg("~5 km", "beb_light", 300, 1200, A(b, "dava para ver"), rot=-3, anim="slam")], trans="cut")
add(A(b, "O episódio completo"), "lapis_d", [tg("EPISÓDIO COMPLETO", "mid_gold", CX, 330, A(b, "O episódio completo") - .1, anim="slam"),
    tg("ONDE JESUS\nNASCEU?", "huge_gold", CX, 600, A(b, "O episódio completo") + .3, anim="slam", sc=.6), mk("a Judeia de Herodes no mapa", CX, 900, A(b, "mapa da Judeia"), size=62, color=CREAM),
    pnl("loc_herodium_belfry.jpg", CX, 1150, 520, 300, A(b, "está no canal") - .3, "sepia", seed=5, rot=2, crop=(.05, .45, .95, .85))], cam=(1.0, 1.1, CX, 700, 0, 0), trans="whip")
add(A(b, "está no canal") + 1.3, "paper", [logo(CX, 420, A(b, "está no canal") + 1.4), tg("BÍBLIA EM MAPAS", "big_dark", CX, 700, A(b, "está no canal") + 1.6, anim="slam", sc=.85),
    tg("INSCREVA-SE", "mid_red", CX, 860, A(b, "está no canal") + 2.0, rot=1.5, anim="slam"), tg("FELIZ NATAL!", "huge_gold", CX, 1100, A(b, "está no canal") + 2.6, anim="slam", sc=.55),
    icon("star", 860, 300, A(b, "está no canal") + 3.0, s=.35, col=GOLDB), tg("vídeo longo no canal do YouTube", "type", CX, 1270, A(b, "está no canal") + 3.6)], trans="punch")

E.finalize()
if __name__ == "__main__": run_cli(E, "s10")
