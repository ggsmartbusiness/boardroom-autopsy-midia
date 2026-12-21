# Case #006 · 23andMe · vídeo longo (1920x1080)
# Estrutura própria: o caso vira um "laudo genético" da empresa. Cada capítulo abre como uma seção do laudo, com uma barra de
# progresso de 8 exames; o último capítulo entrega o diagnóstico (causa da morte e fatores contribuintes).
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../motor"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bae import *
import icons_23andme  # noqa: F401
from icons_23andme import TEAL, PINK

HERE = os.path.dirname(os.path.abspath(__file__))
BL = json.load(open(HERE + "/blocks.json")); TITLES = json.load(open(HERE + "/titles.json"))
ORDER = ["h0", "c1", "c2", "c3", "c4", "c5", "c6", "c7", "end"]
GAPS = {"c1": 4.6, **{c: 3.0 for c in ORDER[2:]}}
TL = Timeline(BL, HERE + "/audio", ORDER, gaps=GAPS, tail=6.0); A = TL.A
TICK = [("$999", "KIT · 2007", True), ("SPAC 2021", "$3.5B", True), ("PEAK", "~$6B", True), ("BREACH", "6.9M PEOPLE", False),
        ("FY2024 LOSS", "-$667M", False), ("CHAPTER 11", "MAR 23, 2025", False), ("SOLD", "$305M", False)]
E = Engine(case="CASE #006 · 23ANDME", ticker=TICK); add = E.add
CX = 960
SEC = {"c1": "SAMPLE", "c2": "HEALTH", "c3": "BUSINESS MODEL", "c4": "PARTNERS", "c5": "MARKET VALUE", "c6": "SECURITY", "c7": "GOVERNANCE", "end": "DIAGNOSIS"}
KEYS = list(SEC)
def wrap(s, n=22):
    if len(s) <= n: return s
    w = s.split(); k = min(range(1, len(w)), key=lambda i: abs(len(" ".join(w[:i])) - len(s) / 2)); return " ".join(w[:k]) + "\n" + " ".join(w[k:])
def progress(t, n):  # 8 exames: feitos em verde, atual em dourado, pendentes em cinza
    out = []
    for i in range(8):
        x = 480 + i * 137; col = GREEN if i < n else (GOLD if i == n else DIM)
        out.append(Box(x - 22, 820, x + 22, 864, t + .3 + i * .06, fill=col, r=22))
        if i < 7: out.append(Line([(x + 26, 842), (x + 111, 842)], t + .3 + i * .06, d=.2, color=col if i < n else DIM, w=4, dot=False))
    out.append(Text(" · ".join(["TEST %d OF 8" % (n + 1), SEC[KEYS[n]]]), t + .8, CX, 930, PB, 34, GOLD, "type"))
    return out
def chapter(b):
    t = TL.START[b] - GAPS[b] + .1; n = KEYS.index(b)
    add(t, [Text("LAB REPORT · SUBJECT: 23ANDME", t + .05, CX, 200, PB, 40, TEAL, "type"),
            Text(f"{n + 1:02d}", t + .2, CX, 380, AB, 190, PAPER, "slam"), Text(wrap(TITLES[b], 26), t + .5, CX, 610, DM, 84, PAPER, "fade", align="center"), *progress(t, n)],
        bg="black" if n % 2 else "grid", cam=(1.0, 1.05), trans="glitch" if n % 3 == 0 else "whip")
def H(b): return f"CASE #006 · 23ANDME · {SEC[b]}"

# ================= COLD OPEN =================
b = "h0"
add(0, [Text("MARCH 2025", .2, CX, 200, PB, 54, GOLD, "type"), Pic("tube", A(b, "State attorneys general"), 520, 600, .9, "pop"),
        Card("CONSUMER ALERT", "If you used 23andMe:\n\n  1. log in\n  2. delete your genetic data\n  3. ask them to destroy\n     your sample", A(b, "went on the record with a warning"), 1220, 600, w=820, h=520, rot=1.5, cps=40)],
    bg="black", cam=(1.0, 1.08))
add(A(b, "The reason was simple."), [Text("THE REASON", A(b, "The reason was simple."), CX, 220, PB, 46, GOLD, "type"), Stamp("CHAPTER 11", A(b, "had just filed for bankruptcy,"), CX, 420, 130, RED, -6),
        Text("everything it owned was for sale", A(b, "everything it owned was about to be sold."), CX, 620, DM, 64, PAPER, "fade"),
        Text("INCLUDING THE DNA OF ~15 MILLION CUSTOMERS", A(b, "That included the DNA"), CX, 780, AB, 48, RED, "pop")], bg="grid", trans="whip", cam=(1.0, 1.04), header="WHY THE WARNING")
add(A(b, "Four years earlier,"), [Text("2021", A(b, "Four years earlier,"), 480, 260, AB, 150, GOLD, "pop"), Text("goes public on Wall Street", A(b, "had gone public on Wall Street"), 480, 420, PM, 38, PAPER, "type"),
        Counter(0, 6, "~${}B", A(b, "worth about six billion dollars."), 480, 620, d=1.2, size=200, color=GREEN), Text("WITHIN DAYS", A(b, "within days,"), 480, 780, AB, 48, PAPER, "fade"),
        Text("backed by Google", A(b, "It had been backed by Google."), 1400, 340, DM, 62, PAPER, "fade"), Text("TIME: INVENTION\nOF THE YEAR", A(b, "Time magazine had called"), 1400, 520, AB, 56, GOLD, "pop", align="center"),
        Text("a famous founder", A(b, "Its founder was one of the most famous"), 1400, 720, DM, 62, PAPER, "fade")], bg="grid", trans="cut", cam=(1.0, 1.03), header="AT THE TOP")
add(A(b, "So how does a company"), [Pic("helix", A(b, "So how does a company"), 420, 560, .75, "fade"),
        Text("HOW DOES A COMPANY\nWITH THE GENETIC CODE\nOF MILLIONS END UP\nAT AN AUCTION?", A(b, "So how does a company"), 1200, 500, AB, 62, PAPER, "fade", align="center"),
        Text("...with regulators telling customers to run", A(b, "telling its own customers to run?"), 1200, 820, PM, 34, RED, "type", cps=45)], bg="black", trans="cut", cam=(1.0, 1.06))
