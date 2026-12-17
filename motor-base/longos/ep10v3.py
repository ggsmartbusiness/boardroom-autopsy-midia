# Bíblia em Mapas · Especial de Natal: Onde Jesus nasceu? (longo, 1920x1080, estilo v3)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eng import *

SPR.update({"coin": ("coin_aug.png", 300, 270), "augustus": ("augustus.png", 420, 560), "herod": ("herod_king.png", 220, 640),
            "manger": ("manger.png", 520, 400), "incense": ("incense.png", 300, 440)})
TL = Timeline(EP + "/blocks.json", EP + "/audio")
A = TL.A
VIEWS = {"judeia": View(32.9, 37.94, 30.95, 33.35), "beth": View(34.97, 35.50, 31.60, 31.85), "world": View(-6.0, 62.0, 12.0, 44.0),
         "egito": View(28.0, 37.0, 29.0, 33.3)}
GEO = {"Belém": (35.20, 31.705), "Herodium": (35.241, 31.666), "Jerusalém": (35.23, 31.78), "Nazaré": (35.30, 32.70), "Jericó": (35.44, 31.87),
       "Cesareia": (34.89, 32.50), "Massada": (35.35, 31.31), "Roma": (12.5, 41.9), "Alexandria": (29.92, 31.2), "Babilônia": (44.42, 32.54),
       "Ur": (46.10, 30.96), "Pérsia": (52.89, 29.93), "Saba": (45.3, 15.4), "Samaria": (35.19, 32.28), "Idumeia": (35.0, 31.25)}
E = Engine(TL, VIEWS, GEO); add = E.add
CX, CY = W / 2, H / 2
ROUTE_J = [GEO["Nazaré"], (35.50, 32.52), (35.56, 32.2), (35.52, 31.96), GEO["Jericó"], (35.32, 31.80), GEO["Jerusalém"], GEO["Belém"]]
ROUTE_S = [GEO["Nazaré"], (35.24, 32.45), GEO["Samaria"], (35.22, 32.0), GEO["Jerusalém"]]

# ---------------- b01 · gancho: o palácio perto de Belém ----------------
b = "b01"
add(0.0, "black", [pnl("loc_frank.jpg", CX, CY, 1500, 880, A(b) + .05, "sepia", seed=1, anim="none", crop=(.0, .0, 1, 1)),
    counter(0, 5, "{} KM DE BELÉM", "big_gold", CX, 170, A(b) + .4, d=.6, rot=-2), flash(A(b) + .05, (255, 240, 210), .18)],
    cam=(1.0, 1.18, CX, CY, 0, 0), trans="cut", back=("loc_frank.jpg", "ht", .18, None))
add(A(b, "como um vulcão"), "paper", [pnl("loc_frank.jpg", 700, 560, 1100, 800, A(b, "como um vulcão") - .2, "color", seed=2, anim="slide_l", rot=-2),
    icon("mountain", 1500, 420, A(b, "vulcão"), s=1.1, col=(120, 90, 70), anim="grow"), tg("UM VULCÃO\nCORTADO NO TOPO?", "big_brick", 1500, 760, A(b, "cortado no topo") - .3, rot=3, anim="slam", sc=.8),
    tg("Herodium, c. 1900 (Library of Congress)", "cap", 700, 1000, A(b, "como um vulcão"))], cam=(1.0, 1.12, 800, 520, -40, 0), trans="whip", back=("loc_frank.jpg", "ht", .2, None))
add(A(b, "Não é natural"), "terra", [stamp("NÃO É NATURAL", CX, 330, A(b, "Não é natural") - .1, color=CREAM, rot=-6, size=150),
    tg("LEVANTADO À MÃO", "big_dark", CX, 620, A(b, "levantado à mão"), rot=2, anim="slam"), counter(0, 2000, "há mais de {} anos", "type_dark", CX, 820, A(b, "mais de dois mil") - .2, d=.8)],
    cam=(1.0, 1.12, CX, CY, 0, 0), trans="punch", back=("loc_frank_summit.jpg", "ht", .16, None))
add(A(b, "para esconder"), "lapis_d", [pnl("loc_frank_summit.jpg", 620, 560, 960, 760, A(b, "para esconder") - .2, "sepia", seed=3, anim="slide_u", rot=2),
    lens(1400, 500, 250, 620, 420, A(b, "palácio-fortaleza") - .2, mag=2.3), tg("PALÁCIO-FORTALEZA", "big_gold", 1400, 870, A(b, "palácio-fortaleza"), rot=-2, anim="slam", sc=.85),
    tg("ruínas no topo do Herodium (LoC)", "cap", 620, 1000, A(b, "para esconder"))], cam=(1.0, 1.14, 900, 500, 0, 0), trans="whip")
add(A(b, "O dono era"), "paper", [spr("herod", 520, 560, A(b, "O dono era") - .1, anim="slide_u", rot=-3), icon("crown", 520, 200, A(b, "Herodes"), s=.6, col=GOLDB, anim="slam"),
    tg("HERODES,\nO GRANDE", "huge_light", 1240, 400, A(b, "Herodes, o Grande") - .1, rot=-2, anim="slam", sc=.7), tg("REI DA JUDEIA", "beb_red", 1240, 720, A(b, "rei da Judeia"), rot=3, anim="slam"),
    tg("rei sentado, provavelmente Herodes, séc. XIV (Met)", "cap", 520, 1010, A(b, "O dono era"))], cam=(1.12, 1.0, 900, CY, 0, 0), trans="punch", back=("met_466649.jpg", "ht", .12, None))
add(A(b, "Do alto do palácio"), mapv="beth", z=(1.0, 1.35), focus=GEO["Herodium"], focus2=GEO["Belém"], items=[
    pin("Herodium", A(b, "Do alto") - .2, label="Herodium", dy=110, col=BRICK), pin("Jerusalém", A(b, "Do alto") + .3, label="Jerusalém", dy=110, col=BLUE), geo_text("DESERTO DA JUDEIA", 35.33, 31.62, A(b, "Do alto") + .6, size=48, rot=-6, col=(150, 120, 90)), pin("Belém", A(b, "vilarejo"), label="Belém", dy=-150),
    line([GEO["Herodium"], GEO["Belém"]], A(b, "dava para ver"), d=.7, color=RED, w=7, geo=True, dash=True), tg("~5 km", "beb_light", 1500, 860, A(b, "dava para ver") + .3, rot=-3, anim="slam")], trans="whip")
add(A(b, "segundo os Evangelhos"), "paper", [pnl("loc_herodium_belfry.jpg", 700, 540, 760, 900, A(b, "segundo os Evangelhos") - .2, "sepia", seed=4, anim="slide_l", rot=-2, crop=(.05, .0, .95, 1)),
    tg("NASCEU JESUS", "big_dark", 1380, 380, A(b, "nasceu Jesus"), rot=2, anim="slam"), mk("Belém vista da torre, com o Herodium ao fundo", 1380, 600, A(b, "nasceu Jesus") + .4, size=46, color=INK),
    tg("Belém, c. 1900 (Library of Congress)", "cap", 700, 1010, A(b, "segundo os Evangelhos"))], cam=(1.0, 1.12, 800, 500, 0, 0), trans="cut")
add(A(b, "De um lado"), "black", [pnl("loc_frank.jpg", 500, 540, 800, 860, A(b, "De um lado") - .1, "sepia", seed=5, anim="slide_l", crop=(.1, .1, .9, .9)),
    spr("manger", 1420, 600, A(b, "Do outro"), anim="slide_r", rot=4), icon("star", 1420, 250, A(b, "bebê"), s=.5, col=GOLDB, anim="slam"),
    tg("O REI MAIS TEMIDO", "beb_red", 500, 960, A(b, "mais temido"), rot=-2, anim="slam"), tg("UM BEBÊ NUMA MANJEDOURA", "beb_gold", 1420, 960, A(b, "manjedoura"), rot=2, anim="slam", sc=.8),
    tg("VS", "huge_gold", CX, 520, A(b, "Do outro"), anim="slam", sc=.6)], cam=(1.0, 1.08, CX, CY, 0, 0), trans="punch")
add(A(b, "Neste especial"), "lapis_d", [tg("ESPECIAL DE NATAL", "huge_gold", CX, 240, A(b, "Neste especial") - .1, anim="type", cps=22, sc=.75),
    tg("QUEM MANDAVA", "beb_light", 480, 520, A(b, "quem mandava"), rot=-4, anim="slam"), tg("POR QUE BELÉM", "beb_gold", 1440, 520, A(b, "José e Maria foram"), rot=3, anim="slam"),
    tg("COMO ERA O LUGAR", "beb_light", 480, 760, A(b, "como era aquele"), rot=2, anim="slam"), tg("O QUE DIZ A ARQUEOLOGIA", "beb_red", 1400, 760, A(b, "arqueologia"), rot=-3, anim="slam", sc=.85),
    icon("star", CX, 640, A(b, "Natal") - .4, s=.5, col=GOLDB, anim="grow")], cam=(1.05, 1.16, CX, CY, 0, 0), trans="whip", back=("met_436104.jpg", "ht", .14, None))

# ---------------- b02 · Roma e os reis clientes ----------------
b = "b02"
add(A(b) - .3, "paper", [tg("1", "huge_light", 300, 300, A(b), rot=-4, anim="slam"), tg("O MAPA DO PODER", "big_dark", 1000, 300, A(b, "mapa do poder"), rot=-2, anim="type", cps=24),
    spr("coin", 1500, 700, A(b, "mapa do poder") + .3, rot=8)], cam=(1.0, 1.12, 900, 400, 0, 0), trans="whip", back=("met_248037.jpg", "ht", .14, None))
