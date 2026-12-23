# Case #004 · Red Lobster · vídeo longo (1920x1080)
# Estrutura própria: começa no fim (portas trancadas em 2024) e segue o dinheiro para trás; capítulos como itens de uma conta de restaurante
# que vai sendo somada até "THE BILL". Cenas mais longas e menos texto batido que nos casos 1-3.
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../motor"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bae import *
import icons_rl  # noqa: F401

HERE = os.path.dirname(os.path.abspath(__file__))
BL = json.load(open(HERE + "/blocks.json")); TITLES = json.load(open(HERE + "/titles.json"))
ORDER = ["h0", "c1", "c2", "c3", "c4", "c5", "c6", "end"]
GAPS = {"c1": 4.6, **{c: 3.0 for c in ORDER[2:]}}
TL = Timeline(BL, HERE + "/audio", ORDER, gaps=GAPS, tail=6.0); A = TL.A
TICK = [("RED LOBSTER", "CH. 11 · 2024", False), ("RESTAURANTS", "706 → ~550", False), ("ENDLESS SHRIMP", "$20", True), ("RENT", "+2% / YEAR", False),
        ("THAI UNION", "EXITED 2024", False), ("FORTRESS", "NEW OWNER", True), ("CHEDDAR BAY", "STILL HERE", True)]
E = Engine(case="CASE #004 · RED LOBSTER", ticker=TICK); add = E.add
CX = 960
LINE_ITEMS = {"c1": ("THE PATIENT", "1968"), "c2": ("THE WARNING", "2003"), "c3": ("THE LEASES", "2014"), "c4": ("THE OWNER", "2016"),
              "c5": ("THE SHRIMP", "2023"), "c6": ("THE BILL", "2024")}
def wrap(s, n=16):
    if len(s) <= n: return s
    w = s.split(); k = min(range(1, len(w)), key=lambda i: abs(len(" ".join(w[:i])) - len(s) / 2)); return " ".join(w[:k]) + "\n" + " ".join(w[k:])
def H(n, extra=""): return f"CASE #004 · RED LOBSTER · ITEM {n}" + (f" · {extra}" if extra else "")
def chapter(b, n):
    """capítulo = uma linha nova na conta"""
    t = TL.START[b] - GAPS[b] + .1
    rows = "\n".join(f"{i}. {LINE_ITEMS[k][0]:<16}{LINE_ITEMS[k][1]}" for i, k in enumerate(ORDER[1:n + 1], 1))
    add(t, [Card("GUEST CHECK · TABLE 004", rows, t + .05, 620, 540, w=760, h=560, rot=-2, cps=90),
            Text(f"ITEM {n}", t + .3, 1440, 360, PB, 44, GOLD, "fade"), Text(wrap(TITLES[b]), t + .5, 1440, 500, DM, 72, PAPER, "fade", align="center"),
            Line([(1180, 640), (1700, 640)], t + .8, d=.8, color=RED, w=5, dot=False)], bg="grid", cam=(1.0, 1.04), trans="fade" if n % 2 else "whip")

# ================= COLD OPEN =================
b = "h0"
add(0, [Text("MAY 2024", .2, CX, 240, PB, 54, GOLD, "type"), Pic("locked", A(b, "found the doors locked."), CX, 600, .95, "fade"),
        Text("no sign · no goodbye", A(b, "There was no sign"), CX, 960 - 40, PM, 40, GREY, "type")], bg="black", cam=(1.0, 1.1))
add(A(b, "Inside, the tables,"), [Pic("tag", A(b, "listed at an online auction"), 560, 520, 1.0, "pop", rot=-8), Text("ONLINE AUCTION", A(b, "listed at an online auction"), 1340, 420, AB, 80, PAPER, "fade"),
        Text("tables · fryers · lobster tanks", A(b, "the tables, the fryers"), 1340, 540, PM, 40, GREY, "type"), Text("\u201cwinner takes all\u201d", A(b, "winner takes all."), 1340, 660, DM, 64, GOLD, "fade")],
    bg="grid", trans="fade", cam=(1.0, 1.05))
add(A(b, "Within days,"), [Dots(100, A(b, "close to a hundred locations"), 160, 330, 20, r=14, step=40, color=PAPER, d=1.6, hi=100, hicol=RED),
        Text("~100 LOCATIONS\nWENT DARK", A(b, "had gone dark."), 1440, 420, AB, 64, RED, "fade", align="center"), Text("6 DAYS LATER:", A(b, "Six days later,"), 1420, 600, PB, 44, GOLD, "type"),
        Stamp("BANKRUPT", A(b, "filed for bankruptcy."), 1420, 740, 90, RED, -8)], bg="black", trans="cut", cam=(1.0, 1.04))
add(A(b, "The internet decided"), [Pic("plate", A(b, "Endless Shrimp,"), CX, 560, 1.3, "slide_u"), Text("THE INTERNET'S VERDICT", A(b, "The internet decided"), CX, 220, PB, 46, GOLD, "type"),
        Text("ENDLESS SHRIMP", A(b, "Endless Shrimp,"), CX, 860, AB, 100, PAPER, "pop"), Text("$20 · all you can eat", A(b, "a twenty-dollar,"), CX, 960, PM, 40, GREY, "type")],
    bg="grid", trans="whip", cam=(1.0, 1.06))
add(A(b, "It is a perfect story,"), [Text("A PERFECT STORY.", A(b, "It is a perfect story,"), CX, 380, DM, 100, PAPER, "fade"), Stamp("MOSTLY WRONG", A(b, "it is mostly wrong."), CX, 620, 110, RED, -6)],
    bg="black", trans="cut", cam=(1.0, 1.08))
add(A(b, "The shrimp deal lost"), [Text("THE SHRIMP", A(b, "The shrimp deal lost"), 520, 300, PB, 50, GOLD, "type"), Counter(0, 11, "-${}M", A(b, "about eleven million dollars"), 520, 470, d=1.0, size=150, color=PAPER),
        Text("in one quarter", A(b, "in a quarter."), 520, 600, PM, 40, GREY, "fade"),
        Text("THE RENT", A(b, "In the year before the bankruptcy,"), 1400, 300, PB, 50, GOLD, "type"), Counter(0, 190, "${}M+", A(b, "more than one hundred and ninety million"), 1400, 470, d=1.6, size=150, color=RED),
        Text("in a single year", A(b, "dollars in rent,"), 1400, 600, PM, 40, GREY, "fade"), Text("on buildings it used to own", A(b, "the company used to own."), CX, 820, DM, 64, PAPER, "fade")],
    bg="grid", trans="whip", cam=(1.0, 1.03), header="WHAT THE NUMBERS SAY")