add(A(b, "Today, we treat the company"), [Text("TODAY, THE COMPANY IS THE PATIENT", A(b, "Today, we treat the company"), CX, 220, AB, 56, PAPER, "fade"),
        Text("SAMPLE", A(b, "We take a sample,"), 480, 480, AB, 70, TEAL, "pop"), Text("→", A(b, "we run the tests,"), 760, 480, AB, 70, GREY, "fade"), Text("TESTS", A(b, "we run the tests,"), 1000, 480, AB, 70, GOLD, "pop"),
        Text("→", A(b, "we read the report,"), 1240, 480, AB, 70, GREY, "fade"), Text("REPORT", A(b, "we read the report,"), 1480, 480, AB, 70, PAPER, "pop"),
        Pic("report", A(b, "one section at a time."), CX, 790, .45, "slide_u")], bg="grid", trans="whip", cam=(1.0, 1.04), header="THE METHOD")
t = TL.START["c1"] - GAPS["c1"] + .1
add(t, [Pic("helix", t + .1, CX, 300, .4, "pop"), Text("BOARDROOM AUTOPSY", t + .3, CX, 640, AB, 110, PAPER, "slam"), Text("CASE #006 · 23ANDME", t + .9, CX, 780, PB, 54, GOLD, "type", cps=34),
        Stamp("SAMPLE IN", t + 2.4, 1560, 920, 60, RED, -8)], bg="grid", trans="glitch", cam=(1.0, 1.06))

# ================= 1 · SAMPLE RECEIVED =================
b = "c1"; chapter(b)
add(A(b, "23andMe was founded in 2006"), [Text("2006", A(b, "23andMe was founded in 2006"), CX, 220, AB, 150, GOLD, "pop"),
        *[Pic("person", A(b, "Anne Wojcicki,") + i * .5, 520 + i * 440, 520, .7, "pop", col=c) for i, c in enumerate([PAPER, GREY, GREY])],
        *[Text(n, A(b, a), 520 + i * 440, 720, AB, 44, PAPER, "fade") for i, (n, a) in enumerate([("ANNE WOJCICKI", "Anne Wojcicki,"), ("LINDA AVEY", "Linda Avey"), ("PAUL CUSENZA", "Paul Cusenza.")])],
        Text("three co-founders", A(b, "by three people:"), CX, 860, PM, 38, GREY, "type")], bg="grid", trans="fade", cam=(1.0, 1.03), header=H(b))
add(A(b, "The name comes from biology."), [Text("23", A(b, "twenty-three pairs of chromosomes,"), 560, 480, AB, 380, TEAL, "pop"), Text("PAIRS OF CHROMOSOMES", A(b, "twenty-three pairs of chromosomes,"), 560, 740, PB, 40, PAPER, "type"),
        Text("and me", A(b, "read them for you."), 1360, 480, DM, 150, PAPER, "fade"), Pic("helix", A(b, "The name comes from biology."), 1640, 600, .55, "fade")], bg="black", trans="cut", cam=(1.0, 1.05), header="THE NAME")
add(A(b, "Wojcicki had worked"), [Text("ex-health care investment analyst", A(b, "Wojcicki had worked"), CX, 280, PM, 40, GREY, "type", cps=45), Text("medicine moved too slowly", A(b, "how slowly medicine moved."), CX, 420, DM, 72, PAPER, "fade"),
        Text("SEE YOUR OWN GENES", A(b, "look at their own genes"), CX, 600, AB, 90, GOLD, "pop"), Text("no doctor's order needed", A(b, "without waiting for a doctor"), CX, 740, DM, 56, PAPER, "fade")], bg="grid", trans="whip", cam=(1.0, 1.04), header="THE IDEA")
add(A(b, "The company also had powerful friends."), [Text("POWERFUL FRIENDS", A(b, "The company also had powerful friends."), CX, 220, AB, 80, PAPER, "fade"),
        Text("married to a Google co-founder", A(b, "Wojcicki was married to Sergey Brin,"), CX, 360, DM, 60, GREY, "fade"), Text("early loan from Brin", A(b, "Brin lent the startup money"), 560, 560, PM, 40, PAPER, "type"),
        Text("GOOGLE · 2007", A(b, "in 2007 Google itself invested"), 1360, 520, PB, 44, GOLD, "type"), Counter(0, 3.9, "${}M", A(b, "three point nine million dollars."), 1360, 660, d=1.0, size=150, color=GREEN, dec=1)],
    bg="black", trans="cut", cam=(1.0, 1.03))
add(A(b, "In November 2007,"), [Text("NOVEMBER 2007", A(b, "In November 2007,"), CX, 200, PB, 50, GOLD, "type"), Pic("kit", A(b, "started selling its first kit"), 480, 520, .8, "pop"),
        Counter(0, 999, "${}", A(b, "nine hundred and ninety-nine dollars,"), 1380, 400, d=1.2, size=200, color=GOLD),
        Text("spit · mail · wait a few weeks", A(b, "spat into a tube, mailed it back,"), 1380, 580, PM, 40, PAPER, "type", cps=40), Text("ancestry + some traits", A(b, "a report about your ancestry"), 1380, 680, DM, 56, PAPER, "fade")],
    bg="grid", trans="whip", cam=(1.0, 1.04), header="THE FIRST KIT")
add(A(b, "The press loved it."), [Card("THE PRESS", "\u201cSPIT PARTIES\u201d\nNew York · San Francisco\nsaliva between cocktails", A(b, "Newspapers wrote about spit parties"), 700, 500, w=900, h=380, rot=-2, cps=50, kind="news"),
        Text("TIME · 2008", A(b, "In 2008, Time magazine"), 1520, 360, PB, 44, GOLD, "type"), Text("INVENTION\nOF THE YEAR", A(b, "invention of the year."), 1520, 520, AB, 64, PAPER, "pop", align="center"),
        Text("a new kind of medicine?", A(b, "the beginning of a new kind of medicine,"), CX, 900, DM, 56, GOLD, "fade")], bg="paper", trans="fade", cam=(1.0, 1.04))