add(A(b, "quase todo o mundo"), mapv="world", z=(1.0, 1.2), focus=GEO["Roma"], focus2=GEO["Jerusalém"], items=[
    pin("Roma", A(b, "quase todo") - .2, label="Roma", dy=-150), tg("MEDITERRÂNEO", "beb_light", CX, 560, A(b, "Mediterrâneo"), rot=-2, anim="slam"),
    scatter(GEO["Roma"], [(2.0, 40.5), (-3.5, 37.5), (23.7, 38.0), (29.0, 41.0), (35.0, 36.5), GEO["Alexandria"], GEO["Jerusalém"]], A(b, "obedecia a Roma"), d=.8)], trans="cut")
add(A(b, "O imperador era"), "black", [spr("augustus", 560, 560, A(b, "O imperador era") - .1, anim="slide_u", rot=-2),
    tg("AUGUSTO", "huge_gold", 1320, 330, A(b, "Augusto"), anim="slam", sc=.8), tg("o primeiro imperador romano", "type_dark", 1320, 540, A(b, "primeiro imperador")),
    spr("coin", 1320, 800, A(b, "primeiro imperador") + .4, rot=-6, mw=260, mh=230), tg("cabeça de Augusto · denário de Otaviano (Met)", "cap", 560, 1010, A(b, "O imperador era"))],
    cam=(1.0, 1.14, 800, CY, 0, 0), trans="punch", back=("met_547804.jpg", "tint", .14, None))
add(A(b, "não governava tudo"), "paper", [xmark(600, 420, A(b, "não governava") + .2, s=150), tg("TUDO DIRETAMENTE", "big_brick", 600, 420, A(b, "diretamente") - .6, rot=-3, anim="slam"),
    tg("EM REGIÕES DIFÍCEIS…", "type", 1300, 660, A(b, "regiões difíceis"), rot=2, anim="type", cps=24), mk("reis locais", 1300, 860, A(b, "reis locais"), size=96)],
    cam=(1.0, 1.1, CX, CY, 60, 0), trans="whip")
add(A(b, "que cobravam impostos"), "lapis_d", [icon("crown", 400, 520, A(b, "cobravam") - .3, s=1.1, col=GOLDB, anim="grow"),
    check(900, 330, A(b, "cobravam impostos")), tg("COBRAM IMPOSTOS", "mid_gold", 1300, 330, A(b, "cobravam impostos"), rot=-1, anim="slam"),
    check(900, 520, A(b, "mantinham a ordem")), tg("MANTÊM A ORDEM", "mid_gold", 1300, 520, A(b, "mantinham a ordem"), rot=1, anim="slam"),
    check(900, 710, A(b, "respondiam a Roma")), tg("OBEDECEM A ROMA", "mid_red", 1300, 710, A(b, "respondiam a Roma"), rot=-1, anim="slam")],
    cam=(1.0, 1.08, CX, CY, 0, 0), trans="cut")
add(A(b, "Eram os chamados"), "paper", [stamp("REIS CLIENTES", CX, 400, A(b, "reis clientes") - .3, color=RED, rot=-5, size=150),
    spr("coin", 500, 780, A(b, "reis clientes") + .3, rot=-10, mw=240, mh=210), arrow([(700, 780), (1200, 780)], A(b, "uma dessas regiões") - .3, color=INK, w=12),
    tg("JUDEIA", "big_lapis", 1450, 780, A(b, "A Judeia"), rot=3, anim="slam")], cam=(1.1, 1.0, CX, CY, 0, 0), trans="punch")
add(A(b, "Em quarenta"), "lapis_d", [counter(0, 40, "{} a.C.", "huge_gold", CX, 300, A(b, "Em quarenta") - .1, d=.6, sc=.8),
    tg("O SENADO ROMANO DECLARA", "type_lapis", CX, 530, A(b, "Senado romano")), tg("HERODES, REI DOS JUDEUS", "big_gold", CX, 720, A(b, "rei dos judeus") - .2, rot=-2, anim="slam"),
    spr("herod", 1700, 620, A(b, "rei dos judeus"), rot=4, mw=160, mh=460)], cam=(1.0, 1.12, CX, 450, 0, 0), trans="whip", back=("met_466649.jpg", "ht", .12, None))
add(A(b, "Ele precisou"), mapv="judeia", z=(1.1, 1.5), focus=GEO["Jerusalém"], items=[pin("Jerusalém", A(b, "Ele precisou") - .1, label="Jerusalém", dy=-150),
    counter(0, 3, "{} ANOS", "big_dark", 420, 220, A(b, "três anos") - .2, d=.5, rot=-3), tg("+ SOLDADOS ROMANOS", "beb_red", 420, 380, A(b, "soldados romanos"), rot=2, anim="slam"),
    ell(GEO["Jerusalém"][0], GEO["Jerusalém"][1], 120, 90, A(b, "conquistar Jerusalém"), geo=True)], trans="cut")
add(A(b, "Herodes não era"), "paper", [tg("NÃO ERA DE FAMÍLIA\nREAL JUDAICA", "big_dark", 650, 330, A(b, "família real") - .4, rot=-2, anim="slam", sc=.85),
    stamp("IDUMEU", 1400, 320, A(b, "idumeu"), color=BRICK, rot=8, size=150), mk("uma região ao sul", 1400, 520, A(b, "região ao sul"), size=70)],
    cam=(1.0, 1.1, CX, 450, 0, 0), trans="whip", back=("met_466649.jpg", "ht", .1, None))
add(A(b, "de uma região ao sul"), mapv="judeia", z=(1.2, 1.4), focus=GEO["Idumeia"], items=[geo_text("IDUMEIA", 35.0, 31.15, A(b, "região ao sul") + .2, size=80, rot=-6, col=BRICK),
    geo_text("JUDEIA", 35.15, 31.85, A(b, "região ao sul") + .5, size=70, rot=-4), arrow([(35.0, 31.2), (35.15, 31.7)], A(b, "região ao sul") + .6, d=.6, geo=True, color=RED, w=10)], trans="whip")
add(A(b, "muita gente nunca"), "black", [tg("REI LEGÍTIMO?", "huge_gold", CX, 360, A(b, "legítimo") - .6, anim="slam", sc=.75), xmark(CX + 520, 360, A(b, "legítimo") + .2, s=120),
    tg("ESSA INSEGURANÇA", "beb_red", CX, 650, A(b, "Essa insegurança"), rot=-2, anim="slam"), mk("explica muita coisa…", CX, 830, A(b, "explica muita"), size=80, color=CREAM)],
    cam=(1.12, 1.0, CX, CY, 0, 0), trans="punch")

# ---------------- b03 · Herodes, o construtor ----------------
b = "b03"
add(A(b) - .3, "paper", [tg("2", "huge_light", 280, 280, A(b), rot=-4, anim="slam"), tg("HERODES, O CONSTRUTOR", "big_brick", 1050, 280, A(b, "compensou"), rot=-2, anim="type", cps=26),
    mk("da insegurança à pedra", 1050, 520, A(b, "com pedra"), size=90)], cam=(1.0, 1.12, 900, 400, 0, 0), trans="whip", back=("met_286907.jpg", "ht", .14, None))
add(A(b, "Ele foi um dos"), "lapis_d", [tg("UM DOS MAIORES CONSTRUTORES\nDA ANTIGUIDADE", "mid_gold", CX, 170, A(b, "maiores construtores") - .3, rot=-1, anim="slam"),
    icon("temple", 330, 560, A(b, "maiores construtores"), s=.7, col=CREAM, anim="slam"), tg("TEMPLO", "beb_light", 330, 800, A(b, "maiores construtores"), rot=-2, sc=.8),
    icon("boat", 750, 560, A(b, "maiores construtores") + .3, s=.7, col=CREAM, anim="slam"), tg("PORTO", "beb_light", 750, 800, A(b, "maiores construtores") + .3, rot=2, sc=.8),
    icon("mountain", 1170, 560, A(b, "maiores construtores") + .6, s=.7, col=CREAM, anim="slam"), tg("FORTALEZAS", "beb_light", 1170, 800, A(b, "maiores construtores") + .6, rot=-2, sc=.8),
    icon("crown", 1590, 560, A(b, "maiores construtores") + .9, s=.7, col=GOLDB, anim="slam"), tg("PALÁCIOS", "beb_gold", 1590, 800, A(b, "maiores construtores") + .9, rot=2, sc=.8)],
    cam=(1.08, 1.0, CX, 560, 0, 0), trans="cut")
add(A(b, "Em Jerusalém, ampliou"), mapv="judeia", z=(1.2, 1.7), focus=GEO["Jerusalém"], items=[pin("Jerusalém", A(b, "Em Jerusalém") - .1, label="Jerusalém", dy=-150),
    icon("temple", 1500, 300, A(b, "o Templo"), s=.8, col=(90, 70, 60)), tg("AMPLIOU O TEMPLO", "beb_gold", 1500, 500, A(b, "o Templo"), rot=-3, anim="slam")], trans="whip")
add(A(b, "e criou uma esplanada"), "paper", [pnl("met_286901.jpg", 620, 540, 900, 880, A(b, "esplanada") - .3, "sepia", seed=11, anim="slide_l", rot=-2, crop=(.05, .03, .95, .8)),
    tg("ESPLANADA GIGANTESCA", "big_dark", 1400, 280, A(b, "esplanada gigantesca"), rot=2, anim="slam", sc=.8), hl(1130, 1700, 520, A(b, "muros que existem"), h=70),
    tg("muros que existem até hoje", "type", 1400, 520, A(b, "muros que existem") - .1, anim="type", cps=26), tg("Salzmann, 1854 (Met)", "cap", 620, 1010, A(b, "esplanada"))],
    cam=(1.0, 1.14, 800, 520, -40, 0), trans="punch", back=("met_286901.jpg", "ht", .14, None))