add(A(b, "So this is not really"), [Text("THIS IS A STORY ABOUT:", A(b, "It is a story about"), CX, 220, PB, 46, GOLD, "type"),
        Pic("house", A(b, "a deal signed ten years earlier,"), 400, 560, .8, "pop"), Text("a deal\n10 years earlier", A(b, "a deal signed ten years earlier,"), 400, 820, DM, 50, PAPER, "fade", align="center"),
        Pic("can", A(b, "an owner who sat"), CX, 560, .9, "pop"), Text("an owner on\nboth sides", A(b, "an owner who sat"), CX, 820, DM, 50, PAPER, "fade", align="center"),
        Pic("crab", A(b, "a warning the company"), 1520, 560, .7, "pop"), Text("a warning\nreceived once", A(b, "a warning the company"), 1520, 820, DM, 50, PAPER, "fade", align="center")],
    bg="grid", trans="cut", cam=(1.0, 1.03))
add(A(b, "Let's follow the money backwards."), [Text("FOLLOW THE MONEY", A(b, "Let's follow the money backwards."), CX, 460, AB, 110, PAPER, "fade"),
        Line([(1500, 620), (420, 620)], A(b, "Let's follow the money backwards.") + .3, d=1.4, color=GOLD, w=8), Text("2024 → 1968", A(b, "backwards.") + .4, CX, 720, PB, 50, GOLD, "type")],
    bg="black", trans="flash", cam=(1.0, 1.06))
t = TL.START["c1"] - GAPS["c1"] + .1
add(t, [Pic("lobster", t + .1, CX, 300, .55, "pop"), Text("BOARDROOM AUTOPSY", t + .3, CX, 640, AB, 110, PAPER, "slam"), Text("CASE #004 · RED LOBSTER", t + .9, CX, 780, PB, 54, GOLD, "type", cps=34),
        Stamp("CASE OPEN", t + 2.4, 1560, 920, 60, RED, -8)], bg="grid", trans="glitch", cam=(1.0, 1.06))

# ================= ITEM 1 · THE PATIENT =================
b = "c1"; chapter(b, 1)
add(A(b, "In 1968,"), [Text("1968", A(b, "In 1968,"), 520, 300, AB, 190, GOLD, "pop"), Text("Bill Darden", A(b, "Bill Darden"), 520, 470, DM, 70, PAPER, "fade"),
        Text("LAKELAND, FLORIDA", A(b, "Lakeland, Florida."), 520, 580, PB, 44, GREY, "type"), Pic("restaurant", A(b, "opened the first Red Lobster"), 1380, 560, 1.0, "slide_r")],
    bg="grid", trans="fade", cam=(1.0, 1.05), header=H(1, "THE PATIENT"))
add(A(b, "Lakeland is not on the coast,"), [Text("NOT ON THE COAST", A(b, "Lakeland is not on the coast,"), CX, 240, AB, 80, PAPER, "fade"),
        Line([(300, 700), (700, 640), (1100, 700), (1500, 640)], A(b, "Lakeland is not on the coast,") + .2, d=1.4, color=(70, 110, 160), w=10, dot=False),
        Text("seafood for families far from the ocean", A(b, "ordinary families who lived far"), CX, 460, DM, 64, GOLD, "fade"),
        Text("casual · affordable · not a special occasion", A(b, "served in a casual dining room,"), CX, 560, PM, 38, GREY, "type", cps=45)], bg="black", trans="cut", cam=(1.0, 1.06))