add(A(b, "There was just one problem"), [Text("ONE PROBLEM", A(b, "There was just one problem"), CX, 300, AB, 100, RED, "fade"), Text("the most valuable part:\nthe health information", A(b, "The most valuable part of the report"), CX, 500, DM, 64, PAPER, "fade", align="center"),
        Stamp("NOT APPROVED", A(b, "the government had not approved it."), CX, 760, 100, RED, -6)], bg="black", trans="cut", cam=(1.0, 1.06))

# ================= 2 · HEALTH REPORT: BLOCKED =================
b = "c2"; chapter(b)
add(A(b, "For several years,"), [Text("WHAT CUSTOMERS GOT", A(b, "For several years,"), CX, 200, PB, 44, GOLD, "type"),
        Bars([("DIABETES RISK", 60, TEAL, ""), ("BREAST CANCER RISK", 75, PINK, ""), ("DRUG RESPONSE", 50, GOLD, "")], A(b, "from diabetes to breast cancer,"), x0=520, y0=330, w=900, h=80, gap=150, dt=.5, lsize=34),
        Text("price cut again and again · TV ads", A(b, "The company cut its price again and again"), CX, 860, PM, 38, PAPER, "type", cps=45)], bg="grid", trans="fade", cam=(1.0, 1.03), header=H(b))
add(A(b, "Regulators had been asking questions"), [Text("NOVEMBER 2013", A(b, "In November 2013,"), CX, 200, PB, 50, GOLD, "type"),
        Card("FDA · WARNING LETTER", "To: 23andMe\nRe: Personal Genome Service\n\nStop marketing the health test.\nAccuracy not shown for its\nintended use.", A(b, "It sent 23andMe a warning letter"), CX, 580, w=1100, h=520, rot=-1.5, cps=50,
             stampt=A(b, "ordered it to stop marketing"), stamp_txt="STOP")], bg="black", trans="cut", cam=(1.0, 1.03), header="THE LETTER")
add(A(b, "Think about what a wrong answer means here."), [Text("WHAT A WRONG ANSWER MEANS", A(b, "Think about what a wrong answer"), CX, 200, AB, 56, PAPER, "fade"),
        Text("FALSE \u201cHIGH RISK\u201d", A(b, "a high risk for cancer,"), 520, 420, AB, 56, RED, "pop"), Text("surgery you\ndon't need", A(b, "you might seek surgery"), 520, 600, DM, 64, PAPER, "fade", align="center"),
        Text("FALSE \u201cLOW RISK\u201d", A(b, "you are low risk,"), 1400, 420, AB, 56, GOLD, "pop"), Text("skipping a screening\nthat could save you", A(b, "you might skip a screening"), 1400, 600, DM, 64, PAPER, "fade", align="center")],
    bg="grid", trans="whip", cam=(1.0, 1.03))
add(A(b, "The letter was a disaster"), [Pic("kit", A(b, "The letter was a disaster"), 560, 520, .8, "pop"), Text("ANCESTRY ONLY", A(b, "little more than ancestry."), 1340, 420, AB, 80, PAPER, "fade"),
        Text("~2 years", A(b, "For about two years,"), 1340, 580, DM, 90, GOLD, "fade"), Text("for new customers", A(b, "sell new customers"), 1340, 700, PM, 38, GREY, "type")], bg="black", trans="cut", cam=(1.0, 1.04))
add(A(b, "The company did not fight the agency."), [Text("NO FIGHT. STUDIES.", A(b, "The company did not fight the agency."), CX, 220, AB, 70, PAPER, "fade"),
        Timeline_(2012, 2018, A(b, "The company did not fight the agency."), [(2013, "WARNING LETTER", RED, A(b, "The company did not fight the agency.") + .3), (2015, "FIRST OK", GREEN, A(b, "In 2015, it got its first authorization,")), (2017, "HEALTH RISK REPORTS", GREEN, A(b, "In 2017, the FDA allowed it"))], y=560),
        Text("one disease at a time", A(b, "one disease at a time."), CX, 360, DM, 60, GOLD, "fade"),
        Text("2017 · first time the FDA allowed this direct to consumers", A(b, "the first time the agency had done that."), CX, 860, PM, 34, PAPER, "type", cps=50)], bg="grid", trans="whip", cam=(1.0, 1.03), header="THE COMEBACK")
add(A(b, "It looked like a comeback."), [Text("IT LOOKED LIKE A COMEBACK.", A(b, "It looked like a comeback."), CX, 380, DM, 80, GREEN, "fade"),
        Text("THE REAL PROBLEM\nWASN'T SCIENCE", A(b, "it had nothing to do with science."), CX, 620, AB, 80, RED, "pop", align="center")], bg="black", trans="cut", cam=(1.0, 1.07))

# ================= 3 · THE PRODUCT YOU ONLY BUY ONCE =================
b = "c3"; chapter(b)
add(A(b, "Here is the question every investor"), [Text("THE QUESTION", A(b, "Here is the question"), CX, 260, PB, 50, GOLD, "type"),
        Text("HOW MANY TIMES DO YOU\nNEED TO READ YOUR DNA?", A(b, "How many times do you need to read your DNA?"), CX, 480, AB, 76, PAPER, "fade", align="center"),
        Counter(0, 1, "{}", A(b, "for almost everyone, is once."), CX, 760, d=.6, size=220, color=RED)], bg="black", trans="fade", cam=(1.0, 1.05), header=H(b))
add(A(b, "Your genes do not change."), [Pic("helix", A(b, "Your genes do not change."), 360, 540, .6, "fade"), Text("YOUR GENES\nDON'T CHANGE", A(b, "Your genes do not change."), 360, 900, AB, 40, PAPER, "fade", align="center"),
        *[Pic("kit", A(b, "A family that buys a kit") + i * .2, 820 + i * 230, 460, .4, "pop") for i in range(4)],
        Text("ONE CHRISTMAS.", A(b, "for one Christmas"), 1170, 680, AB, 60, GOLD, "fade"), Text("THEN NEVER AGAIN.", A(b, "never needs the product again."), 1170, 790, AB, 60, RED, "fade")],
    bg="grid", trans="whip", cam=(1.0, 1.03))