add(A(b, "Um pedaço desse"), "black", [pnl("loc_wall2.jpg", 620, 540, 900, 900, A(b, "Um pedaço") - .2, "sepia", seed=12, anim="slide_u", rot=2),
    tg("MURO DAS\nLAMENTAÇÕES", "huge_gold", 1380, 420, A(b, "Muro das Lamentações") - .2, anim="slam", sc=.6), mk("feito no tempo de Herodes", 1380, 720, A(b, "Lamentações") + .5, size=64, color=CREAM),
    tg("Muro Ocidental, c. 1900 (Library of Congress)", "cap", 620, 1010, A(b, "Um pedaço"))], cam=(1.0, 1.12, 900, CY, 0, 0), trans="whip")
add(A(b, "No litoral"), mapv="judeia", z=(1.15, 1.6), focus=GEO["Cesareia"], items=[pin("Cesareia", A(b, "No litoral"), label="Cesareia", dy=-150, col=BRICK),
    tg("CIDADE PORTUÁRIA", "beb_dark", 1400, 250, A(b, "cidade portuária"), rot=-3, anim="slam"), icon("boat", 1400, 450, A(b, "porto artificial"), s=.6, col=(60, 80, 110))], trans="cut")
add(A(b, "com um porto artificial"), "sky", [pnl("loc_caes1.jpg", 700, 560, 1100, 760, A(b, "porto artificial") - .3, "photo", seed=13, anim="slide_l", rot=-2),
    tg("PORTO NO MAR ABERTO", "big_lapis", 1450, 300, A(b, "mar aberto"), rot=3, anim="slam", sc=.8), tg("“CESAREIA”", "big_gold", 1450, 560, A(b, "nome do imperador") - .3, rot=-2, anim="slam", sc=.8),
    mk("em honra a César Augusto", 1450, 760, A(b, "nome do imperador"), size=60), tg("ruínas de Cesareia, c. 1920 (LoC)", "cap", 700, 1000, A(b, "porto artificial"))],
    cam=(1.0, 1.1, 900, CY, -60, 0), trans="whip", back=("loc_caes1.jpg", "tint", .16, None))
add(A(b, "No deserto"), mapv="judeia", z=(1.2, 1.6), focus=GEO["Massada"], items=[pin("Massada", A(b, "No deserto"), label="Massada", dx=-170, dy=-40, col=BRICK),
    geo_text("MAR MORTO", 36.3, 31.45, A(b, "mar Morto"), size=56, rot=-4, col=(40, 70, 100))], trans="punch")
add(A(b, "a fortaleza de Massada"), "terra", [pnl("loc_masada2.jpg", 640, 540, 780, 900, A(b, "a fortaleza de Massada") - .3, "sepia", seed=14, anim="slide_u", rot=-2),
    tg("MASSADA", "huge_light", 1380, 360, A(b, "Massada"), rot=2, anim="slam", sc=.75), mk("no alto de um rochedo", 1380, 620, A(b, "rochedo"), size=80, color=CREAM),
    tg("Massada, c. 1920 (Library of Congress)", "cap", 640, 1010, A(b, "a fortaleza de Massada"))], cam=(1.0, 1.14, 800, 460, 0, -30), trans="whip")
add(A(b, "E perto de Belém"), "paper", [pnl("loc_frank.jpg", 620, 560, 960, 760, A(b, "E perto de Belém") - .2, "color", seed=15, anim="slide_l", rot=2),
    tg("HERODIUM", "big_brick", 1400, 330, A(b, "o Herodium"), rot=-2, anim="slam"), arrow([(1300, 520), (900, 430)], A(b, "morro artificial"), color=RED, w=12),
    mk("o morro artificial", 1450, 620, A(b, "morro artificial"), size=76)], cam=(1.0, 1.12, 800, 520, 0, 0), trans="cut", back=("loc_frank.jpg", "ht", .14, None))
add(A(b, "Em dois mil e sete"), "lapis_d", [counter(1990, 2007, "{}", "huge_gold", 560, 300, A(b, "Em dois mil") - .1, d=.7, sc=.8),
    news(1280, 560, A(b, "arqueólogos") - .1, "ACHADO O TÚMULO\nDE HERODES?", "Arqueólogos israelenses escavam o Herodium", "JERUSALÉM · MAIO DE 2007", w=760, rot=3),
    tg("PODE SER", "beb_red", 560, 600, A(b, "pode ser"), rot=-4, anim="slam"), stamp("TÚMULO DE HERODES", 560, 820, A(b, "túmulo") - .1, color=GOLDB, rot=-6, size=90)],
    cam=(1.0, 1.12, CX, CY, 0, 0), trans="punch", back=("loc_frank_summit.jpg", "ht", .14, None))

# ---------------- b04 · Herodes, o paranoico ----------------
b = "b04"
add(A(b) - .3, "black", [tg("3", "huge_gold", 280, 280, A(b), rot=-4, anim="slam", sc=.8), tg("MARAVILHAS…", "big_gold", 1000, 300, A(b, "maravilhas"), rot=-2, anim="slam"),
    stamp("MEDO DE PERDER O TRONO", 1000, 620, A(b, "medo de perder") - .1, color=RED, rot=-5, size=100)], cam=(1.0, 1.14, 900, 450, 0, 0), trans="whip", back=("met_466649.jpg", "ht", .12, None))
add(A(b, "Herodes mandou matar"), "paper", [icon("person", 420, 520, A(b, "esposa preferida") - .3, s=1.0, col=(120, 60, 80), anim="pop"),
    xmark(420, 520, A(b, "acusada de conspirar"), s=160), tg("MARIANE", "big_brick", 420, 840, A(b, "Mariane"), rot=-3, anim="slam"),
    tg("a esposa preferida", "type", 1200, 360, A(b, "esposa preferida")), tg("ACUSADA DE CONSPIRAR", "beb_red", 1200, 560, A(b, "acusada de conspirar"), rot=2, anim="slam"),
    counter(0, 29, "{} a.C.", "beb_dark", 1200, 760, A(b, "Mariane") + .3, d=.6, rot=-2)], cam=(1.0, 1.1, 800, CY, 0, 0), trans="cut")
add(A(b, "Depois, mandou executar"), "paper", [icon("person", 380, 480, A(b, "dois filhos") - .3, s=.8, col=(60, 80, 110)), icon("person", 680, 480, A(b, "dois filhos"), s=.8, col=(60, 80, 110)),
    xmark(380, 480, A(b, "Alexandre") + .3, s=120), xmark(680, 480, A(b, "Aristóbulo") + .3, s=120),
    tg("ALEXANDRE", "beb_dark", 380, 760, A(b, "Alexandre"), rot=-3, anim="slam", sc=.8), tg("ARISTÓBULO", "beb_dark", 680, 860, A(b, "Aristóbulo"), rot=3, anim="slam", sc=.8),
    tg("DOIS FILHOS", "big_brick", 1400, 360, A(b, "dois filhos"), rot=2, anim="slam"), tg("7 a.C.", "beb_red", 1400, 600, A(b, "Aristóbulo") + .5, rot=-2, anim="slam")],
    cam=(1.0, 1.1, CX, CY, 60, 0), trans="whip")
add(A(b, "E poucos dias"), "lapis_d", [tg("POUCOS DIAS ANTES DE MORRER", "big_gold", CX, 260, A(b, "poucos dias") - .1, rot=-1, anim="slam", sc=.85),
    icon("person", CX, 560, A(b, "mais um filho") - .2, s=.9, col=CREAM), xmark(CX, 560, A(b, "Antípatro") + .2, s=140),
    tg("ANTÍPATRO", "big_brick", CX, 850, A(b, "Antípatro"), rot=-2, anim="slam")], cam=(1.12, 1.0, CX, CY, 0, 0), trans="punch")
add(A(b, "A fama dele"), mapv="world", z=(1.0, 1.15), focus=(24.0, 37.0), items=[pin("Jerusalém", A(b, "A fama") - .2, label="Judeia", dy=-150),
    arrow([GEO["Jerusalém"], (25.0, 36.0), GEO["Roma"]], A(b, "chegou a Roma") - .2, d=.9, geo=True, color=RED, w=10), pin("Roma", A(b, "chegou a Roma") + .5, label="Roma", dy=-150)], trans="whip")
add(A(b, "Um autor romano"), "paper", [icon("scroll", 520, 480, A(b, "Um autor romano") - .2, s=1.1, col=(200, 170, 120), anim="grow"),
    tg("MACRÓBIO", "big_dark", 520, 820, A(b, "Macróbio"), rot=-3, anim="slam"), tg("Saturnais, séc. V", "type", 520, 960, A(b, "Macróbio") + .4),
    spr("augustus", 1420, 540, A(b, "imperador Augusto"), anim="slide_r", rot=3, mw=380, mh=500), tg("“UMA PIADA”", "beb_gold", 1420, 900, A(b, "piada"), rot=2, anim="slam")],
    cam=(1.0, 1.1, CX, CY, -50, 0), trans="cut")
add(A(b, "é melhor ser"), "terra", [tg("“É MELHOR SER O PORCO\nDE HERODES DO QUE\nFILHO DELE”", "quote", CX, 420, A(b, "é melhor ser") - .1, anim="type", cps=28, rot=-1, sc=1.4),
    hl(560, 1360, 380, A(b, "porco de Herodes") + .5, h=60)], cam=(1.2, 1.02, CX, 420, 0, 0), trans="punch", back=("met_547804.jpg", "ht", .14, None))