add(A(b, "The bet worked fast enough"), [Text("1970", A(b, "In 1970,"), 520, 320, AB, 190, GOLD, "pop"), Text("GENERAL MILLS BUYS IN", A(b, "General Mills, the cereal company,"), 520, 500, AB, 54, PAPER, "fade"),
        Text("2 years after opening", A(b, "just two years after"), 520, 600, PM, 40, GREY, "type"),
        *[Pic("restaurant", A(b, "push Red Lobster across the country.") + i * .3, 1100 + (i % 3) * 260, 380 + (i // 3) * 260, .35, "pop") for i in range(6)]],
    bg="grid", trans="whip", cam=(1.0, 1.04), header="ACROSS AMERICA")
add(A(b, "For a whole generation"), [Pic("lobster", A(b, "the first place they ever tasted lobster,"), 420, 560, .9, "pop"), Text("THE FIRST LOBSTER", A(b, "the first place they ever tasted lobster,"), 1300, 300, AB, 70, PAPER, "fade"),
        Text("birthdays · graduations · anniversaries", A(b, "Birthdays, graduations"), 1300, 440, PM, 38, GOLD, "type", cps=45),
        Text("a little fancy,\nwithout spending too much", A(b, "wanted to feel a little fancy"), 1300, 640, DM, 64, PAPER, "fade", align="center")], bg="paper", trans="fade", cam=(1.0, 1.05))
add(A(b, "In 1995,"), [Text("1995", A(b, "In 1995,"), CX, 220, AB, 130, GOLD, "pop"), Text("DARDEN RESTAURANTS", A(b, "Darden Restaurants."), CX, 380, AB, 90, PAPER, "fade"),
        Text("a new public company named after the founder", A(b, "a separate public company"), CX, 490, PM, 38, GREY, "type", cps=45),
        Text("RED LOBSTER", A(b, "Red Lobster was its flagship,"), 620, 680, AB, 70, RED, "pop"), Text("+", A(b, "sitting right next to"), CX, 680, AB, 70, PAPER, "fade"), Text("OLIVE GARDEN", A(b, "Olive Garden."), 1300, 680, AB, 70, GREEN, "pop")],
    bg="grid", trans="cut", cam=(1.0, 1.04), header="THE FLAGSHIP")
add(A(b, "By the spring of 2014,"), [Counter(0, 706, "{}", A(b, "seven hundred and six"), CX, 420, d=1.8, size=260, color=PAPER), Text("RED LOBSTER RESTAURANTS · US & CANADA", A(b, "Red Lobster restaurants in the United States"), CX, 640, PB, 44, GOLD, "type"),
        Text("May 2014 · Darden annual report", A(b, "according to Darden's own annual report,"), CX, 740, PM, 34, DIM, "fade")], bg="black", trans="whip", cam=(1.0, 1.05), header="THE PEAK")
add(A(b, "Somewhere along the way,"), [Text("ITS MOST FAMOUS PRODUCT", A(b, "its most famous product,"), CX, 220, AB, 70, PAPER, "fade"), Text("wasn't seafood", A(b, "it was not seafood at all."), CX, 320, DM, 60, GREY, "fade"),
        Pic("biscuit", A(b, "It was a warm, garlicky, cheesy biscuit."), CX, 600, 1.4, "pop"), Text("CHEDDAR BAY BISCUIT", A(b, "The Cheddar Bay Biscuit"), CX, 880, AB, 70, GOLD, "fade")],
    bg="grid", trans="fade", cam=(1.0, 1.07))
add(A(b, "people started buying the mix"), [Pic("biscuit", A(b, "people started buying the mix"), 520, 560, 1.0, "pop"), Text("sold as a mix\nin grocery stores", A(b, "in grocery stores"), 1340, 460, DM, 70, PAPER, "fade", align="center"),
        Text("KEEP IT IN MIND", A(b, "Keep that biscuit in mind,"), 1340, 700, AB, 64, GOLD, "fade")], bg="paper", trans="cut", cam=(1.0, 1.05))

# ================= ITEM 2 · THE WARNING =================
b = "c2"; chapter(b, 2)
add(A(b, "Here is a part"), [Text("THE PART PEOPLE FORGOT", A(b, "Here is a part"), CX, 380, AB, 90, PAPER, "fade"), Text("\u201cendless\u201d had burned them before", A(b, "burned by the word endless"), CX, 540, DM, 70, GOLD, "fade")],
    bg="black", trans="cut", cam=(1.0, 1.08), header=H(2, "THE WARNING"))
add(A(b, "In 2003,"), [Text("2003", A(b, "In 2003,"), 520, 300, AB, 190, GOLD, "pop"), Text("ALL-YOU-CAN-EAT", A(b, "all-you-can-eat snow crab"), 520, 470, AB, 60, PAPER, "fade"), Text("SNOW CRAB", A(b, "all-you-can-eat snow crab"), 520, 550, AB, 60, RED, "fade"),
        Counter(0, 23, "~${}", A(b, "about twenty-three dollars."), 520, 700, d=1.0, size=110, color=PAPER), Pic("crab", A(b, "snow crab promotion"), 1380, 540, 1.1, "slide_r")],
    bg="grid", trans="whip", cam=(1.0, 1.04), header="THE FIRST ENDLESS DEAL")
add(A(b, "On paper, it looked"), [Text("THE PLAN", A(b, "On paper, it looked"), CX, 200, PB, 50, GOLD, "type"),
        Pic("crab", A(b, "You bring people in the door with crab,"), 380, 520, .6, "pop"), Line([(560, 520), (760, 520)], A(b, "and then you sell them") - .2, d=.5, color=GREEN, w=6),
        Text("DRINKS", A(b, "drinks,"), 1000, 420, AB, 64, GREEN, "pop"), Text("SIDES", A(b, "sides and dessert."), 1260, 520, AB, 64, GREEN, "pop"), Text("DESSERT", A(b, "dessert."), 1540, 620, AB, 64, GREEN, "pop")],
    bg="grid", trans="cut", cam=(1.0, 1.03))
add(A(b, "The problem was the crab itself."), [Text("THE PROBLEM", A(b, "The problem was the crab itself."), CX, 220, AB, 80, RED, "fade"), Pic("crab", A(b, "Snow crab is expensive,"), 560, 560, .8, "pop"),
        Text("expensive", A(b, "Snow crab is expensive,"), 1360, 420, DM, 70, PAPER, "fade"), Text("not there for the sides", A(b, "were not there for the sides."), 1360, 540, DM, 60, GREY, "fade"),
        Text("MORE. AND MORE.", A(b, "they kept asking for more."), 1360, 700, AB, 70, RED, "pop")], bg="black", trans="whip", cam=(1.0, 1.05))
add(A(b, "The company tried raising"), [Text("PRICE UP", A(b, "The company tried raising the price,"), 520, 360, AB, 90, GOLD, "pop"), Text("didn't help", A(b, "it did not help."), 520, 480, DM, 60, GREY, "fade"),
        Counter(0, 7, "~{} WEEKS", A(b, "After roughly seven weeks,"), 1400, 360, d=1.0, size=110, color=PAPER), Text("then pulled", A(b, "the promotion was pulled,"), 1400, 480, DM, 60, GREY, "fade"),
        Counter(0, 3.3, "-${}M", A(b, "about three point three million dollars."), CX, 720, d=1.2, size=170, color=RED, dec=1)], bg="red", trans="cut", cam=(1.0, 1.04), header="THE DAMAGE")
add(A(b, "The president of Red Lobster"), [Text("EDNA MORRIS", A(b, "Edna Morris,"), CX, 360, AB, 110, PAPER, "fade"), Text("president of Red Lobster", A(b, "The president of Red Lobster"), CX, 480, PM, 40, GREY, "type"),
        Text("asked to step aside soon after", A(b, "was asked to step aside"), CX, 620, DM, 64, GOLD, "fade")], bg="grid", trans="fade", cam=(1.0, 1.05))
add(A(b, "One executive summed up"), [Text("\u201cIt wasn't the second helping,\nit was the third that hurt.\u201d", A(b, "it wasn't the second helping,"), CX, 480, DM, 90, PAPER, "fade", align="center"),
        Text("A RESTAURANT INDUSTRY CLASSIC", A(b, "became famous in the restaurant business:"), CX, 760, PB, 40, GOLD, "type")], bg="black", trans="cut", cam=(1.0, 1.08))
add(A(b, "So by 2003,"), [Card("LESSON ON FILE · 2003", "UNLIMITED + EXPENSIVE PROTEIN\n+ FIXED PRICE\n= LOSSES\n\nStatus: known since 2003", A(b, "So by 2003,"), 700, 520, w=900, h=480, rot=-2,
        stampt=A(b, "It had the receipt."), stamp_txt="RECEIPT KEPT"), Text("20 YEARS LATER:", A(b, "Twenty years later,"), 1540, 420, PB, 44, GOLD, "type"),
        Text("the same\nexperiment", A(b, "almost the same experiment again."), 1540, 560, DM, 70, PAPER, "fade", align="center")], bg="grid", trans="whip", cam=(1.0, 1.03))
add(A(b, "But before we get to the shrimp,"), [Pic("house", A(b, "we have to talk about the buildings."), CX, 500, 1.0, "fade"), Text("FIRST: THE BUILDINGS", A(b, "we have to talk about the buildings."), CX, 820, AB, 80, PAPER, "fade")],
    bg="black", trans="fade", cam=(1.0, 1.08))

# ================= ITEM 3 · THE LEASES =================
b = "c3"; chapter(b, 3)
add(A(b, "By the early twenty-tens,"), [Text("RED LOBSTER WAS TIRED", A(b, "Red Lobster was tired."), CX, 220, AB, 80, PAPER, "fade"),
        Chart([2008, 2009, 2010, 2011, 2012, 2013], [100, 99, 98, 97, 95, 92], A(b, "Sales had been sliding") + .1, box=(360, 320, 1560, 820), d=2.0, vmax=110, ysteps=1, vfmt="", peak=0, xticks=[2008, 2013],
              note="ILLUSTRATION OF THE TREND, NOT EXACT FIGURES"),
        Text("dated dining rooms · younger diners elsewhere", A(b, "the dining rooms looked dated,"), CX, 920, PM, 36, GREY, "type", cps=45)], bg="grid", trans="cut", cam=(1.0, 1.03), header=H(3, "THE LEASES"))
add(A(b, "Darden was under pressure"), [Text("ACTIVIST INVESTORS", A(b, "activist investors"), CX, 380, AB, 90, GOLD, "fade"), Text("Red Lobster was dragging the numbers down", A(b, "Red Lobster was dragging"), CX, 520, DM, 60, PAPER, "fade")],
    bg="black", trans="whip", cam=(1.0, 1.06))
add(A(b, "So in May 2014,"), [Text("MAY 2014", A(b, "So in May 2014,"), CX, 220, DM, 80, PAPER, "type", cps=20), Text("SOLD TO GOLDEN GATE CAPITAL", A(b, "the private equity firm Golden Gate Capital"), CX, 360, AB, 64, PAPER, "fade"),
        Counter(0, 2.1, "${}B", A(b, "two point one billion dollars."), CX, 560, d=1.4, size=200, color=GOLD, dec=1), Text("closed July 2014", A(b, "The deal closed that July."), CX, 740, PM, 40, GREY, "type")],
    bg="grid", trans="cut", cam=(1.0, 1.05), header="THE SALE")
add(A(b, "But the most important part"), [Text("NOT THE PRICE.", A(b, "was not the price."), CX, 380, DM, 100, GREY, "fade"), Text("THE REAL ESTATE.", A(b, "what happened to the real estate."), CX, 560, AB, 110, GOLD, "pop")],
    bg="black", trans="cut", cam=(1.0, 1.08))
add(A(b, "On the same day the sale closed,"), [Text("SAME DAY · JULY 28, 2014", A(b, "On the same day the sale closed,"), CX, 200, PB, 44, GOLD, "type"),
        *[Pic("restaurant", A(b, "about five hundred Red Lobster properties") + i * .12, 260 + (i % 6) * 280, 400 + (i // 6) * 220, .3, "pop") for i in range(12)],
        Text("~500 PROPERTIES → $1.5B", A(b, "for one point five billion dollars."), CX, 900, AB, 70, PAPER, "fade"),
        Text("buyer: American Realty Capital Properties", A(b, "American Realty Capital Properties"), CX, 980, PM, 32, GREY, "type", cps=50)], bg="grid", trans="whip", cam=(1.0, 1.03))
add(A(b, "Red Lobster would keep operating"), [Pic("restaurant", A(b, "Red Lobster would keep operating"), 560, 540, 1.0, "pop"), Stamp("NO LONGER OWNED", A(b, "it would no longer own them."), 560, 780, 70, RED, -6),
        Text("IT RENTS THEM BACK", A(b, "It would rent them back."), 1380, 460, AB, 70, PAPER, "fade"), Text("SALE-LEASEBACK", A(b, "This is called a sale-leaseback,"), 1380, 600, AB, 70, GOLD, "pop"),
        Text("common in private equity", A(b, "a common move in private equity."), 1380, 700, PM, 36, GREY, "type")], bg="grid", trans="cut", cam=(1.0, 1.04))
add(A(b, "Imagine selling your house"), [Pic("house", A(b, "Imagine selling your house"), 480, 560, 1.0, "pop"), Line([(700, 460), (1060, 460)], A(b, "Imagine selling your house") + .5, d=.6, color=GOLD, w=6),
        Pic("dollar", A(b, "You get a huge amount of cash"), 1300, 460, .9, "pop"), Text("CASH NOW", A(b, "You get a huge amount of cash"), 1300, 640, AB, 64, GREEN, "fade"),
        Text("A BILL FOREVER", A(b, "a bill that never goes away."), 1300, 780, AB, 64, RED, "fade"), Text("then rent it back to keep living there", A(b, "signing a lease"), 480, 860, PM, 34, GREY, "type", cps=45)],
    bg="paper", trans="fade", cam=(1.0, 1.04), header="HOW A SALE-LEASEBACK WORKS")
add(A(b, "And these were not short leases."), [Card("MASTER LEASE · RED LOBSTER", "INITIAL TERM ...... 25 YEARS\n(~93% of the leases)\n\nRENT INCREASE .... 2% PER YEAR\n                   COMPOUNDED", A(b, "And these were not short leases."), 720, 520, w=980, h=500, rot=-1.5,
        stampt=A(b, "compounded."), stamp_txt="SIGNED"), Text("source: the landlord's 2014 announcement", A(b, "According to the landlord's own announcement,"), 1560, 900, PM, 28, DIM, "fade")],
    bg="grid", trans="cut", cam=(1.0, 1.03))
add(A(b, "Two percent sounds small,"), [Chart(list(range(2014, 2025)), [100 * 1.02 ** i for i in range(11)], A(b, "Two percent sounds small,") + .1, box=(300, 320, 1360, 860), d=2.6, vmax=130, ysteps=3, vfmt="{:.0f}", peak=None, xticks=[2014, 2024],
              note="RENT INDEX (2014 = 100) AT +2% A YEAR"),
        Counter(0, 22, "+{}%", A(b, "about twenty-two percent higher"), 1620, 460, d=1.4, size=140, color=RED), Text("after 10 years", A(b, "After ten years of those raises,"), 1620, 600, PB, 36, PAPER, "type"),
        Text("full or empty", A(b, "whether the dining room is full or empty."), 1620, 700, DM, 56, GREY, "fade")], bg="grid", trans="whip", cam=(1.0, 1.03), header="THE QUIET ESCALATOR")
add(A(b, "A company that owns its buildings"), [Text("OWNER", A(b, "A company that owns its buildings"), 520, 260, AB, 80, GREEN, "fade"),
        Text("close a weak store\nsell the land\nmove down the street", A(b, "can close a weak location,"), 520, 480, PM, 42, PAPER, "type", cps=40, align="center"),
        Text("TENANT", A(b, "A tenant locked into"), 1400, 260, AB, 80, RED, "fade"), Text("far fewer choices", A(b, "has far fewer choices."), 1400, 480, DM, 64, PAPER, "fade")],
    bg="black", trans="cut", cam=(1.0, 1.04))
add(A(b, "Years later, the bankruptcy filing"), [Card("CHAPTER 11 FILING · 2024", "\"a material portion\" of the leases\npriced ABOVE MARKET RATES", A(b, "Years later, the bankruptcy filing"), 640, 460, w=900, h=360, rot=2),
        Counter(0, 190, "${}M+", A(b, "more than one hundred and ninety million dollars."), 1420, 560, d=1.6, size=150, color=RED), Text("RENT · THE YEAR BEFORE THE COLLAPSE", A(b, "In the twelve months before it collapsed,"), 1420, 700, PB, 30, PAPER, "type"),
        Text("never on the menu. never on sale.", A(b, "That cost never showed up on a menu,"), CX, 920, DM, 56, GOLD, "fade")], bg="grid", trans="whip", cam=(1.0, 1.03))

# ================= ITEM 4 · THE OWNER =================
b = "c4"; chapter(b, 4)
add(A(b, "In 2016, a new partner arrived."), [Text("2016", A(b, "In 2016, a new partner arrived."), 520, 300, AB, 190, GOLD, "pop"), Text("THAI UNION", A(b, "Thai Union is one of the largest"), 520, 480, AB, 90, PAPER, "fade"),
        Text("seafood giant · Thailand · canned tuna", A(b, "based in Thailand"), 520, 580, PM, 36, GREY, "type", cps=45), Pic("can", A(b, "best known for canned tuna."), 1380, 520, 1.2, "slide_r")],
    bg="grid", trans="fade", cam=(1.0, 1.05), header=H(4, "THE OWNER"))
add(A(b, "It paid a reported"), [Counter(0, 575, "${}M", A(b, "five hundred and seventy-five million dollars"), 520, 460, d=1.4, size=150, color=GOLD), Text("for a 25% stake (2016)", A(b, "for a twenty-five percent stake"), 520, 600, PB, 40, PAPER, "type"),
        Text("2020", A(b, "In 2020,"), 1400, 360, AB, 150, GOLD, "pop"), Text("takes control", A(b, "took control."), 1400, 500, DM, 70, PAPER, "fade"), Text("buys out Golden Gate · mid-pandemic", A(b, "bought out Golden Gate"), 1400, 600, PM, 34, GREY, "type")],
    bg="grid", trans="cut", cam=(1.0, 1.04))
add(A(b, "On the surface,"), [Pic("can", A(b, "a seafood restaurant chain owned by a seafood company."), 600, 520, .9, "pop"), Text("+", A(b, "owned by a seafood company."), CX, 520, AB, 100, GOLD, "fade"),
        Pic("restaurant", A(b, "a seafood restaurant chain owned"), 1320, 520, .7, "pop"), Text("made perfect sense?", A(b, "it made perfect sense:"), CX, 820, DM, 70, PAPER, "fade")], bg="paper", trans="fade", cam=(1.0, 1.05))
add(A(b, "But think about what that means"), [Text("THE SAME MONEY ON BOTH SIDES", A(b, "the same money on both sides."), CX, 200, AB, 64, GOLD, "fade"),
        Text("OWNER", A(b, "Thai Union was not only an owner"), 480, 400, AB, 80, PAPER, "pop"), Text("SUPPLIER", A(b, "It was also one of its suppliers."), 1440, 400, AB, 80, PAPER, "pop"),
        Line([(700, 400), (1220, 400)], A(b, "It was also one of its suppliers.") + .2, d=.7, color=GOLD, w=6, dot=False), Pic("shrimp", A(b, "Every time the restaurant chain bought shrimp,"), CX, 640, .8, "pop")],
    bg="grid", trans="cut", cam=(1.0, 1.04), header="A CONFLICT OF INTEREST")
add(A(b, "A supplier wants to sell more,"), [Text("SUPPLIER WANTS", A(b, "A supplier wants to sell more,"), 520, 320, PB, 46, GOLD, "type"), Text("SELL MORE\nGOOD PRICE", A(b, "A supplier wants to sell more,"), 520, 470, AB, 70, PAPER, "fade", align="center"),
        Text("RESTAURANT WANTS", A(b, "A restaurant wants to buy carefully,"), 1400, 320, PB, 46, GOLD, "type"), Text("BUY CAREFULLY\nLOWER PRICE", A(b, "A restaurant wants to buy carefully,"), 1400, 470, AB, 70, PAPER, "fade", align="center"),
        Text("one side can quietly lose", A(b, "one set of interests can quietly lose."), CX, 760, DM, 70, RED, "fade")], bg="black", trans="whip", cam=(1.0, 1.04))
add(A(b, "That is exactly what"), [Card("CHAPTER 11 FILING · CEO JONATHAN TIBUS", "Thai Union \"exercised an outsized\ninfluence on the company's\nshrimp purchasing.\"", A(b, "In the bankruptcy filing,"), 760, 460, w=1100, h=380, rot=-1.5),
        Text("two other breaded-shrimp suppliers cut", A(b, "eliminated two other suppliers"), CX, 800, PM, 40, PAPER, "type", cps=45), Text("→ EXCLUSIVE DEAL · HIGHER COSTS", A(b, "an exclusive deal and led to higher costs."), CX, 880, AB, 50, RED, "fade")],
    bg="grid", trans="cut", cam=(1.0, 1.03), header="WHAT THE FILING CLAIMED")
add(A(b, "Those are claims from one side,"), [Text("CLAIMS FROM ONE SIDE", A(b, "Those are claims from one side,"), CX, 380, AB, 80, GOLD, "fade"), Text("made in a court filing · under investigation", A(b, "made in a court filing,"), CX, 500, PM, 40, PAPER, "type", cps=45)],
    bg="black", trans="fade", cam=(1.0, 1.05))
add(A(b, "Either way, the stage was now set."), [Text("THE STAGE WAS SET", A(b, "Either way, the stage was now set."), CX, 200, AB, 70, PAPER, "fade"),
        Pic("can", A(b, "There was an owner that sold shrimp,"), 400, 520, .7, "pop"), Text("owner sells shrimp", A(b, "There was an owner that sold shrimp,"), 400, 720, PM, 34, GREY, "type"),
        Pic("house", A(b, "a chain that paid a rising rent"), CX, 520, .6, "pop"), Text("rent keeps rising", A(b, "a chain that paid a rising rent"), CX, 720, PM, 34, GREY, "type"),
        Pic("plate", A(b, "a menu idea"), 1520, 520, .6, "pop"), Text("a menu idea...", A(b, "a menu idea"), 1520, 720, PM, 34, GOLD, "type")], bg="grid", trans="whip", cam=(1.0, 1.03))

# ================= ITEM 5 · THE SHRIMP =================
b = "c5"; chapter(b, 5)
add(A(b, "Endless Shrimp itself was not new."), [Text("NOT NEW", A(b, "Endless Shrimp itself was not new."), CX, 260, AB, 100, PAPER, "fade"),
        Text("a limited-time event to fill slow weeks", A(b, "a limited-time event,"), CX, 400, DM, 60, GREY, "fade"), Pic("plate", A(b, "a reliable way"), CX, 680, 1.0, "slide_u")],
    bg="grid", trans="cut", cam=(1.0, 1.05), header=H(5, "THE SHRIMP"))
add(A(b, "In 2023, the chief executive"), [Text("2023", A(b, "In 2023,"), 520, 280, AB, 170, GOLD, "pop"), Text("CEO PAUL KENNY", A(b, "Paul Kenny,"), 520, 440, AB, 60, PAPER, "fade"),
        Text("PERMANENT", A(b, "decided to make it permanent,"), 1380, 300, AB, 90, RED, "pop"), Text("every day · all year", A(b, "every day, all year,"), 1380, 410, PM, 40, PAPER, "type"),
        Counter(0, 20, "${}", A(b, "for twenty dollars."), 1380, 580, d=1.0, size=170, color=GOLD),
        Text("\u201csignificant pushback\u201d from other managers · bankruptcy filing", A(b, "despite significant pushback"), CX, 860, PM, 34, GREY, "type", cps=50)], bg="grid", trans="whip", cam=(1.0, 1.04), header="THE DECISION")
add(A(b, "Customers reacted exactly"), [Pic("crab", A(b, "the way they had reacted to the snow crab"), 480, 540, .7, "pop"), Text("=", A(b, "the way they had reacted to the snow crab"), CX, 540, AB, 120, GOLD, "fade"),
        Pic("plate", A(b, "Customers reacted exactly"), 1440, 540, .8, "pop"), Text("2003 · 2023", A(b, "twenty years earlier."), CX, 800, PB, 50, GOLD, "type")], bg="black", trans="cut", cam=(1.0, 1.06))
add(A(b, "Traffic went up,"), [Counter(0, 4, "+{}%", A(b, "by about four percent"), 520, 440, d=1.0, size=200, color=GREEN), Text("VISITS VS. A YEAR EARLIER", A(b, "compared with the year before."), 520, 620, PB, 38, PAPER, "type"),
        Text("BUT...", A(b, "But the guests who came in"), 1400, 300, AB, 90, RED, "pop"), Text("\u201cmuch higher\nthan expected\u201d", A(b, "much higher than expected."), 1400, 500, DM, 80, PAPER, "fade", align="center"),
        Text("Thai Union's CFO on the share choosing the deal", A(b, "Thai Union's chief financial officer"), 1400, 700, PM, 30, GREY, "type", cps=50)], bg="grid", trans="whip", cam=(1.0, 1.04))
add(A(b, "They ordered the shrimp,"), [*[Pic("shrimp", A(b, "They ordered the shrimp,") + i * .35, 300 + (i % 5) * 330, 400 + (i // 5) * 280, .7, "pop", rot=(i * 37) % 60 - 30) for i in range(10)],
        Text("SAME PRICE", A(b, "and the price stayed the same."), CX, 960 - 30, AB, 80, RED, "fade")], bg="black", trans="cut", cam=(1.0, 1.06))
add(A(b, "Red Lobster raised the price"), [Text("$20", A(b, "Red Lobster raised the price"), 500, 420, AB, 130, GREY, "pop"), Text("$22", A(b, "to twenty-two dollars"), CX, 420, AB, 130, PAPER, "pop"), Text("$25", A(b, "then to twenty-five,"), 1420, 420, AB, 130, GOLD, "pop"),
        Text("too late", A(b, "the damage was already in the numbers."), CX, 680, DM, 80, RED, "fade")], bg="grid", trans="whip", cam=(1.0, 1.04))
add(A(b, "In the third quarter of 2023,"), [Text("Q3 2023 · OPERATING LOSS", A(b, "In the third quarter of 2023,"), CX, 220, PB, 46, GOLD, "type"), Counter(0, 11, "-${}M", A(b, "more than eleven million dollars,"), CX, 420, d=1.2, size=200, color=RED),
        Text("~$20M loss expected for the year", A(b, "a loss of around twenty million"), CX, 620, DM, 60, PAPER, "fade")], bg="red", trans="cut", cam=(1.0, 1.05), header="THE DAMAGE")
add(A(b, "Eleven million dollars is a lot of money."), [Bars([("ENDLESS SHRIMP LOSS (ONE QUARTER)", 11, GOLD, "$11M"), ("RENT (ONE YEAR)", 190, RED, "$190M+")], A(b, "It is also small next to") + .1, x0=360, y0=400, w=1200, h=110, gap=230, dt=.9, lsize=36),
        Text("the shrimp made the hole visible", A(b, "It made the hole visible,"), CX, 900, DM, 64, PAPER, "fade")], bg="grid", trans="whip", cam=(1.0, 1.03), header="KEEP IT IN PROPORTION")
add(A(b, "And then the owner walked away."), [Text("JANUARY 2024", A(b, "In January 2024,"), CX, 220, DM, 80, PAPER, "type", cps=20), Text("THAI UNION EXITS", A(b, "would exit its investment"), CX, 360, AB, 80, PAPER, "fade"),
        Counter(0, 530, "-${}M", A(b, "about five hundred and thirty million dollars,"), CX, 560, d=1.4, size=180, color=RED), Stamp("WRITTEN OFF", A(b, "writing off the value of its stake."), CX, 780, 90, RED, -6)],
    bg="black", trans="flash", cam=(1.0, 1.05), header="THE OWNER LEAVES")
add(A(b, "It said the chain's ongoing need"), [Pic("can", A(b, "It said the chain's ongoing need"), 600, 540, 1.0, "slide_l"), Text("leaving the\ntable altogether", A(b, "was leaving the table altogether."), 1300, 540, DM, 80, PAPER, "fade", align="center")],
    bg="grid", trans="fade", cam=(1.0, 1.06))

# ================= ITEM 6 · THE BILL =================
b = "c6"; chapter(b, 6)
add(A(b, "What followed happened very fast."), [Text("MONDAY, MAY 13, 2024", A(b, "On Monday,"), CX, 220, DM, 80, PAPER, "type", cps=20), Pic("locked", A(b, "abruptly closed dozens of restaurants"), 560, 620, .8, "pop"),
        Pic("tag", A(b, "A liquidation company"), 1360, 560, .9, "pop", rot=8), Text("kitchens · furniture · fixtures", A(b, "kitchen equipment, furniture and fixtures,"), 1360, 780, PM, 36, GREY, "type")],
    bg="black", trans="cut", cam=(1.0, 1.05), header=H(6, "THE BILL"))
add(A(b, "That week, the chain's own website"), [Counter(0, 87, "{}", A(b, "eighty-seven restaurants"), 520, 440, d=1.2, size=220, color=RED), Text("\u201cTEMPORARILY CLOSED\u201d", A(b, "as temporarily closed,"), 520, 620, AB, 50, PAPER, "fade"),
        Text("on its own website", A(b, "the chain's own website"), 520, 700, PM, 34, GREY, "type"), Text("other counts:\n~100", A(b, "closer to one hundred."), 1400, 480, DM, 90, PAPER, "fade", align="center")],
    bg="grid", trans="whip", cam=(1.0, 1.04))
add(A(b, "Six days later,"), [Text("MAY 19, 2024", A(b, "on May nineteenth,"), CX, 220, DM, 80, PAPER, "type", cps=20), Text("CHAPTER 11", A(b, "filed for Chapter 11"), CX, 400, AB, 160, RED, "pop"),
        Text("FLORIDA", A(b, "protection in Florida."), CX, 540, PB, 44, GOLD, "type"), Counter(0, 578, "{} RESTAURANTS STILL OPEN", A(b, "five hundred and seventy-eight restaurants."), CX, 700, d=1.4, size=70, color=PAPER)],
    bg="grid", trans="cut", cam=(1.0, 1.05), header="THE FILING")
add(A(b, "The filing blamed"), [Text("THE FILING BLAMED", A(b, "The filing blamed"), CX, 200, PB, 46, GOLD, "type"),
        Pic("house", A(b, "expensive leases,"), 400, 500, .6, "pop"), Text("LEASES", A(b, "expensive leases,"), 400, 700, AB, 56, PAPER, "fade"),
        Pic("dollar", A(b, "rising labor costs"), CX, 500, .7, "pop"), Text("LABOR", A(b, "rising labor costs"), CX, 700, AB, 56, PAPER, "fade"),
        Pic("shrimp", A(b, "the shrimp promotion."), 1520, 500, .7, "pop"), Text("SHRIMP", A(b, "the shrimp promotion."), 1520, 700, AB, 56, PAPER, "fade"),
        Counter(0, 294, "DEBT: ~${}M", A(b, "two hundred and ninety-four million dollars,"), CX, 880, d=1.2, size=60, color=RED)], bg="grid", trans="whip", cam=(1.0, 1.03))
add(A(b, "That is what happened."), [Pic("gavel", A(b, "a judge approved the sale"), 520, 540, 1.0, "pop"), Text("SEPTEMBER 2024", A(b, "In September 2024,"), 1380, 300, DM, 70, PAPER, "type", cps=20),
        Text("SOLD TO ITS LENDERS", A(b, "to a group of lenders"), 1380, 440, AB, 60, PAPER, "fade"), Text("led by Fortress", A(b, "led by the investment firm Fortress,"), 1380, 540, DM, 60, GOLD, "fade"),
        Text("4 months after filing", A(b, "only four months after the filing."), 1380, 660, PM, 36, GREY, "type")], bg="grid", trans="cut", cam=(1.0, 1.04), header="OUT OF BANKRUPTCY")
add(A(b, "Red Lobster came out of bankruptcy"), [Counter(706, 544, "~{}", A(b, "roughly five hundred and forty-four restaurants"), 520, 440, d=1.6, size=200, color=PAPER, col_to=GOLD), Text("RESTAURANTS (FROM 706 IN 2014)", A(b, "roughly five hundred and forty-four restaurants"), 520, 600, PB, 32, PAPER, "type"),
        Text("NEW CEO", A(b, "a new chief executive,"), 1400, 320, PB, 46, GOLD, "type"), Text("Damola\nAdamolekun", A(b, "Damola Adamolekun,"), 1400, 470, DM, 76, PAPER, "fade", align="center"),
        Text("ex-P.F. Chang's", A(b, "the former head of P.F. Chang's."), 1400, 620, PM, 36, GREY, "type"), Text("debt forgiven · fresh money", A(b, "The lenders forgave debt"), CX, 860, DM, 56, GREEN, "fade")],
    bg="grid", trans="whip", cam=(1.0, 1.03))
add(A(b, "Adamolekun has been open"), [Text("EARLY 2026", A(b, "In early 2026,"), CX, 200, DM, 70, PAPER, "type", cps=20), Text("still reviewing leases · still closing weak stores", A(b, "still reviewing its leases"), CX, 320, PM, 40, PAPER, "type", cps=50),
        Counter(0, 550, "~{}", A(b, "about five hundred and fifty locations."), CX, 520, d=1.2, size=180, color=GOLD), Text("LOCATIONS (REPORTED, 2026)", A(b, "about five hundred and fifty locations."), CX, 660, PB, 36, PAPER, "type")],
    bg="black", trans="cut", cam=(1.0, 1.04), header="THE TURNAROUND")
add(A(b, "Sales and visits were said"), [Text("IMPROVING", A(b, "Sales and visits were said to be improving,"), 520, 400, AB, 90, GREEN, "fade"), Text("sales & visits, per the company", A(b, "Sales and visits were said"), 520, 520, PM, 34, GREY, "type"),
        Text("\u201cSTILL BURNING\nTHROUGH CASH\u201d", A(b, "still burning through cash."), 1400, 420, AB, 70, RED, "fade", align="center"), Text("Bloomberg · March 2026", A(b, "a Bloomberg report in March 2026"), 1400, 580, PM, 34, GREY, "type")],
    bg="grid", trans="whip", cam=(1.0, 1.04))
add(A(b, "So, is Red Lobster dead?"), [Text("IS RED LOBSTER DEAD?", A(b, "So, is Red Lobster dead?"), CX, 300, AB, 90, PAPER, "fade"), Text("NOT YET.", A(b, "Not yet."), CX, 460, AB, 130, GOLD, "pop"),
        Text("smaller · humbler · not the $2.1B company of 2014", A(b, "much smaller and much humbler"), CX, 660, DM, 56, GREY, "fade")], bg="black", trans="cut", cam=(1.0, 1.07))

# ================= THE LESSON =================
b = "end"; t = TL.START[b] - GAPS[b] + .1
add(t, [Card("GUEST CHECK · TABLE 004 · TOTAL", "1. THE PATIENT     1968\n2. THE WARNING     2003\n3. THE LEASES      2014\n4. THE OWNER       2016\n5. THE SHRIMP      2023\n6. THE BILL        2024", t + .05, 760, 540, w=860, h=600, rot=-1.5, cps=120,
        stampt=t + 2.2, stamp_txt="PAID IN FULL?")], bg="grid", trans="fade", cam=(1.0, 1.04))
add(A(b), [Text("SO WHAT KILLED RED LOBSTER?", A(b), CX, 400, AB, 80, PAPER, "fade"), Text("Endless Shrimp is the answer everybody remembers", A(b, "Endless Shrimp is the answer"), CX, 560, DM, 56, GREY, "fade")],
    bg="black", trans="cut", cam=(1.0, 1.07), header="CASE #004 · RED LOBSTER · THE VERDICT")
add(A(b, "The real cause is less fun."), [Text("THE REAL CAUSE", A(b, "The real cause is less fun."), CX, 200, PB, 50, GOLD, "type"),
        Text("2014", A(b, "In 2014,"), 400, 380, AB, 90, RED, "pop"), Text("buildings → cash\n+ 25 years of rising rent", A(b, "traded the buildings it owned"), 400, 540, PM, 34, PAPER, "type", cps=50, align="center"),
        Text("2016-20", A(b, "Then an owner that was also a supplier"), CX, 380, AB, 90, GOLD, "pop"), Text("an owner that\nwas also a supplier", A(b, "Then an owner that was also a supplier"), CX, 540, PM, 34, PAPER, "type", cps=50, align="center"),
        Text("2023", A(b, "And finally, a promotion"), 1520, 380, AB, 90, GREY, "pop"), Text("a failed idea,\nback for a second try", A(b, "came back with shrimp."), 1520, 540, PM, 34, PAPER, "type", cps=50, align="center"),
        Text("every slow season became a crisis", A(b, "turned every slow season into a crisis."), CX, 820, DM, 56, PAPER, "fade")], bg="grid", trans="whip", cam=(1.0, 1.03))
add(A(b, "A restaurant can survive a bad promotion."), [Text("A BAD PROMOTION", A(b, "A restaurant can survive a bad promotion."), CX, 320, AB, 80, GREY, "fade"), Text("+ A BILL THAT CAN'T SHRINK", A(b, "on top of a fixed bill it cannot shrink."), CX, 460, AB, 80, RED, "fade"),
        Text("FLEXIBILITY", A(b, "The lesson is about flexibility."), CX, 680, AB, 120, GOLD, "pop")], bg="black", trans="cut", cam=(1.0, 1.05))
add(A(b, "When you lock in a cost"), [Line([(300, 760), (700, 700), (1100, 640), (1600, 560)], A(b, "a cost that can only grow,"), d=1.4, color=RED, w=9),
        Line([(300, 520), (700, 560), (1000, 700), (1600, 820)], A(b, "your business will never shrink."), d=1.4, color=GREEN, w=9),
        Text("COST: CAN ONLY GROW", A(b, "a cost that can only grow,"), 520, 280, PB, 40, RED, "type"), Text("SALES: CAN SHRINK", A(b, "your business will never shrink."), 1400, 280, PB, 40, GREEN, "type"),
        Stamp("BET LOST", A(b, "Red Lobster lost that bet."), CX, 920, 80, RED, -6)], bg="grid", trans="whip", cam=(1.0, 1.03))
add(A(b, "And yes, the biscuits survived."), [Pic("biscuit", A(b, "And yes, the biscuits survived."), CX, 480, 1.4, "pop"), Text("THE BISCUITS SURVIVED", A(b, "the biscuits survived."), CX, 760, AB, 80, GOLD, "fade"),
        Text("the most loyal thing about the brand", A(b, "the most loyal thing"), CX, 870, DM, 50, PAPER, "fade")], bg="paper", trans="fade", cam=(1.0, 1.06))
add(A(b, "Next time on Boardroom Autopsy,"), [Text("NEXT CASE", A(b, "Next time on Boardroom Autopsy,"), CX, 220, PB, 50, GOLD, "type"), Text("CASE #005", A(b, "we open the file"), CX, 380, AB, 140, PAPER, "pop"),
        Text("\u201cAmerica's most innovative company\u201d\n6 years in a row", A(b, "America's most innovative"), CX, 580, DM, 56, PAPER, "fade", align="center"),
        Text("ENRON", A(b, "It was Enron,"), CX, 780, AB, 120, RED, "pop"), Stamp("FRAUD", A(b, "built on fraud."), 1500, 800, 70, RED, -8)], bg="grid", trans="whip", cam=(1.0, 1.05))
add(A(b, "That's case number five."), [Text("BOARDROOM AUTOPSY", A(b, "That's case number five."), CX, 440, AB, 130, PAPER, "fade"), Line([(560, 600), (800, 600), (840, 560), (880, 650), (920, 600), (1360, 600)], A(b, "That's case number five."), d=1.0, color=GREEN, w=8, dot=False),
        Text("SUBSCRIBE · OPEN THE NEXT CASE", A(b, "Subscribe"), CX, 760, PB, 50, GOLD, "type"), Stamp("CASE CLOSED", A(b, "don't miss it.") + .8, CX, 900, 70, RED, -6)], bg="grid", trans="glitch", cam=(1.0, 1.06))

E.finalize(TL.TOTAL)
if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "timing"
    if cmd == "timing":
        json.dump({"TOTAL": TL.TOTAL, "ORDER": ORDER, "START": TL.START, "DUR": TL.DUR, "BT": TL.BT, "WORDS": TL.WORDS, "events": E.events()}, open(HERE + "/tm_longo.json", "w"))
        print("total", round(TL.TOTAL, 1), "s", len(E.SC), "cenas | âncoras não achadas:", TL.missing, "| aproximadas:", TL.fallback)
    elif cmd == "still":
        for t in map(float, sys.argv[2:]): E.frame(t).save(f"/tmp/r_{t:.1f}.jpg", quality=88)
    elif cmd == "render":
        render(E, HERE + "/frames_longo", fps=24, procs=int(os.environ.get("PROCS", "4")))