add(A(b, "That is very different"), [Text("PAY EVERY MONTH", A(b, "pays again every month."), 520, 240, AB, 50, GREEN, "fade"),
        Pic("phone", A(b, "from a phone,"), 300, 520, .6, "pop"), Pic("play", A(b, "a streaming service"), 560, 520, .6, "pop"), Pic("clock", A(b, "or a coffee shop,"), 820, 520, .55, "pop"),
        Text("PAY ONCE", A(b, "That is very different"), 1440, 240, AB, 50, RED, "fade"), Pic("tube", A(b, "That is very different"), 1440, 560, .55, "pop"),
        Line([(960, 200), (960, 860)], A(b, "That is very different"), d=.6, color=DIM, w=4, dot=False)], bg="black", trans="cut", cam=(1.0, 1.03), header="TWO KINDS OF BUSINESS")
add(A(b, "For a few years, that problem"), [Text("THE DNA-KIT BOOM", A(b, "that problem was hidden by a boom."), CX, 220, AB, 70, GOLD, "pop"),
        Chart([1, 2, 3, 4, 5, 6, 7, 8], [1, 1.5, 2.5, 4.5, 7.5, 8, 6.5, 5], A(b, "Home DNA tests became"), box=(300, 320, 1500, 820), d=2.0, vmax=9, ysteps=1, vfmt="", peak=5, xticks=[],
              note="ILLUSTRATION · KIT DEMAND, NOT EXACT FIGURES"), Text("a hot holiday gift", A(b, "one of the hottest gifts in America,"), 1660, 400, DM, 46, PAPER, "fade")], bg="grid", trans="whip", cam=(1.0, 1.03))
add(A(b, "But a boom built on one-time purchases"), [Text("A BOOM WITH\nAN END DATE", A(b, "But a boom built on one-time purchases"), CX, 360, AB, 90, PAPER, "fade", align="center"),
        Text("everyone curious was already tested", A(b, "everyone who was curious has already been tested."), CX, 600, DM, 60, GOLD, "fade"),
        Text("kit sales slow → revenue slows", A(b, "When kit sales slowed,"), CX, 760, PM, 42, RED, "type")], bg="black", trans="cut", cam=(1.0, 1.05))
add(A(b, "The company tried to fix this"), [Text("THE FIX: A MEMBERSHIP", A(b, "The company tried to fix this"), CX, 200, AB, 60, PAPER, "fade"),
        Dots(100, A(b, "the more than fifteen million people"), 520, 320, 10, r=13, step=48, color=GREY, d=1.0, hi=4, hicol=GOLD),
        Text("15M+ SAMPLES", A(b, "the more than fifteen million people"), 1340, 420, AB, 70, PAPER, "fade"), Counter(0, 560, "~{}K", A(b, "around five hundred and sixty thousand members,"), 1340, 600, d=1.2, size=130, color=GOLD),
        Text("PREMIUM MEMBERS · MARCH 2025", A(b, "By March 2025,"), 1340, 720, PB, 32, GOLD, "type"), Text("each dot ≈ 150,000 customers", A(b, "a small fraction"), 520, 900, PM, 28, DIM, "fade")],
    bg="grid", trans="whip", cam=(1.0, 1.03), header="23ANDME PLUS")
add(A(b, "The company had collected a huge library"), [Pic("helix", A(b, "a huge library of DNA"), 600, 540, .6, "fade"), Text("A HUGE LIBRARY", A(b, "a huge library of DNA"), 1340, 400, AB, 70, PAPER, "fade"),
        Text("THE LIBRARY\nIS THE PRODUCT", A(b, "to see the library itself as the product."), 1340, 600, AB, 70, GOLD, "pop", align="center")], bg="black", trans="cut", cam=(1.0, 1.05))

# ================= 4 · SELLING THE SCIENCE =================
b = "c4"; chapter(b)
add(A(b, "From the beginning,"), [Text("\u201cWANT TO JOIN OUR RESEARCH?\u201d", A(b, "asked customers if they wanted to take part in research."), CX, 260, DM, 66, PAPER, "fade"),
        Text("YES", A(b, "A large majority said yes."), CX, 470, AB, 180, GREEN, "pop"), Text("one of the largest genetic research databases", A(b, "one of the largest genetic research databases"), CX, 680, PM, 38, PAPER, "type", cps=45),
        Pic("flask", A(b, "drug companies wanted to look inside."), CX, 860, .4, "pop")], bg="grid", trans="fade", cam=(1.0, 1.04), header=H(b))
add(A(b, "In July 2018,"), [Text("JULY 2018", A(b, "In July 2018,"), CX, 200, PB, 50, GOLD, "type"), Text("GLAXOSMITHKLINE", A(b, "GlaxoSmithKline,"), CX, 340, AB, 80, PAPER, "fade"),
        Counter(0, 300, "${}M", A(b, "three hundred million dollars"), CX, 540, d=1.4, size=200, color=GREEN), Text("INVESTED IN 23ANDME", A(b, "invest three hundred million dollars"), CX, 690, PB, 40, PAPER, "type"),
        Text("consenting customers' data → new drug targets", A(b, "to search for new drug targets,"), CX, 820, PM, 36, GREY, "type", cps=50)], bg="black", trans="cut", cam=(1.0, 1.03), header="THE DEAL")
add(A(b, "To Wojcicki, this was the real business plan."), [Text("THE REAL PLAN", A(b, "To Wojcicki, this was the real business plan."), CX, 200, AB, 64, GOLD, "fade"),
        Pic("kit", A(b, "Kits would bring in the data,"), 360, 540, .5, "pop"), Line([(520, 540), (720, 540)], A(b, "Kits would bring in the data,"), d=.5, color=GOLD, w=6),
        Pic("helix", A(b, "the data would lead to medicines"), 900, 540, .35, "pop"), Line([(1040, 540), (1240, 540)], A(b, "the data would lead to medicines"), d=.5, color=GOLD, w=6),
        Pic("pill", A(b, "medicines worth billions."), 1440, 540, .9, "pop"), Text("KITS", A(b, "Kits would bring in the data,"), 360, 780, AB, 44, PAPER, "fade"),
        Text("DATA", A(b, "the data would lead to medicines"), 900, 780, AB, 44, PAPER, "fade"), Text("MEDICINES", A(b, "medicines worth billions."), 1440, 780, AB, 44, GREEN, "fade")],
    bg="grid", trans="whip", cam=(1.0, 1.03))