add(A(b, "Em grego"), "paper", [tg("HYS", "huge_light", 560, 380, A(b, "Em grego") + .2, rot=-3, anim="slam", sc=.8), tg("porco", "type", 560, 580, A(b, "porco e filho")),
    tg("HUIOS", "huge_light", 1360, 380, A(b, "porco e filho") + .4, rot=3, anim="slam", sc=.8), tg("filho", "type", 1360, 580, A(b, "porco e filho") + .7),
    tg("≈", "huge_gold", CX, 380, A(b, "filho soam") + .3, anim="slam", sc=.7), mk("soam parecidas", CX, 800, A(b, "filho soam") + .3, size=90)],
    cam=(1.0, 1.1, CX, 450, 0, 0), trans="whip")
add(A(b, "E tem um detalhe"), "lapis_d", [tg("LEI JUDAICA", "big_gold", 480, 300, A(b, "lei judaica") - .2, rot=-2, anim="slam"),
    tg("NÃO COMIA PORCO", "big_brick", 480, 540, A(b, "não comia porco"), rot=2, anim="slam", sc=.8), check(1230, 400, A(b, "porco estava mais seguro"), s=80),
    tg("O PORCO: SEGURO", "beb_gold", 1530, 400, A(b, "porco estava mais seguro"), rot=-2, anim="slam", sc=.8),
    xmark(1230, 650, A(b, "do que os filhos"), s=100), tg("OS FILHOS: NÃO", "beb_red", 1530, 650, A(b, "do que os filhos"), rot=2, anim="slam", sc=.8)],
    cam=(1.0, 1.1, CX, CY, 0, 0), trans="cut")
add(A(b, "É nesse clima"), "black", [pnl("met_436104.jpg", CX, 560, 1300, 820, A(b, "É nesse clima") - .2, "sepia", seed=16, anim="none", crop=(.0, .3, 1, .8)),
    tg("É NESSE CLIMA…", "big_gold", CX, 180, A(b, "nesse clima"), rot=-2, anim="type", cps=24), mk("que nasce Jesus", CX, 940, A(b, "nascimento de Jesus") - .2, size=90, color=CREAM)],
    cam=(1.0, 1.1, CX, CY, 0, 0), trans="whip")

# ---------------- b05 · em que ano Jesus nasceu ----------------
b = "b05"
add(A(b) - .3, "paper", [tg("4", "huge_light", 280, 280, A(b), rot=-4, anim="slam"), tg("EM QUE ANO JESUS NASCEU?", "big_dark", 1060, 280, A(b, "surpreende"), rot=-2, anim="type", cps=26, sc=.85),
    stamp("NÃO FOI NO ANO 1", 1060, 620, A(b, "não nasceu no ano") - .1, color=RED, rot=-6, size=110)], cam=(1.0, 1.12, 900, 400, 0, 0), trans="whip")
R5 = dict(x0=260, x1=1660, a0=10, a1=-6)
add(A(b, "A contagem antes"), "lapis_d", [ruler(560, A(b, "A contagem") - .2, x0=260, x1=1660, a0=10, a1=-6, step=2, suf=""),
    tg("a.C.", "beb_gold", 420, 400, A(b, "antes e depois"), anim="slam", sc=.8), tg("d.C.", "beb_gold", 1520, 400, A(b, "depois de Cristo"), anim="slam", sc=.8),
    tg("DIONÍSIO, O PEQUENO", "mid_gold", CX, 180, A(b, "Dionísio"), rot=-2, anim="slam"), tg("monge, século VI", "type_lapis", CX, 300, A(b, "século seis")),
    stamp("ERROU", CX, 820, A(b, "errou por alguns") - .1, color=RED, rot=6, size=130)], cam=(1.08, 1.0, CX, 560, 0, 0), trans="cut", deco=False)
add(A(b, "Os Evangelhos de Mateus"), "paper", [icon("scroll", 420, 450, A(b, "Mateus") - .2, s=.8, col=(200, 170, 120)), tg("MATEUS", "beb_dark", 420, 720, A(b, "Mateus"), rot=-3, anim="slam"),
    icon("scroll", 900, 450, A(b, "Lucas"), s=.8, col=(200, 170, 120)), tg("LUCAS", "beb_dark", 900, 720, A(b, "Lucas"), rot=3, anim="slam"),
    arrow([(1080, 520), (1300, 520)], A(b, "no tempo do rei"), color=INK, w=12), spr("herod", 1550, 540, A(b, "no tempo do rei"), anim="slide_r", rot=3, mw=180, mh=520),
    tg("no tempo de Herodes", "type", 1550, 940, A(b, "rei Herodes"))], cam=(1.0, 1.1, CX, CY, 60, 0), trans="whip")
add(A(b, "E o historiador"), "black", [tg("FLÁVIO JOSEFO", "big_gold", CX, 200, A(b, "Flávio Josefo") - .2, rot=-2, anim="slam"), tg("historiador judeu, séc. I", "type_dark", CX, 330, A(b, "Josefo") + .3),
    it("ell", A(b, "eclipse da lua"), x=700, y=620, rx=150, ry=150, d=.6, color=GOLDB, w=11, seed=3, geo=False),
    tg("ECLIPSE DA LUA", "beb_gold", 700, 860, A(b, "eclipse"), rot=-3, anim="slam"), tg("ANTES DA PÁSCOA", "beb_light", 1300, 620, A(b, "antes da Páscoa"), rot=3, anim="slam")],
    cam=(1.0, 1.1, CX, CY, 0, 0), trans="punch")
add(A(b, "A maioria dos"), "lapis_d", [ruler(620, A(b, "A maioria") - .3, x0=260, x1=1660, a0=10, a1=-6, step=2, suf=""),
    band(R5, 4.2, 3.8, 520, 60, A(b, "essa morte"), RED, label="morte de Herodes · 4 a.C."),
    band(R5, 6, 4, 700, 60, A(b, "por volta de seis"), GOLDB, label="nascimento de Jesus · 6 a 4 a.C."),
    tg("MORTE DE HERODES: 4 a.C.", "big_gold", CX, 230, A(b, "essa morte"), rot=-1, anim="slam", sc=.8)], cam=(1.1, 1.0, CX, 560, 0, 0), trans="whip", deco=False)
add(A(b, "E o dia vinte"), "paper", [counter(1, 25, "{} DE DEZEMBRO?", "huge_light", CX, 340, A(b, "E o dia") - .1, d=.7, sc=.7, rot=-2),
    tg("os Evangelhos não dizem o dia", "type", CX, 590, A(b, "não dizem o dia")), stamp("ESCOLHIDA SÉCULOS DEPOIS", CX, 800, A(b, "séculos depois") - .5, color=BLUE, rot=-4, size=90)],
    cam=(1.0, 1.12, CX, CY, 0, 0), trans="cut", back=("met_391582.jpg", "ht", .12, None))

# ---------------- b06 · o censo ----------------
b = "b06"
add(A(b) - .3, "paper", [tg("5", "huge_light", 280, 280, A(b), rot=-4, anim="slam"), tg("POR QUE SAÍRAM DE CASA?", "big_dark", 1060, 280, A(b, "saíram de casa"), rot=-2, anim="type", cps=26, sc=.85),
    pnl("met_437010.jpg", 1060, 680, 900, 480, A(b, "saíram") + .3, "color", seed=21, rot=2, crop=(.0, .3, 1, .9))], cam=(1.0, 1.12, 900, 450, 0, 0), trans="whip", back=("met_437010.jpg", "ht", .12, None))
add(A(b, "Lucas diz que"), "paper", [pnl("met_437010.jpg", 640, 540, 1000, 880, A(b, "Lucas diz") - .2, "color", seed=22, anim="slide_l", rot=-2),
    tg("RECENSEAMENTO", "big_brick", 1450, 330, A(b, "recenseamento"), rot=3, anim="slam", sc=.85), lens(1450, 700, 200, 640, 560, A(b, "cada um foi") , mag=2.0),
    tg("Chegada a Belém, c. 1540 (Met)", "cap", 640, 1010, A(b, "Lucas diz"))], cam=(1.0, 1.12, 800, CY, -40, 0), trans="cut")
add(A(b, "José era da família"), "lapis_d", [icon("crown", 500, 420, A(b, "família de Davi") - .2, s=.9, col=GOLDB), tg("FAMÍLIA DE DAVI", "big_gold", 500, 720, A(b, "família de Davi"), rot=-2, anim="slam"),
    arrow([(780, 560), (1140, 560)], A(b, "Davi era de Belém") - .2, color=CREAM, w=12), tg("BELÉM", "huge_gold", 1450, 560, A(b, "era de Belém"), anim="slam", sc=.7)],
    cam=(1.0, 1.1, CX, CY, 0, 0), trans="punch")
add(A(b, "Aqui os historiadores"), "black", [stamp("DEBATE", CX, 300, A(b, "discutem bastante") - .2, color=GOLDB, rot=-5, size=160),
    tg("LUCAS: CENSO DE QUIRINO", "beb_light", 560, 650, A(b, "Lucas liga"), rot=-3, anim="slam", sc=.8), tg("governador da Síria", "type_dark", 560, 790, A(b, "governador da Síria"))],
    cam=(1.0, 1.1, CX, CY, 0, 0), trans="whip")
R6 = dict(x0=260, x1=1660, a0=8, a1=-8)
add(A(b, "E Josefo registra"), "lapis_d", [ruler(600, A(b, "E Josefo") - .3, x0=260, x1=1660, a0=8, a1=-8, step=2, suf=""),
    band(R6, 4.2, 3.8, 500, 60, A(b, "E Josefo"), RED, label="morte de Herodes"), band(R6, -5.8, -6.2, 700, 60, A(b, "no ano seis"), GOLDB, label="censo de Quirino (Josefo) · 6 d.C."),
    arrow([(1000, 820), (1350, 820)], A(b, "dez anos depois") - .2, color=CREAM, w=10), tg("~10 ANOS DE DIFERENÇA", "mid_gold", CX, 200, A(b, "dez anos depois"), rot=-2, anim="slam")],
    cam=(1.08, 1.0, CX, 560, 0, 0), trans="cut", deco=False)