add(A(b, "23andMe even built its own drug development unit"), [Pic("flask", A(b, "its own drug development unit"), 520, 520, .9, "pop"), Text("ITS OWN\nDRUG UNIT", A(b, "its own drug development unit"), 1340, 400, AB, 80, PAPER, "fade", align="center"),
        Text("incl. potential cancer drugs", A(b, "including potential cancer drugs,"), 1340, 600, PM, 38, GREY, "type"), Text("A BOLD BET", A(b, "It was a bold bet,"), 1340, 740, AB, 60, GOLD, "pop"),
        Text("AND AN EXPENSIVE ONE", A(b, "also a very expensive one."), 1340, 830, AB, 44, RED, "fade")], bg="black", trans="cut", cam=(1.0, 1.04))
add(A(b, "Developing a drug can take"), [Text("10+ YEARS", A(b, "more than a decade,"), 520, 420, AB, 120, GOLD, "pop"), Text("to develop one drug", A(b, "Developing a drug can take"), 520, 560, DM, 56, PAPER, "fade"),
        Text("MOST FAIL", A(b, "most candidates fail along the way."), 1400, 420, AB, 120, RED, "pop"), Text("along the way", A(b, "most candidates fail along the way."), 1400, 560, DM, 56, PAPER, "fade"),
        Text("paid for by a business that earns once per customer", A(b, "A business that earns money once per customer"), CX, 820, PM, 36, PAPER, "type", cps=50)], bg="grid", trans="whip", cam=(1.0, 1.04), header="THE MATH")
add(A(b, "In January 2022,"), [Text("JANUARY 2022", A(b, "In January 2022,"), CX, 240, PB, 50, GOLD, "type"), Text("+1 YEAR", A(b, "extended the deal for one more year,"), 640, 460, AB, 110, PAPER, "pop"),
        Counter(0, 50, "+${}M", A(b, "with an extra fifty million dollars."), 1300, 460, d=1.0, size=130, color=GREEN), Stamp("EXCLUSIVE DEAL ENDS", A(b, "the exclusive partnership ended."), CX, 700, 70, RED, -5),
        Text("an unusual place to find cash...", A(b, "it found an unusual place to get it."), CX, 880, DM, 54, GOLD, "fade")], bg="black", trans="cut", cam=(1.0, 1.05))

# ================= 5 · GOING PUBLIC =================
b = "c5"; chapter(b)
add(A(b, "In early 2021,"), [Text("EARLY 2021 · THE SPAC CRAZE", A(b, "In early 2021,"), CX, 200, PB, 46, GOLD, "type"),
        Box(260, 330, 860, 760, A(b, "A special purpose acquisition company is a shell"), outline=GREY, w=5), Text("SHELL\nCOMPANY", A(b, "is a shell that raises money"), 560, 470, AB, 54, PAPER, "fade", align="center"),
        Text("raises cash on\nthe stock market first", A(b, "raises money on the stock market first"), 560, 650, PM, 32, GREY, "type", align="center", cps=50),
        Line([(880, 545), (1080, 545)], A(b, "and then merges with a private company,"), d=.6, color=GOLD, w=8), Box(1100, 330, 1700, 760, A(b, "and then merges with a private company,"), outline=GOLD, w=5),
        Text("PRIVATE\nCOMPANY", A(b, "and then merges with a private company,"), 1400, 470, AB, 54, GOLD, "fade", align="center"),
        Text("public without a\ntraditional IPO", A(b, "without a traditional initial public offering."), 1400, 650, PM, 32, PAPER, "type", align="center", cps=50)], bg="grid", trans="fade", cam=(1.0, 1.03), header=H(b))
add(A(b, "In February 2021,"), [Text("FEBRUARY 2021", A(b, "In February 2021,"), CX, 220, PB, 50, GOLD, "type"), Text("SPAC backed by Richard Branson's Virgin Group", A(b, "backed by Richard Branson's Virgin Group."), CX, 340, PM, 38, PAPER, "type", cps=50),
        Counter(0, 3.5, "${}B", A(b, "three and a half billion dollars."), CX, 520, d=1.2, size=200, color=GOLD, dec=1), Text("DEAL VALUATION", A(b, "The deal valued the company"), CX, 680, PB, 40, PAPER, "type"),
        Text("JUNE 2021 · NASDAQ: ME", A(b, "In June, the shares started trading"), CX, 820, AB, 54, PAPER, "fade")], bg="black", trans="cut", cam=(1.0, 1.04), header="GOING PUBLIC")
add(A(b, "They jumped on the first day,"), [Chart([1, 2, 3, 4, 5, 6], [3.5, 4.2, 5.0, 5.9, 5.6, 5.2], A(b, "They jumped on the first day,"), box=(300, 300, 1400, 860), d=1.6, vmax=7, ysteps=7, vfmt="${:.0f}B", peak=3, xticks=[],
              note="ILLUSTRATION · MARKET VALUE AFTER THE LISTING, APPROXIMATE"),
        Counter(0, 6, "~${}B", A(b, "roughly six billion dollars."), 1660, 460, d=1.0, size=120, color=GREEN), Text("PEAK VALUE", A(b, "roughly six billion dollars."), 1660, 580, PB, 36, PAPER, "type")], bg="grid", trans="whip", cam=(1.0, 1.03))
add(A(b, "With that money, 23andMe went shopping."), [Text("SHOPPING", A(b, "went shopping."), CX, 200, AB, 80, GOLD, "pop"), Text("NOVEMBER 2021", A(b, "In November 2021,"), CX, 320, PB, 44, PAPER, "type"),
        Text("LEMONAID HEALTH", A(b, "Lemonaid Health,"), CX, 450, AB, 80, PAPER, "fade"), Text("online doctor & pharmacy", A(b, "an online doctor and pharmacy service,"), CX, 560, DM, 56, GREY, "fade"),
        Counter(0, 400, "~${}M", A(b, "for about four hundred million dollars,"), CX, 720, d=1.2, size=150, color=GOLD), Text("mostly paid in its own stock", A(b, "most of it paid in its own stock."), CX, 860, PM, 38, PAPER, "type")],
    bg="black", trans="cut", cam=(1.0, 1.03))
add(A(b, "The idea was to connect DNA results"), [Text("ON PAPER: FOUR BUSINESSES", A(b, "On paper, the company now had"), CX, 200, AB, 60, PAPER, "fade"),
        *[Pic(k, A(b, a), 360 + i * 400, 480, s, "pop") for i, (k, a, s) in enumerate([("kit", "a test,", .45), ("helix", "a research database,", .3), ("flask", "a drug pipeline", .55), ("phone", "a telehealth service.", .55)])],
        *[Text(w, A(b, a), 360 + i * 400, 720, AB, 40, PAPER, "fade") for i, (w, a) in enumerate([("TEST", "a test,"), ("DATABASE", "a research database,"), ("DRUGS", "a drug pipeline"), ("TELEHEALTH", "a telehealth service.")])],
        Text("all needed money · only one brought steady revenue", A(b, "four businesses that all needed money,"), CX, 860, PM, 36, RED, "type", cps=50)], bg="grid", trans="whip", cam=(1.0, 1.03))
add(A(b, "The company had never made an annual profit."), [Stamp("NEVER PROFITABLE", A(b, "The company had never made an annual profit."), CX, 300, 90, RED, -5),
        Text("rates rise · unprofitable companies fall out of favor", A(b, "Then interest rates rose,"), CX, 520, PM, 38, PAPER, "type", cps=50),
        Text("OCTOBER 2023", A(b, "in October 2023"), CX, 700, AB, 90, GOLD, "pop"), Text("something leaked", A(b, "had leaked."), CX, 840, DM, 64, RED, "fade")], bg="black", trans="cut", cam=(1.0, 1.05))

# ================= 6 · THE BREACH =================
b = "c6"; chapter(b)
add(A(b, "The attack did not start"), [Text("NOT GENIUS HACKERS", A(b, "did not start with genius hackers"), CX, 300, AB, 70, GREY, "fade"), Text("PASSWORDS.", A(b, "It started with passwords."), CX, 480, AB, 140, RED, "slam"),
        Pic("login", A(b, "It started with passwords."), CX, 780, .7, "slide_u")], bg="black", trans="fade", cam=(1.0, 1.05), header=H(b))
add(A(b, "Many people reuse the same password"), [Text("CREDENTIAL STUFFING", A(b, "This is called credential stuffing,"), CX, 200, AB, 70, GOLD, "pop"),
        Pic("login", A(b, "When one site is hacked,"), 380, 520, .45, "pop"), Text("site A leaks", A(b, "When one site is hacked,"), 380, 700, PM, 36, RED, "type"),
        *[Line([(560, 520), (1060 + i * 0, 380 + i * 140)], A(b, "try them everywhere else.") + i * .2, d=.5, color=RED, w=5) for i in range(3)],
        *[Pic("login", A(b, "try them everywhere else.") + i * .2, 1240, 380 + i * 140, .22, "pop") for i in range(3)],
        Text("same email + password, tried everywhere", A(b, "try them everywhere else."), CX, 900, PM, 36, PAPER, "type", cps=50)], bg="grid", trans="whip", cam=(1.0, 1.03), header="HOW IT WORKS")
add(A(b, "That alone would have been"), [Text("DNA RELATIVES", A(b, "a feature called DNA Relatives,"), CX, 200, AB, 80, TEAL, "pop"),
        Pic("person", A(b, "By getting into a relatively small number"), CX, 540, .5, "pop", col=RED),
        *[Pic("person", A(b, "information about millions of relatives.") + (i % 6) * .08, CX + 380 * math.cos(i * math.pi / 6), 540 + 260 * math.sin(i * math.pi / 6), .3, "pop", col=PAPER) for i in range(12)],
        Text("names · family trees · locations", A(b, "names, family trees and locations."), CX, 900, PM, 38, PAPER, "type")], bg="black", trans="cut", cam=(1.0, 1.03), header="THE MULTIPLIER")
add(A(b, "In December 2023,"), [Text("DECEMBER 2023", A(b, "In December 2023,"), CX, 220, PB, 50, GOLD, "type"), Counter(0, 6.9, "{}M", A(b, "about six point nine million people"), CX, 440, d=1.4, size=230, color=RED, dec=1),
        Text("PEOPLE'S DATA EXPOSED", A(b, "had been exposed."), CX, 600, AB, 54, PAPER, "fade"), Text("some lists offered for sale online", A(b, "Some of the stolen data was offered"), CX, 740, PM, 38, GREY, "type", cps=50),
        Text("including lists by ethnic background", A(b, "targeted people by their ethnic background."), CX, 820, PM, 38, RED, "type", cps=50)], bg="grid", trans="whip", cam=(1.0, 1.04))
add(A(b, "Customers were furious,"), [Text("FURIOUS", A(b, "Customers were furious,"), CX, 300, AB, 120, RED, "pop"), Text("the company suggested password\nrecyclers shared the blame", A(b, "when the company suggested"), CX, 520, DM, 60, PAPER, "fade", align="center"),
        Pic("gavel", A(b, "Lawsuits followed."), CX, 800, .5, "pop")], bg="black", trans="cut", cam=(1.0, 1.05))
add(A(b, "In 2024, 23andMe agreed"), [Counter(0, 30, "${}M", A(b, "a thirty million dollar settlement"), 560, 420, d=1.2, size=180, color=GOLD), Text("CLASS-ACTION SETTLEMENT", A(b, "of the class action,"), 560, 570, PB, 36, PAPER, "type"),
        Text("no admission of wrongdoing", A(b, "without admitting wrongdoing,"), 560, 660, PM, 34, GREY, "type"), Text("2FA: MANDATORY", A(b, "two-factor authentication mandatory."), 1400, 480, AB, 60, GREEN, "pop"),
        Pic("lock", A(b, "The money hurt,"), 1400, 760, .5, "pop")], bg="grid", trans="whip", cam=(1.0, 1.03), header="THE BILL")