add(A(b, "Alguns estudiosos"), "paper", [tg("HIPÓTESE 1", "beb_dark", 520, 260, A(b, "Alguns estudiosos"), rot=-3, anim="slam"), tg("Lucas juntou\ndois momentos", "type", 520, 460, A(b, "juntou dois")),
    tg("HIPÓTESE 2", "beb_dark", 1400, 260, A(b, "Outros propõem"), rot=3, anim="slam"), tg("um registro anterior", "type", 1400, 440, A(b, "registro anterior")),
    tg("HIPÓTESE 3", "beb_red", 1400, 640, A(b, "tradução diferente"), rot=-2, anim="slam"), tg("“antes daquele\nfeito por Quirino”", "type", 1400, 840, A(b, "censo antes"))],
    cam=(1.0, 1.08, CX, CY, 0, 0), trans="punch")
add(A(b, "O que não se discute"), "terra", [tg("O QUE NÃO SE DISCUTE:", "type_dark", CX, 250, A(b, "não se discute"), anim="type", cps=26),
    spr("coin", 560, 640, A(b, "censos romanos"), anim="slam", rot=-8, mw=300, mh=270), stamp("COBRAR IMPOSTOS", 1240, 640, A(b, "cobrar impostos") - .2, color=CREAM, rot=-6, size=130)],
    cam=(1.0, 1.12, CX, CY, 0, 0), trans="whip", back=("met_248037.jpg", "ht", .14, None))

# ---------------- b07 · a viagem de Nazaré a Belém ----------------
b = "b07"
add(A(b) - .3, "paper", [tg("6", "huge_light", 280, 280, A(b), rot=-4, anim="slam"), tg("A VIAGEM", "huge_light", 1000, 300, A(b, "mapa da viagem"), rot=-2, anim="slam", sc=.7),
    mk("Nazaré → Belém", 1000, 560, A(b, "mapa da viagem") + .4, size=110)], cam=(1.0, 1.12, 900, 400, 0, 0), trans="whip", back=("loc_naz1.jpg", "ht", .14, None))
add(A(b, "José e Maria moravam"), "paper", [pnl("loc_naz1.jpg", 680, 540, 1080, 820, A(b, "moravam") - .2, "sepia", seed=31, anim="slide_l", rot=-2),
    tg("NAZARÉ", "huge_light", 1460, 360, A(b, "Nazaré"), rot=3, anim="slam", sc=.65), tg("vilarejo pequeno\nna Galileia", "type", 1460, 620, A(b, "vilarejo pequeno")),
    tg("Nazaré, c. 1900 (Library of Congress)", "cap", 680, 1000, A(b, "moravam"))], cam=(1.0, 1.12, 800, CY, -40, 0), trans="cut", back=("loc_naz1.jpg", "ht", .14, None))
add(A(b, "Belém fica na Judeia"), mapv="judeia", z=(1.0, 1.15), focus=(35.3, 32.2), items=[pin("Nazaré", A(b, "Nazaré") - .3, label="Nazaré", dy=-150),
    geo_text("GALILEIA", 35.85, 32.95, A(b, "Galileia"), size=64, rot=-4), pin("Belém", A(b, "Belém fica"), label="Belém", dx=-170, dy=10),
    pin("Jerusalém", A(b, "ao sul de Jerusalém"), label="Jerusalém", dx=200, dy=-90, col=BLUE), geo_text("JUDEIA", 35.1, 31.3, A(b, "na Judeia"), size=64, rot=-4)], trans="whip")
add(A(b, "Em linha reta"), mapv="judeia", z=(1.0, 1.1), focus=(35.3, 32.2), items=[pin("Nazaré", A(b, "Em linha") - 9, label="Nazaré", dy=-150), pin("Belém", A(b, "Em linha") - 9, label="Belém", dy=110),
    line([GEO["Nazaré"], GEO["Belém"]], A(b, "Em linha reta"), d=.7, color=INK, w=6, geo=True, dash=True),
    counter(0, 120, "{} km", "big_dark", 420, 520, A(b, "são uns"), d=.7, rot=-3), stamp("NINGUÉM IA EM LINHA RETA", 1450, 900, A(b, "ninguém ia"), color=RED, rot=-4, size=70)], trans="cut")
add(A(b, "Muitos judeus"), mapv="judeia", z=(1.05, 1.25), focus=GEO["Samaria"], items=[pin("Nazaré", A(b, "Muitos") - 9, label="Nazaré", dy=-150),
    geo_text("SAMARIA", 35.19, 32.28, A(b, "Samaria"), size=70, rot=-4, col=BRICK), line(ROUTE_S, A(b, "evitavam passar") , d=.8, color=(140, 120, 100), w=6, geo=True, dash=True),
    xmark(1060, 560, A(b, "hostilidade antiga"), s=90) if False else stamp("HOSTILIDADE ANTIGA", 1450, 220, A(b, "hostilidade"), color=BRICK, rot=4, size=60)], trans="whip")
add(A(b, "e desciam pelo vale"), mapv="judeia", z=(1.05, 1.3), focus=(35.4, 32.15), focus2=GEO["Jerusalém"], items=[pin("Nazaré", A(b, "e desciam") - 9, label="Nazaré", dy=-150),
    river(A(b, "e desciam") - .4, d=1.2, names=("Jordan",)), geo_text("RIO JORDÃO", 35.75, 32.25, A(b, "rio Jordão"), size=52, rot=-80, col=BLUE),
    arrow(ROUTE_J[:5], A(b, "e desciam"), d=2.2, geo=True, color=RED, w=10), pin("Jericó", A(b, "Jericó"), label="Jericó", dx=0, dy=110, col=BRICK),
    arrow(ROUTE_J[4:], A(b, "subindo depois"), d=1.2, geo=True, color=RED, w=10)], trans="cut")
add(A(b, "passando por Jericó"), "paper", [pnl("loc_jericho.jpg", 620, 560, 980, 760, A(b, "passando por Jericó") + .2, "sepia", seed=32, anim="slide_l", rot=-2),
    tg("JERICÓ", "big_brick", 1420, 340, A(b, "Jericó"), rot=3, anim="slam"), tg("Jericó, c. 1900 (LoC)", "cap", 620, 1000, A(b, "Jericó"))],
    cam=(1.0, 1.12, 800, CY, -40, 0), trans="whip", back=("loc_jericho_mound.jpg", "ht", .14, None))
add(A(b, "Por esse caminho"), "lapis_d", [counter(0, 150, "+{} km", "huge_gold", 560, 300, A(b, "a viagem passava"), d=.8, sc=.75),
    line([(260, 880), (900, 880), (1500, 380), (1700, 380)], A(b, "subida de mais") - .1, d=1.0, color=GOLDB, w=12),
    tg("+1.000 m DE SUBIDA", "mid_gold", 1300, 760, A(b, "mil metros"), rot=-3, anim="slam"), mk("vale do Jordão → Jerusalém", 600, 980, A(b, "no final"), size=54, color=CREAM)],
    cam=(1.0, 1.1, CX, CY, 0, 0), trans="punch", deco=False)
add(A(b, "A pé, ou com"), "sand", [pnl("loc_naz2.jpg", 620, 560, 960, 760, A(b, "A pé") - .3, "sepia", seed=33, anim="slide_u", rot=2),
    counter(1, 7, "4 A {} DIAS", "big_dark", 1420, 320, A(b, "quatro a sete") - .1, d=.6, rot=-3), tg("A PÉ OU DE JUMENTO", "beb_dark", 1420, 560, A(b, "jumento"), rot=2, anim="slam", sc=.85),
    tg("estrada na Galileia, c. 1900 (LoC)", "cap", 620, 1000, A(b, "A pé"))], cam=(1.0, 1.1, 800, CY, 0, 0), trans="whip")
add(A(b, "E Lucas diz que Maria"), "terra", [pnl("met_816629.jpg", 620, 540, 760, 900, A(b, "E Lucas diz") - .3, "color", seed=34, anim="slide_l", rot=-2, crop=(.1, .15, .9, .95)),
    tg("GRÁVIDA", "big_dark", 1400, 380, A(b, "grávida"), rot=-3, anim="slam"), mk("perto de dar à luz", 1400, 600, A(b, "perto de dar") + .2, size=80, color=CREAM),
    tg("Maratti, c. 1664 (Met)", "cap", 620, 1010, A(b, "E Lucas diz"))], cam=(1.0, 1.12, 800, CY, 0, 0), trans="cut")

# ---------------- b08 · Belém e a "hospedaria" ----------------
b = "b08"
add(A(b) - .3, "paper", [tg("7", "huge_light", 280, 280, A(b), rot=-4, anim="slam"), tg("E COMO ERA BELÉM?", "big_dark", 1060, 280, A(b, "como era Belém"), rot=-2, anim="type", cps=24),
    pnl("loc_beth_south.jpg", 1060, 700, 900, 520, A(b, "como era Belém") + .4, "sepia", seed=41, rot=2)], cam=(1.0, 1.12, 900, 450, 0, 0), trans="whip", back=("loc_beth_south.jpg", "ht", .12, None))
add(A(b, "Um vilarejo pequeno"), "paper", [pnl("loc_beth_east.jpg", 700, 560, 1100, 800, A(b, "Um vilarejo") - .2, "sepia", seed=42, anim="slide_l", rot=-2),
    tg("NAS COLINAS", "beb_dark", 1500, 300, A(b, "colinas"), rot=3, anim="slam"), tg("ALGUMAS CENTENAS\nDE MORADORES", "mid_brick", 1500, 580, A(b, "algumas centenas") - .2, rot=-2, anim="slam", sc=.8),
    tg("Belém vista do leste, c. 1900 (LoC)", "cap", 700, 1000, A(b, "Um vilarejo"))], cam=(1.0, 1.12, 800, CY, -40, 0), trans="cut")