add(A(b, "The company's whole pitch"), [Text("THE PITCH:", A(b, "The company's whole pitch"), CX, 300, PB, 50, GOLD, "type"), Text("\u201cYOUR MOST PERSONAL\nDATA IS SAFE WITH US\u201d", A(b, "your most personal data was safe with it."), CX, 480, AB, 70, PAPER, "fade", align="center"),
        Stamp("TRUST BROKEN", A(b, "After the breach,"), CX, 760, 90, RED, -6)], bg="black", trans="cut", cam=(1.0, 1.06))

# ================= 7 · THE EMPTY BOARDROOM =================
b = "c7"; chapter(b)
add(A(b, "By 2024, the numbers had become brutal."), [Text("FISCAL YEAR TO MARCH 2024", A(b, "For the fiscal year that ended in March 2024,"), CX, 200, PB, 44, GOLD, "type"),
        Bars([("NET LOSS · FY2023", 312, GREY, "-$312M"), ("NET LOSS · FY2024", 667, RED, "-$667M")], A(b, "a net loss of six hundred and sixty-seven million dollars,"), x0=520, y0=360, w=1000, h=100, gap=200, dt=.6, lsize=34),
        Text("more than double", A(b, "more than double the loss"), CX, 840, DM, 64, RED, "fade")], bg="grid", trans="fade", cam=(1.0, 1.03), header=H(b))
add(A(b, "The stock, which had traded above ten dollars"), [Counter(10, .9, "${}", A(b, "fell below one dollar."), 560, 440, d=1.6, size=200, color=RED, dec=2), Text("BELOW $1", A(b, "fell below one dollar."), 560, 600, AB, 60, PAPER, "fade"),
        Text("OCTOBER 2024", A(b, "the company did a one-for-twenty reverse split"), 1380, 340, PB, 44, GOLD, "type"), Text("1-FOR-20", A(b, "one-for-twenty reverse split"), 1380, 470, AB, 120, PAPER, "pop"),
        Text("REVERSE SPLIT", A(b, "reverse split"), 1380, 600, AB, 50, GOLD, "fade"), Text("to stay on the Nasdaq", A(b, "To avoid being kicked off the Nasdaq,"), 1380, 700, PM, 36, GREY, "type")], bg="black", trans="cut", cam=(1.0, 1.04))
add(A(b, "Wojcicki, who held most of the voting power,"), [Text("TAKE IT PRIVATE?", A(b, "proposed buying the company"), CX, 260, AB, 80, GOLD, "pop"),
        Text("founder held most of the voting power", A(b, "who held most of the voting power,"), CX, 400, PM, 40, PAPER, "type", cps=45),
        Text("independent directors: not happy with the terms", A(b, "The independent directors did not like the terms"), CX, 560, DM, 56, GREY, "fade")], bg="grid", trans="whip", cam=(1.0, 1.04))
add(A(b, "In September 2024, all seven"), [Text("SEPTEMBER 2024", A(b, "In September 2024,"), CX, 180, PB, 50, GOLD, "type"),
        *[Pic("chair", A(b, "all seven of them resigned") + i * .18, 300 + i * 220, 480, .55, "pop") for i in range(7)],
        Stamp("ALL 7 RESIGNED", A(b, "resigned at the same time,"), CX, 760, 90, RED, -5),
        Text("disagreed with the CEO on strategy", A(b, "publicly saying they disagreed"), CX, 900, PM, 36, PAPER, "type", cps=45)], bg="black", trans="cut", cam=(1.0, 1.03), header="THE WALKOUT")
add(A(b, "For more than a month,"), [Pic("chair", A(b, "For more than a month,"), CX, 480, 1.0, "fade", col=(150, 110, 80)), Text("A BOARD OF ONE", A(b, "the only member of the board."), CX, 820, AB, 80, PAPER, "pop")],
    bg="grid", trans="fade", cam=(1.0, 1.08))
add(A(b, "In November, the company cut"), [Counter(0, 40, "-{}%", A(b, "cut about forty percent of its workforce"), 560, 440, d=1.2, size=220, color=RED), Text("OF THE WORKFORCE", A(b, "of its workforce"), 560, 610, PB, 40, PAPER, "type"),
        Pic("flask", A(b, "shut down the drug development unit"), 1400, 440, .7, "pop", col=(80, 84, 94)), Text("DRUG UNIT: SHUT", A(b, "shut down the drug development unit"), 1400, 640, AB, 54, RED, "fade")],
    bg="black", trans="whip", cam=(1.0, 1.04), header="NOVEMBER 2024")
add(A(b, "Then, on March 23, 2025,"), [Text("MARCH 23, 2025", A(b, "Then, on March 23, 2025,"), CX, 220, AB, 100, PAPER, "pop"), Stamp("CHAPTER 11", A(b, "filed for Chapter 11 bankruptcy"), CX, 430, 130, RED, -6),
        Text("Missouri · plan: sell the company", A(b, "with a plan to sell itself."), CX, 600, PM, 40, PAPER, "type"),
        Text("founder steps down as CEO to bid as an outsider", A(b, "Wojcicki stepped down as chief executive,"), CX, 720, PM, 36, GREY, "type", cps=50)], bg="red", trans="flash", cam=(1.0, 1.05))
add(A(b, "That was the moment the attorneys general"), [Pic("tube", A(b, "That was the moment"), 460, 540, .75, "pop"), Text("WITHIN WEEKS", A(b, "Within weeks,"), 1300, 300, PB, 46, GOLD, "type"),
        Counter(0, 2, "~{}M", A(b, "close to two million customers"), 1300, 480, d=1.0, size=200, color=RED), Text("DELETION REQUESTS", A(b, "asked for their genetic data to be deleted."), 1300, 640, AB, 54, PAPER, "fade"),
        Text("per the company's interim CEO", A(b, "according to the company's interim chief executive,"), 1300, 740, PM, 32, DIM, "fade")], bg="grid", trans="whip", cam=(1.0, 1.04))

# ================= 8 · WHO GETS THE DNA =================
b = "end"; chapter(b)
add(A(b, "The auction turned into a fight"), [Pic("gavel", A(b, "The auction turned into a fight"), 480, 520, .9, "pop"), Text("THE AUCTION", A(b, "The auction turned into a fight"), 1320, 300, AB, 80, PAPER, "fade"),
        Text("one of the largest collections\nof human DNA ever assembled", A(b, "one of the largest collections of human DNA"), 1320, 500, DM, 54, GOLD, "fade", align="center")], bg="black", trans="fade", cam=(1.0, 1.04), header="FINAL RESULT · WHO GETS THE DNA")
add(A(b, "In May 2025,"), [Text("BIDDING · 2025", A(b, "In May 2025,"), CX, 200, PB, 46, GOLD, "type"),
        Bars([("REGENERON · MAY", 256, GREY, "$256M"), ("TTAM RESEARCH INSTITUTE", 305, GREEN, "$305M")], A(b, "won the first round"), x0=600, y0=360, w=900, h=100, gap=200, dt=1.6, lsize=32),
        Text("led by: ANNE WOJCICKI", A(b, "Its leader was Anne Wojcicki."), CX, 840, AB, 60, GOLD, "pop")], bg="grid", trans="whip", cam=(1.0, 1.03))
add(A(b, "The court approved the sale"), [Card("U.S. BANKRUPTCY COURT · E.D. MISSOURI", "Sale to TTAM: APPROVED (end of June)\n\nOpposed: 27 states + D.C.\nissue: customer data without consent", A(b, "The court approved the sale"), 760, 500, w=1100, h=420, rot=-1.5, cps=55),
        Text("JULY 14, 2025", A(b, "On July 14, 2025,"), 1560, 380, AB, 60, PAPER, "pop"), Stamp("CLOSED", A(b, "the deal closed."), 1560, 560, 80, GREEN, -8),
        Text("now: part of a nonprofit run by its founder", A(b, "continues as part of a nonprofit"), CX, 880, PM, 36, PAPER, "type", cps=50)], bg="black", trans="cut", cam=(1.0, 1.03))
add(A(b, "So here is the autopsy report."), [Card("AUTOPSY REPORT · CASE #006", "CAUSE OF DEATH:\na once-in-a-lifetime product,\nfunding a promise of something bigger", A(b, "So here is the autopsy report."), CX, 520, w=1300, h=440, rot=-1, cps=40)],
    bg="paper", trans="glitch", cam=(1.0, 1.04), header="CASE #006 · 23ANDME · THE VERDICT")
add(A(b, "Contributing factors:"), [Text("CONTRIBUTING FACTORS", A(b, "Contributing factors:"), CX, 200, PB, 50, GOLD, "type"),
        *[Text(w, A(b, a), CX, 330 + i * 110, AB, 50, c, "fade") for i, (w, a, c) in enumerate([("YEARS WITHOUT HEALTH APPROVAL", "years without approval", PAPER), ("AN UNAFFORDABLE DRUG PIPELINE", "a drug pipeline the company could not afford", PAPER),
            ("A VALUATION FROM A DIFFERENT ERA", "a stock market valuation", PAPER), ("A BREACH THAT BROKE TRUST", "a breach that broke the one thing", RED)])],
        Text("TRUST", A(b, "which was trust."), CX, 880, AB, 90, RED, "pop")], bg="black", trans="whip", cam=(1.0, 1.03))
add(A(b, "The lesson is uncomfortable."), [Text("THE LESSON", A(b, "The lesson is uncomfortable."), CX, 220, PB, 50, GOLD, "type"), Pic("helix", A(b, "something you cannot change,"), 360, 580, .5, "fade"),
        Text("When a company asks for\nsomething you can't change,", A(b, "When a company asks for something"), 1120, 440, DM, 64, PAPER, "fade", align="center"),
        Text("ASK WHAT HAPPENS\nIF IT FAILS", A(b, "ask what happens to it if the company fails."), 1120, 700, AB, 70, GOLD, "pop", align="center")], bg="grid", trans="cut", cam=(1.0, 1.04))
add(A(b, "Next time on Boardroom Autopsy,"), [Text("NEXT CASE", A(b, "Next time on Boardroom Autopsy,"), CX, 220, PB, 50, GOLD, "type"), Text("CASE #007", A(b, "the phone that presidents carried,"), CX, 380, AB, 140, PAPER, "pop"),
        Pic("phone", A(b, "the phone that presidents carried,"), 1560, 520, .8, "pop"), Text("the phone presidents carried", A(b, "the phone that presidents carried,"), CX, 560, DM, 60, PAPER, "fade"),
        Text("and laughed at the iPhone", A(b, "laughed at the iPhone."), CX, 660, DM, 60, GREY, "fade"), Text("BLACKBERRY", A(b, "BlackBerry is next."), CX, 820, AB, 120, GOLD, "pop")], bg="grid", trans="whip", cam=(1.0, 1.05))
t = TL.end("end") + .6
add(t, [Text("BOARDROOM AUTOPSY", t, CX, 440, AB, 130, PAPER, "fade"), Line([(560, 600), (800, 600), (840, 560), (880, 650), (920, 600), (1360, 600)], t, d=1.0, color=GREEN, w=8, dot=False),
        Text("SUBSCRIBE · OPEN THE NEXT CASE", t + .4, CX, 760, PB, 50, GOLD, "type"), Stamp("CASE CLOSED", t + 1.6, CX, 900, 70, RED, -6)], bg="grid", trans="glitch", cam=(1.0, 1.06))

# cena sem nada na tela por mais de 1 s: começa a cena quando o primeiro elemento entra (a cena anterior fica mais tempo)
for sc in E.SC:
    m = min(getattr(i, "t0", sc.t0) for i in sc.items)
    if m - sc.t0 > 1.0: sc.t0 = m - .3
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