add(A(b, "Mas tinha um peso"), "lapis_d", [icon("crown", 500, 420, A(b, "peso enorme") - .2, s=1.0, col=GOLDB, anim="grow"), tg("A CIDADE DO REI DAVI", "big_gold", 1250, 380, A(b, "cidade do rei Davi") - .2, rot=-2, anim="slam", sc=.85),
    icon("scroll", 1250, 700, A(b, "o profeta"), s=.6, col=(200, 170, 120)), tg("MIQUEIAS 5:2", "beb_light", 1250, 900, A(b, "o profeta"), rot=2, anim="slam"),
    mk("“de Belém sairá um governante”", 600, 820, A(b, "sairia um governante") - .2, size=54, color=CREAM)], cam=(1.0, 1.1, CX, CY, 0, 0), trans="punch", back=("loc_beth_frank.jpg", "tint", .12, None))
add(A(b, "Agora, um detalhe"), "paper", [stamp("DETALHE QUE MUDOU", CX, 300, A(b, "detalhe do Natal") - .1, color=RED, rot=-5, size=120),
    tg("“não havia lugar para eles…”", "quote", CX, 600, A(b, "não havia lugar") - .2, anim="type", cps=30, rot=-1, sc=1.2)], cam=(1.12, 1.0, CX, CY, 0, 0), trans="whip")
add(A(b, "no kataluma"), "black", [tg("KATALUMA", "huge_gold", CX, 300, A(b, "kataluma") - .1, anim="type", cps=16, sc=.8), tg("palavra grega", "type_dark", CX, 520, A(b, "kataluma") + .5),
    tg("“HOSPEDARIA”?", "beb_light", CX, 780, A(b, "hospedaria"), rot=-3, anim="slam"), it("ell", A(b, "hospedaria") + .3, x=CX, y=780, rx=300, ry=90, d=.5, color=RED, w=10, seed=4, geo=False)],
    cam=(1.0, 1.12, CX, 450, 0, 0), trans="punch")
add(A(b, "Mas no mesmo"), "paper", [icon("scroll", 420, 480, A(b, "mesmo Evangelho") - .2, s=.9, col=(200, 170, 120)), tg("LUCAS 2:7", "beb_dark", 420, 780, A(b, "mesmo Evangelho"), rot=-3, anim="slam"),
    arrow([(640, 480), (1000, 480)], A(b, "aparece de novo"), color=INK, w=12), tg("LUCAS 22:11", "beb_red", 1300, 300, A(b, "aparece de novo") + .3, rot=3, anim="slam"),
    tg("a sala da\núltima ceia", "type", 1300, 520, A(b, "última ceia") - .3), mk("= quarto de hóspedes", 1300, 800, A(b, "quarto de hóspedes") - .2, size=80)],
    cam=(1.0, 1.1, CX, CY, 60, 0), trans="cut")
add(A(b, "Nas casas simples"), "sand", [rect(300, 260, 1620, 900, A(b, "Nas casas") - .2, d=.8, color=INK, w=10), line([(300, 560), (1100, 560), (1100, 700), (1620, 700)], A(b, "num nível") - .2, d=.8, color=INK, w=10),
    icon("person", 560, 430, A(b, "a família vivia"), s=.6, col=(60, 80, 110)), icon("person", 760, 430, A(b, "a família vivia") + .2, s=.5, col=(120, 60, 80)),
    tg("FAMÍLIA", "beb_dark", 700, 200, A(b, "a família vivia"), rot=-2, anim="slam"), icon("sheep", 1360, 800, A(b, "os animais ficavam"), s=.6, col=CREAM),
    tg("ANIMAIS (NÍVEL MAIS BAIXO)", "beb_red", 1360, 990, A(b, "nível mais baixo") - .3, rot=2, anim="slam", sc=.75), mk("às vezes, uma gruta", 600, 990, A(b, "numa gruta"), size=60)],
    cam=(1.0, 1.08, CX, CY, 0, 0), trans="whip", deco=False)
add(A(b, "A manjedoura era"), "terra", [spr("manger", 600, 560, A(b, "A manjedoura") - .2, anim="slam", rot=-4, mw=640, mh=500),
    tg("MANJEDOURA", "big_dark", 1350, 360, A(b, "manjedoura"), rot=3, anim="slam"), mk("= o cocho dos animais", 1350, 600, A(b, "onde os animais comiam"), size=80, color=CREAM)],
    cam=(1.0, 1.14, 800, CY, 0, 0), trans="punch", back=("met_391582.jpg", "ht", .12, None))

# ---------------- b09 · a gruta e os pastores ----------------
b = "b09"
add(A(b) - .3, "paper", [tg("8", "huge_light", 280, 280, A(b), rot=-4, anim="slam"), tg("UMA TRADIÇÃO BEM ANTIGA", "big_dark", 1060, 280, A(b, "tradição bem antiga"), rot=-2, anim="type", cps=26, sc=.85)],
    cam=(1.0, 1.12, 900, 400, 0, 0), trans="whip", back=("loc_nativity3.jpg", "ht", .14, None))
add(A(b, "No século dois"), "lapis_d", [counter(1, 2, "SÉCULO {}", "huge_gold", 560, 300, A(b, "No século dois") - .1, d=.4, sc=.7),
    tg("JUSTINO", "big_gold", 560, 560, A(b, "Justino"), rot=-2, anim="slam"), tg("nascido na própria região", "type_lapis", 560, 720, A(b, "própria região")),
    tg("“NUMA GRUTA\nPERTO DE BELÉM”", "quote", 1350, 500, A(b, "numa gruta") - .6, anim="type", cps=40, rot=2, sc=1.1)], cam=(1.0, 1.1, CX, CY, 0, 0), trans="cut")
add(A(b, "No século quatro"), "paper", [pnl("loc_nativity1.jpg", 700, 560, 1100, 800, A(b, "No século quatro") - .2, "color", seed=51, anim="slide_l", rot=-2),
    counter(1, 4, "SÉCULO {}", "beb_dark", 1500, 220, A(b, "No século quatro"), d=.4, rot=3), tg("CONSTANTINO", "big_brick", 1500, 420, A(b, "Constantino"), rot=-2, anim="slam", sc=.85),
    tg("igreja sobre a gruta", "type", 1500, 600, A(b, "sobre essa gruta")), tg("Basílica da Natividade, c. 1930 (LoC)", "cap", 700, 1000, A(b, "No século quatro"))],
    cam=(1.0, 1.12, 800, CY, -40, 0), trans="whip", back=("loc_nativity1.jpg", "ht", .14, None))
add(A(b, "a Basílica da Natividade"), "black", [pnl("loc_nativity2.jpg", 620, 540, 960, 760, A(b, "Basílica") - .2, "sepia", seed=52, anim="slide_u", rot=2),
    tg("BASÍLICA DA\nNATIVIDADE", "big_gold", 1420, 340, A(b, "Natividade"), rot=-2, anim="slam", sc=.85),
    stamp("AINDA EM USO", 1420, 720, A(b, "ainda em uso") - .3, color=GOLDB, rot=6, size=100), tg("Library of Congress", "cap", 620, 1000, A(b, "Basílica"))],
    cam=(1.0, 1.12, 800, CY, 0, 0), trans="punch")
add(A(b, "E quem chega"), "lapis_d", [pnl("met_338162.jpg", 620, 540, 900, 820, A(b, "E quem chega") - .2, "color", seed=53, anim="slide_l", rot=-2),
    tg("QUEM CHEGA PRIMEIRO?", "mid_gold", 1400, 260, A(b, "quem chega"), rot=2, anim="type", cps=24), tg("PASTORES", "huge_gold", 1400, 500, A(b, "Pastores"), anim="slam", sc=.6),
    icon("sheep", 1400, 760, A(b, "rebanho"), s=.6, col=CREAM), tg("Bassano, séc. XVI (Met)", "cap", 620, 1000, A(b, "E quem chega"))],
    cam=(1.0, 1.12, 800, CY, -40, 0), trans="cut")
add(A(b, "Pastores não tinham"), "paper", [stamp("SEM PRESTÍGIO", 560, 300, A(b, "não tinham prestígio") - .2, color=RED, rot=-6, size=110),
    tg("VIVIAM FORA", "beb_dark", 560, 560, A(b, "Viviam fora"), rot=-3, anim="slam"), tg("SUJOS", "beb_dark", 560, 740, A(b, "sujos"), rot=2, anim="slam"),
    tg("DESCONFIANÇA", "beb_red", 1400, 640, A(b, "desconfiava"), rot=-2, anim="slam"), pnl("loc_shepfield.jpg", 1400, 330, 640, 420, A(b, "Pastores não") + .2, "sepia", seed=54, rot=3)],
    cam=(1.0, 1.1, CX, CY, 60, 0), trans="whip")
add(A(b, "Mas Belém era terra"), "sand", [pnl("loc_shepfield.jpg", 620, 560, 980, 760, A(b, "terra de pastores") - .3, "sepia", seed=55, anim="slide_l", rot=-2),
    tg("TERRA DE PASTORES", "big_brick", 1420, 320, A(b, "terra de pastores"), rot=2, anim="slam", sc=.8), icon("crown", 1420, 600, A(b, "o próprio Davi"), s=.6, col=GOLDB),
    mk("Davi também foi um", 1420, 820, A(b, "o próprio Davi") + .3, size=70), tg("Campo dos Pastores, Belém (LoC)", "cap", 620, 1000, A(b, "terra de pastores"))],
    cam=(1.0, 1.12, 800, CY, 0, 0), trans="cut")
add(A(b, "No relato de Lucas"), "black", [pnl("loc_frank.jpg", 480, 540, 700, 800, A(b, "No relato") - .2, "sepia", seed=56, anim="none"), xmark(480, 540, A(b, "não vai para o palácio") + .3, s=200),
    tg("PALÁCIO", "beb_red", 480, 960, A(b, "palácio"), anim="slam"), pnl("loc_shepfield.jpg", 1440, 540, 700, 800, A(b, "Vai para o campo") - .3, "color", seed=57, anim="slide_r"),
    tg("CAMPO", "beb_gold", 1440, 960, A(b, "Vai para o campo"), anim="slam"), tg("A PRIMEIRA NOTÍCIA", "mid_gold", CX, 140, A(b, "primeira notícia"), anim="slam")],
    cam=(1.0, 1.08, CX, CY, 0, 0), trans="punch")

# ---------------- b10 · os magos do Oriente ----------------
b = "b10"
add(A(b) - .3, "lapis_d", [pnl("met_437611.jpg", 640, 560, 1060, 760, A(b) - .1, "color", seed=61, anim="slide_l", rot=-2),
    tg("9", "huge_gold", 1500, 230, A(b), rot=4, anim="slam", sc=.8), tg("OS MAGOS", "huge_gold", 1450, 500, A(b, "os magos"), anim="slam", sc=.65),
    tg("A Viagem dos Magos, Sassetta, c. 1435 (Met)", "cap", 640, 1000, A(b))], cam=(1.0, 1.12, 800, CY, -40, 0), trans="whip", back=("met_437611.jpg", "ht", .14, None))
add(A(b, "Eles vêm do Oriente"), "black", [icon("star", CX, 300, A(b, "estrela") - .3, s=.9, col=GOLDB, anim="grow"), tg("DO ORIENTE", "big_gold", CX, 640, A(b, "do Oriente"), rot=-2, anim="slam"),
    tg("seguindo uma estrela", "type_dark", CX, 820, A(b, "seguindo uma estrela"))], cam=(1.0, 1.16, CX, 400, 0, 0), trans="cut")
add(A(b, "Magos não eram reis"), "paper", [icon("crown", 520, 440, A(b, "Magos não eram") - .2, s=1.0, col=GOLDB), xmark(520, 440, A(b, "não eram reis") + .2, s=150),
    tg("NÃO ERAM REIS", "big_brick", 520, 760, A(b, "não eram reis"), rot=-3, anim="slam"), tg("MAGOI", "huge_light", 1380, 330, A(b, "vem dos persas") - .2, rot=3, anim="slam", sc=.7),
    tg("sacerdotes persas que\nobservavam o céu", "type", 1380, 600, A(b, "sacerdotes e estudiosos")), icon("star", 1700, 820, A(b, "observavam o céu"), s=.35, col=GOLDB)],
    cam=(1.0, 1.1, CX, CY, 0, 0), trans="whip")
add(A(b, "E repara no mapa"), mapv="world", z=(1.0, 1.25), focus=(44.0, 31.0), items=[pin("Jerusalém", A(b, "E repara") - .2, label="Jerusalém", dy=-150),
    pin("Babilônia", A(b, "Mesopotâmia"), label="Babilônia", dy=-150, col=BRICK), pin("Ur", A(b, "de Ur"), label="Ur", dy=110, col=BRICK),
    geo_text("PÉRSIA", 55.0, 35.0, A(b, "Pérsia"), size=80, rot=-6), arrow([GEO["Pérsia"], (47.0, 33.5), GEO["Babilônia"], (40.0, 33.5), GEO["Jerusalém"]], A(b, "a Mesopotâmia") + .3, d=1.6, geo=True, color=GOLDB, w=10),
    mk("episódios anteriores!", 900, 900, A(b, "episódios anteriores"), size=64)], trans="punch")
add(A(b, "Os magos trazem"), "lapis_d", [icon("gift", 380, 460, A(b, "ouro") - .1, s=.8, col=GOLDB, anim="slam"), tg("OURO", "beb_gold", 380, 760, A(b, "ouro"), anim="slam"),
    spr("incense", CX, 450, A(b, "incenso"), anim="slam", rot=-3, mw=260, mh=380), tg("INCENSO", "beb_light", CX, 760, A(b, "incenso"), anim="slam"),
    icon("gift", 1540, 460, A(b, "mirra") - .1, s=.8, col=(150, 90, 60), anim="slam"), tg("MIRRA", "beb_red", 1540, 760, A(b, "mirra"), anim="slam"),
    tg("queimador de incenso, sul da Arábia (Met)", "cap", CX, 1000, A(b, "incenso"))], cam=(1.0, 1.08, CX, CY, 0, 0), trans="cut")
add(A(b, "Incenso e mirra eram"), mapv="world", z=(1.15, 1.5), focus=(40.0, 24.0), items=[pin("Saba", A(b, "sul da Arábia") - .2, label="sul da Arábia", dy=110, col=BRICK),
    arrow([GEO["Saba"], (42.0, 20.0), (39.5, 24.5), (38.5, 28.0), (36.0, 30.5), GEO["Jerusalém"]], A(b, "rotas de caravanas") - .3, d=1.4, geo=True, color=GOLDB, w=10),
    tg("ROTA DO INCENSO", "beb_dark", 500, 220, A(b, "rotas de caravanas"), rot=-3, anim="slam"), tg("PRESENTES DE REI", "mid_gold", 500, 400, A(b, "presentes de rei"), rot=2, anim="slam")], trans="whip")
add(A(b, "E Mateus nunca"), "paper", [counter(0, 3, "{} MAGOS?", "huge_light", 560, 330, A(b, "eram três") - .3, d=.5, sc=.75), xmark(900, 330, A(b, "eram três") + .4, s=110),
    tg("Mateus nunca diz", "type", 560, 560, A(b, "nunca diz")), arrow([(980, 600), (1200, 600)], A(b, "três presentes") - .3, color=INK, w=10),
    icon("gift", 1300, 600, A(b, "três presentes"), s=.35, col=GOLDB), icon("gift", 1450, 600, A(b, "três presentes") + .15, s=.35, col=(200, 190, 170)), icon("gift", 1600, 600, A(b, "três presentes") + .3, s=.35, col=(150, 90, 60)),
    pnl("met_436104.jpg", 1450, 300, 600, 380, A(b, "E Mateus") + .2, "sepia", seed=62, rot=3, crop=(.0, .45, 1, .8))], cam=(1.0, 1.1, CX, CY, 0, 0), trans="punch")
add(A(b, "E os nomes"), "lapis_d", [tg("GASPAR", "big_gold", 480, 300, A(b, "Gaspar"), rot=-3, anim="slam"), tg("MELQUIOR", "big_gold", CX, 500, A(b, "Melquior"), rot=2, anim="slam"),
    tg("BALTASAR", "big_gold", 1440, 300, A(b, "Baltasar"), rot=-2, anim="slam"), stamp("SÉCULOS DEPOIS", CX, 800, A(b, "muitos séculos") - .1, color=CREAM, rot=-5, size=110)],
    cam=(1.12, 1.0, CX, CY, 0, 0), trans="whip", back=("met_459133.jpg", "ht", .14, None))

# ---------------- b11 · Herodes reage, fuga para o Egito ----------------
b = "b11"
add(A(b) - .3, "black", [tg("10", "huge_gold", 280, 280, A(b), rot=-4, anim="slam", sc=.8),
    tg("“ONDE ESTÁ O REI DOS JUDEUS\nQUE ACABOU DE NASCER?”", "quote", 1100, 460, A(b, "perguntando pelo rei") - .3, anim="type", cps=32, rot=-1, sc=1.1),
    spr("herod", 1700, 800, A(b, "Herodes se assusta"), anim="slam", rot=5, mw=150, mh=420), tg("HERODES SE ASSUSTA", "beb_red", 1000, 860, A(b, "se assusta"), rot=-2, anim="slam")],
    cam=(1.0, 1.12, 1000, 500, 0, 0), trans="whip", back=("met_466649.jpg", "ht", .12, None))
add(A(b, "Para um rei"), "terra", [icon("crown", 500, 460, A(b, "Para um rei") - .2, s=1.1, col=GOLDB, anim="grow"), tg("MATOU OS PRÓPRIOS FILHOS", "big_dark", 1250, 330, A(b, "matou os próprios"), rot=-2, anim="slam", sc=.8),
    stamp("AMEAÇA", 1250, 650, A(b, "uma ameaça") - .2, color=CREAM, rot=6, size=160)], cam=(1.0, 1.12, CX, CY, 0, 0), trans="punch")
add(A(b, "Mateus conta que Herodes"), "black", [pnl("met_428976.jpg", 640, 540, 820, 900, A(b, "Mateus conta") - .2, "sepia", seed=71, anim="slide_l", rot=-2, crop=(.0, .0, 1, .9)),
    tg("OS MENINOS DE BELÉM", "big_gold", 1400, 340, A(b, "meninos de Belém"), rot=2, anim="slam", sc=.8), counter(0, 2, "menos de {} anos", "type_dark", 1400, 560, A(b, "menos de dois") - .2, d=.4),
    tg("Altdorfer, 1511 (Met)", "cap", 640, 1010, A(b, "Mateus conta"))], cam=(1.0, 1.1, 800, CY, 0, 0), trans="cut")
add(A(b, "Nenhuma outra fonte"), "paper", [icon("scroll", 520, 460, A(b, "Nenhuma outra") - .2, s=1.0, col=(200, 170, 120)), xmark(520, 460, A(b, "desse massacre"), s=140),
    tg("NENHUMA OUTRA FONTE", "big_brick", 1350, 300, A(b, "Nenhuma outra fonte"), rot=-2, anim="slam", sc=.85), tg("nem Josefo", "type", 1350, 500, A(b, "nem Josefo")),
    mk("que registra muitas crueldades", 1350, 700, A(b, "muitas crueldades"), size=60)], cam=(1.0, 1.1, CX, CY, 40, 0), trans="whip")
add(A(b, "Mas Belém era pequena"), mapv="beth", z=(1.2, 1.6), focus=GEO["Belém"], items=[pin("Belém", A(b, "Belém era pequena") - .2, label="Belém", dy=-150), pin("Jerusalém", A(b, "Belém era pequena"), label="Jerusalém", dy=110, col=BLUE), geo_text("DESERTO DA JUDEIA", 35.33, 31.66, A(b, "Belém era pequena") + .3, size=48, rot=-6, col=(150, 120, 90)),
    counter(0, 20, "~10 a {} meninos", "big_dark", 450, 230, A(b, "dez ou vinte") - .2, d=.7, rot=-2), mk("estimativa de estudiosos", 450, 400, A(b, "estimam"), size=56)], trans="punch")
add(A(b, "algo que talvez"), "lapis_d", [tg("TALVEZ NÃO CHAMASSE\nA ATENÇÃO DOS CRONISTAS", "big_gold", CX, 330, A(b, "não chamasse") - .5, rot=-1, anim="type", cps=30, sc=.8),
    check(CX - 400, 720, A(b, "E combina")), tg("COMBINA COM O CARÁTER\nDE HERODES", "mid_red", CX + 80, 720, A(b, "caráter de Herodes") - .3, rot=1, anim="slam")],
    cam=(1.08, 1.0, CX, CY, 0, 0), trans="cut")
add(A(b, "Segundo Mateus, José foge"), "paper", [pnl("met_437849.jpg", 620, 540, 860, 860, A(b, "José foge") - .2, "color", seed=72, anim="slide_l", rot=-2),
    tg("FUGA PARA\nO EGITO", "huge_light", 1400, 380, A(b, "para o Egito") - .3, rot=2, anim="slam", sc=.6), tg("Cosmè Tura, déc. 1470 (Met)", "cap", 620, 1000, A(b, "José foge"))],
    cam=(1.0, 1.12, 800, CY, -40, 0), trans="whip", back=("met_437849.jpg", "ht", .14, None))
add(A(b, "fora do alcance"), mapv="egito", z=(1.0, 1.2), focus=(32.5, 31.2), items=[pin("Belém", A(b, "fora do alcance") - .3, label="Belém", dy=-150),
    river(A(b, "fora do alcance"), d=.8, names=("Nile",)), arrow([GEO["Belém"], (34.5, 31.3), (32.8, 31.0), (31.0, 31.1), GEO["Alexandria"]], A(b, "fora do alcance") + .2, d=1.6, geo=True, color=RED, w=10),
    pin("Alexandria", A(b, "Alexandria"), label="Alexandria", dy=-150, col=BLUE), tg("GRANDE COMUNIDADE JUDAICA", "beb_dark", CX, 900, A(b, "comunidade judaica") - .3, rot=-2, anim="slam", sc=.85)], trans="cut")

# ---------------- b12 · Jesus de Nazaré e o próximo episódio ----------------
b = "b12"
add(A(b) - .3, "black", [counter(0, 4, "{} a.C.", "huge_gold", CX, 300, A(b, "Herodes morre") - .1, d=.5, sc=.8), stamp("MORRE HERODES", CX, 600, A(b, "Herodes morre") + .4, color=RED, rot=-5, size=130),
    tg("o reino é dividido entre três filhos", "type_dark", CX, 860, A(b, "dividido"))], cam=(1.0, 1.12, CX, 450, 0, 0), trans="whip", back=("loc_frank.jpg", "ht", .12, None))
add(A(b, "Arquelau fica"), mapv="judeia", z=(1.0, 1.1), focus=(35.4, 32.2), items=[geo_text("ARQUELAU", 35.05, 31.7, A(b, "Arquelau fica"), size=70, rot=-4, col=BRICK),
    geo_text("JUDEIA", 35.05, 31.45, A(b, "com a Judeia"), size=50, rot=-4), geo_text("ANTIPAS", 35.35, 32.85, A(b, "Antipas"), size=70, rot=-4, col=BLUE),
    geo_text("GALILEIA", 35.35, 32.62, A(b, "com a Galileia"), size=50, rot=-4), geo_text("FILIPE", 36.75, 32.75, A(b, "Filipe"), size=70, rot=-4, col=(60, 120, 70)),
    geo_text("NORDESTE", 36.75, 32.52, A(b, "o nordeste"), size=50, rot=-4)], trans="cut")
add(A(b, "Mateus diz que José"), "paper", [pnl("met_339759.jpg", 620, 540, 860, 880, A(b, "Mateus diz") - .2, "sepia", seed=81, anim="slide_l", rot=-2),
    tg("MEDO DE ARQUELAU", "big_brick", 1400, 320, A(b, "medo de Arquelau"), rot=2, anim="slam", sc=.85), arrow([(1400, 450), (1400, 620)], A(b, "foi morar"), color=INK, w=12),
    tg("NAZARÉ", "huge_light", 1400, 760, A(b, "em Nazaré"), rot=-2, anim="slam", sc=.6), tg("O Sonho de São José, séc. XVIII (Met)", "cap", 620, 1010, A(b, "Mateus diz"))],
    cam=(1.0, 1.12, 800, CY, 0, 0), trans="whip")
add(A(b, "Foi por isso"), "lapis_d", [pnl("loc_naz1.jpg", 620, 560, 920, 700, A(b, "Foi por isso") - .2, "sepia", seed=82, anim="slide_u", rot=2),
    tg("JESUS DE NAZARÉ", "big_gold", 1400, 360, A(b, "Jesus de Nazaré"), rot=-2, anim="slam", sc=.85), tg("E NÃO DE BELÉM", "beb_light", 1400, 600, A(b, "e não de Belém"), rot=3, anim="slam")],
    cam=(1.0, 1.1, 800, CY, 0, 0), trans="punch")
add(A(b, "Pouco depois, Roma"), "paper", [spr("coin", 500, 520, A(b, "Pouco depois") - .1, anim="slam", rot=-8, mw=320, mh=290), counter(0, 6, "{} d.C.", "big_dark", 1350, 300, A(b, "tirou Arquelau") - .3, d=.5),
    tg("ROMA ASSUME A JUDEIA", "big_brick", 1350, 560, A(b, "governar a Judeia") - .4, rot=-2, anim="slam", sc=.85)], cam=(1.0, 1.1, CX, CY, 0, 0), trans="cut", back=("met_248037.jpg", "ht", .12, None))
add(A(b, "Então, onde Jesus"), mapv="beth", z=(1.0, 1.4), focus=GEO["Belém"], items=[pin("Belém", A(b, "Então, onde") - .1, label="Belém", dy=-150), pin("Jerusalém", A(b, "Então, onde") + .2, label="Jerusalém", dy=110, col=BLUE), geo_text("DESERTO DA JUDEIA", 35.33, 31.62, A(b, "Num vilarejo") , size=48, rot=-6, col=(150, 120, 90)),
    pin("Herodium", A(b, "à sombra de um palácio") - .3, label="palácio de Herodes", dy=110, col=BRICK), tg("ONDE JESUS NASCEU?", "big_dark", CX, 150, A(b, "onde Jesus nasceu"), rot=-1, anim="slam")], trans="whip")
add(A(b, "num mundo dominado"), "black", [pnl("loc_herodium_belfry.jpg", 520, 540, 680, 860, A(b, "num mundo") - .2, "sepia", seed=83, anim="slide_l"),
    tg("UM REI DE VERDADE", "big_gold", 1350, 300, A(b, "um rei de verdade"), rot=-2, anim="slam", sc=.85), tg("COM MEDO DE", "type_dark", 1350, 500, A(b, "com medo de um")),
    icon("baby", 1350, 680, A(b, "um bebê") - .1, s=.8, col=CREAM, anim="grow"), icon("star", 1600, 650, A(b, "um bebê") + .2, s=.3, col=GOLDB)],
    cam=(1.0, 1.12, 1000, CY, 0, 0), trans="punch")
add(A(b, "No próximo episódio"), "lapis_d", [tg("PRÓXIMO EPISÓDIO", "mid_gold", CX, 160, A(b, "próximo"), anim="slam"), tg("O OUTRO JOSÉ", "huge_gold", CX, 380, A(b, "outro José"), anim="type", cps=18, sc=.8),
    tg("que também foi parar no Egito", "cin_light", CX, 600, A(b, "parar no Egito"), sc=.8, anim="slam"), mk("da prisão ao governo do Egito · 30/12", CX, 820, A(b, "saiu da prisão"), size=64, color=GOLDB)],
    cam=(1.0, 1.1, CX, 460, 0, 0), trans="whip")
add(A(b, "Se inscreve"), "paper", [logo(CX, 300, A(b, "Se inscreve")), tg("BÍBLIA EM MAPAS", "big_dark", CX, 560, A(b, "Se inscreve", off=.2), anim="slam"),
    tg("INSCREVA-SE", "mid_red", CX, 720, A(b, "Se inscreve", off=.6), rot=1.5, anim="slam"), tg("FELIZ NATAL!", "huge_gold", CX, 900, A(b, "Feliz Natal") - .2, anim="slam", sc=.6),
    icon("star", 1600, 260, A(b, "Feliz Natal"), s=.4, col=GOLDB)], trans="punch")

E.finalize()
if __name__ == "__main__": run_cli(E, "ep10")
