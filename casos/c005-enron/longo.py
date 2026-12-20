# Case #005 · Enron · vídeo longo (1920x1080)
# Estrutura própria: o caso vira um "manual" confidencial de quatro truques. Cada truque abre com a página do manual sendo
# revelada; depois vem a contagem final ("Twenty-four days") como um calendário que arranca folhas e o laudo da autópsia.
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../motor"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bae import *
import icons_enron  # noqa: F401

HERE = os.path.dirname(os.path.abspath(__file__))
BL = json.load(open(HERE + "/blocks.json")); TITLES = json.load(open(HERE + "/titles.json"))
ORDER = ["h0", "c1", "c2", "c3", "c4", "c5", "c6", "c7", "end"]
GAPS = {"c1": 4.6, **{c: 3.0 for c in ORDER[2:]}}
TL = Timeline(BL, HERE + "/audio", ORDER, gaps=GAPS, tail=6.0); A = TL.A
TICK = [("ENE", "$90.75 · AUG 2000", True), ("REVENUE 2000", "$101B", True), ("ENE", "$0.61 · NOV 28, 2001", False), ("RESTATED", "-$586M", False),
        ("CHAPTER 11", "$63.4B ASSETS", False), ("ARTHUR ANDERSEN", "GONE", False), ("SARBANES-OXLEY", "2002", True)]
E = Engine(case="CASE #005 · ENRON", ticker=TICK); add = E.add
CX = 960
TRICKS = {"c2": "COUNT TOMORROW'S MONEY TODAY", "c3": "THE MOVIE THAT NEVER PLAYED", "c4": "HIDE THE DEBT IN STAR WARS", "c5": "SELL THE CRISIS"}
FILES = {"c1": ("EXHIBIT A", "THE COMPANY"), "c6": ("EXHIBIT B", "THE COLLAPSE"), "c7": ("EXHIBIT C", "THE FALLOUT")}
def wrap(s, n=18):
    if len(s) <= n: return s
    w = s.split(); k = min(range(1, len(w)), key=lambda i: abs(len(" ".join(w[:i])) - len(s) / 2)); return " ".join(w[:k]) + "\n" + " ".join(w[k:])
def chapter(b):
    t = TL.START[b] - GAPS[b] + .1
    if b in TRICKS:
        n = int(b[1]) - 1
        rows = "\n".join((f"{i}. {TRICKS[k]}" if i <= n else f"{i}. ████████████████") for i, k in enumerate(["c2", "c3", "c4", "c5"], 1))
        add(t, [Card("THE ENRON PLAYBOOK · CONFIDENTIAL", rows, t + .05, 960, 700, w=1180, h=330, rot=1.2, cps=120),
                Text(f"TRICK {n}", t + .2, CX, 230, AB, 120, RED, "slam"), Text(wrap(TITLES[b].split(": ", 1)[1].capitalize(), 30), t + .5, CX, 400, DM, 70, PAPER, "fade", align="center")],
            bg="black", cam=(1.0, 1.05), trans="glitch" if n % 2 else "whip")
    else:
        ex, sub = FILES[b]
        add(t, [Text(ex, t + .1, CX, 330, PB, 54, GOLD, "type"), Text(wrap(TITLES[b], 22), t + .4, CX, 500, DM, 96, PAPER, "fade", align="center"),
                Line([(660, 660), (1260, 660)], t + .8, d=.8, color=RED, w=5, dot=False), Text(sub, t + 1.0, CX, 730, PB, 40, GREY, "type")],
            bg="grid", cam=(1.0, 1.04), trans="fade")
def H(b): return f"CASE #005 · ENRON · " + (f"TRICK {int(b[1]) - 1}" if b in TRICKS else FILES[b][0])

# ================= COLD OPEN =================
b = "h0"
add(0, [Text("FEBRUARY 2001", .2, CX, 220, PB, 54, GOLD, "type"), Pic("trophy", A(b, "Fortune magazine named"), CX, 520, 1.0, "pop"),
        Text("\u201cAMERICA'S MOST INNOVATIVE COMPANY\u201d", A(b, "America's most innovative company."), CX, 820, AB, 54, PAPER, "fade"),
        Text("6TH YEAR IN A ROW", A(b, "It was the sixth year in a row."), CX, 910, PB, 44, GOLD, "type")], bg="black", cam=(1.0, 1.1))
add(A(b, "The year before,"), [Text("REVENUE · 2000", A(b, "The year before,"), 520, 300, PB, 46, GOLD, "type"), Counter(0, 101, "${}B", A(b, "more than one hundred billion"), 520, 460, d=1.6, size=170, color=GREEN),
        Text("#7", A(b, "the seventh largest company"), 1400, 420, AB, 260, PAPER, "pop"), Text("LARGEST COMPANY IN THE U.S.", A(b, "the seventh largest company"), 1400, 620, PB, 36, PAPER, "type"),
        Text("ahead of IBM", A(b, "ahead of giants like IBM."), 1400, 700, DM, 56, GREY, "fade")], bg="grid", trans="whip", cam=(1.0, 1.04), header="AT THE TOP")
add(A(b, "Its stock had peaked"), [Chart([1997, 1998, 1999, 2000], [20, 25, 40, 90.75], A(b, "Its stock had peaked") - .2, box=(300, 300, 1400, 860), d=1.6, vmax=100, ysteps=4, vfmt="${:.0f}", peak=3, xticks=[1997, 2000],
              note="ENRON SHARE PRICE, APPROXIMATE TREND"), Counter(0, 90.75, "${}", A(b, "ninety dollars and seventy-five cents"), 1640, 420, d=1.2, size=110, color=GREEN, dec=2),
        Text("PEAK · AUG 2000", A(b, "ninety dollars and seventy-five cents"), 1640, 520, PB, 34, PAPER, "type")], bg="grid", trans="cut", cam=(1.0, 1.03))
add(A(b, "Business schools taught it."), [Text("business schools taught it", A(b, "Business schools taught it."), CX, 300, DM, 70, PAPER, "fade"),
        Text("politicians wanted the photo", A(b, "Politicians wanted"), CX, 420, DM, 70, PAPER, "fade"),
        Pic("stadium", A(b, "Houston's new baseball stadium"), CX, 700, .9, "slide_u"), Text("A BALLPARK WITH ITS NAME", A(b, "carried its name."), CX, 900, AB, 50, GOLD, "fade")], bg="paper", trans="fade", cam=(1.0, 1.05))
add(A(b, "Ten months after that award,"), [Text("10 MONTHS LATER", A(b, "Ten months after that award,"), CX, 220, PB, 50, GOLD, "type"), Text("DEC 2, 2001", A(b, "on the second of December,"), CX, 400, AB, 130, PAPER, "pop"),
        Stamp("BANKRUPT", A(b, "Enron filed for bankruptcy."), CX, 620, 140, RED, -8), Text("the largest in U.S. history (at the time)", A(b, "It was the largest corporate bankruptcy"), CX, 820, PM, 40, PAPER, "type", cps=45)],
    bg="black", trans="flash", cam=(1.0, 1.06))
add(A(b, "Its shares were worth less"), [Counter(90.75, 0.61, "${}", A(b, "Its shares were worth less"), 520, 440, d=1.6, size=170, color=RED, dec=2), Text("< $1 A SHARE", A(b, "less than a dollar."), 520, 600, AB, 60, PAPER, "fade"),
        Dots(100, A(b, "Thousands of employees"), 1060, 300, 10, r=12, step=56, color=PAPER, d=1.6, hi=60, hicol=RED),
        Text("jobs and retirement savings, the same week", A(b, "lost their retirement savings"), CX, 920, PM, 36, GREY, "type", cps=50)], bg="grid", trans="whip", cam=(1.0, 1.03), header="THE SAME YEAR")
add(A(b, "How does the most innovative"), [Text("HOW DOES THE MOST\nINNOVATIVE COMPANY IN AMERICA\nDISAPPEAR IN < 1 YEAR?", A(b, "How does the most innovative"), CX, 480, AB, 72, PAPER, "fade", align="center")],
    bg="black", trans="cut", cam=(1.0, 1.08))
add(A(b, "The short answer"), [Text("THE SHORT ANSWER", A(b, "The short answer"), CX, 260, PB, 46, GOLD, "type"), Text("the innovation was in", A(b, "a lot of the innovation"), CX, 440, DM, 70, PAPER, "fade"),
        Text("THE ACCOUNTING DEPARTMENT", A(b, "the accounting department."), CX, 580, AB, 84, RED, "pop")], bg="grid", trans="whip", cam=(1.0, 1.05))
add(A(b, "The long answer"), [Card("THE ENRON PLAYBOOK · CONFIDENTIAL", "1. ████████████████\n2. ████████████████\n3. ████████████████\n4. ████████████████", A(b, "It ran a playbook,"), 760, 560, w=1000, h=360, rot=-2, cps=120),
        Text("4 TRICKS", A(b, "the playbook had four tricks."), 1560, 480, AB, 120, GOLD, "pop"), Text("one by one", A(b, "go through them one by one."), 1560, 620, DM, 60, PAPER, "fade")],
    bg="black", trans="cut", cam=(1.0, 1.04), header="NOT ONE REASON")
t = TL.START["c1"] - GAPS["c1"] + .1
add(t, [Pic("tower", t + .1, CX, 330, .45, "pop"), Text("BOARDROOM AUTOPSY", t + .3, CX, 640, AB, 110, PAPER, "slam"), Text("CASE #005 · ENRON", t + .9, CX, 780, PB, 54, GOLD, "type", cps=34),
        Stamp("CASE OPEN", t + 2.4, 1560, 920, 60, RED, -8)], bg="grid", trans="glitch", cam=(1.0, 1.06))

# ================= EXHIBIT A · A PIPELINE WITH A BIGGER IDEA =================
b = "c1"; chapter(b)
add(A(b, "Enron started out"), [Text("1985", A(b, "In 1985,"), CX, 220, AB, 160, GOLD, "pop"),
        Text("HOUSTON NATURAL GAS", A(b, "Houston Natural Gas"), 520, 460, AB, 54, PAPER, "fade"), Text("+", A(b, "and InterNorth"), CX, 460, AB, 90, GOLD, "fade"), Text("INTERNORTH", A(b, "and InterNorth"), 1400, 460, AB, 54, PAPER, "fade"),
        Text("two regional pipeline companies · one merger", A(b, "two regional gas pipeline companies"), CX, 580, PM, 36, GREY, "type", cps=45), Pic("pipeline", A(b, "merged into one."), CX, 800, .9, "slide_l")],
    bg="grid", trans="fade", cam=(1.0, 1.04), header=H(b))
add(A(b, "The man in charge"), [Text("KENNETH LAY", A(b, "Kenneth Lay,"), 620, 400, AB, 100, PAPER, "fade"), Text("economist · Ph.D. · ex-government", A(b, "an economist with a doctorate"), 620, 520, PM, 38, GREY, "type", cps=45),
        Text("knew how to talk to Washington", A(b, "knew how to talk to Washington."), 620, 640, DM, 54, GOLD, "fade"), Pic("tower", A(b, "A few months later,"), 1500, 560, .7, "slide_u"),
        Text("ENRON", A(b, "picked a name: Enron."), 1500, 940, AB, 70, PAPER, "pop")], bg="black", trans="cut", cam=(1.0, 1.04))
add(A(b, "Its business was steel pipe"), [Pic("pipeline", A(b, "Its business was steel pipe"), CX, 380, 1.4, "fade"), Text("gas fields  →  cities & power plants", A(b, "from the fields where it was produced"), CX, 620, PB, 44, PAPER, "type", cps=40),
        Text("steady · regulated · a little boring", A(b, "It was steady, regulated"), CX, 760, DM, 64, GREY, "fade")], bg="grid", trans="whip", cam=(1.0, 1.05))
add(A(b, "Lay wanted something bigger."), [Text("SOMETHING BIGGER", A(b, "Lay wanted something bigger."), CX, 260, AB, 90, PAPER, "fade"),
        Text("DEREGULATION", A(b, "The energy business was being deregulated,"), CX, 420, AB, 80, GOLD, "pop"),
        Line([(400, 760), (700, 760), (800, 640), (900, 820), (1000, 600), (1100, 780), (1250, 560), (1500, 700)], A(b, "starting to float."), d=1.6, color=GREEN, w=7, dot=False),
        Text("prices start to float", A(b, "starting to float."), CX, 900, PM, 38, GREY, "type")], bg="black", trans="cut", cam=(1.0, 1.04))
add(A(b, "To take advantage of that,"), [Text("JEFFREY SKILLING", A(b, "named Jeffrey Skilling."), CX, 300, AB, 100, PAPER, "fade"), Text("young consultant · McKinsey", A(b, "a young consultant from McKinsey"), CX, 420, PM, 40, GREY, "type"),
        Text("a bold idea", A(b, "Skilling had a bold idea."), CX, 600, DM, 80, GOLD, "fade")], bg="grid", trans="whip", cam=(1.0, 1.05), header="THE NEW GUY")
add(A(b, "Instead of only moving gas,"), [Text("THE GAS BANK", A(b, "He called it the Gas Bank."), CX, 220, AB, 90, GOLD, "pop"),
        Text("PRODUCERS", A(b, "with producers on one side"), 360, 520, AB, 54, PAPER, "fade"), Box(700, 420, 1220, 620, A(b, "act like a bank for it."), outline=GOLD, w=6), Text("ENRON", A(b, "act like a bank for it."), CX, 520, AB, 70, GOLD, "fade"),
        Text("BUYERS", A(b, "and buyers on the other,"), 1560, 520, AB, 54, PAPER, "fade"),
        Line([(520, 520), (690, 520)], A(b, "long contracts") , d=.5, color=GREEN, w=6), Line([(1230, 520), (1400, 520)], A(b, "and buyers on the other,"), d=.5, color=GREEN, w=6),
        Text("lock prices for years · earn the difference", A(b, "lock in prices for years"), CX, 760, PM, 38, PAPER, "type", cps=45)], bg="grid", trans="cut", cam=(1.0, 1.03))
add(A(b, "It worked, and over the next decade"), [Text("A TRADING COMPANY", A(b, "a trading company"), CX, 240, AB, 80, PAPER, "fade"),
        *[Text(w, A(b, "Enron would later trade") + i * .35, 360 + i * 400, 480, AB, 52, c, "pop") for i, (w, c) in enumerate([("ELECTRICITY", GOLD), ("COAL", GREY), ("PAPER", PAPER), ("WEATHER", GREEN)])],
        Pic("pylon", A(b, "electricity, coal, paper,"), 360, 760, .45, "pop"), Pic("bulb", A(b, "even weather contracts."), 1560, 760, .5, "pop"),
        Text("like Wall Street trades stocks", A(b, "the way Wall Street bought and sold stocks."), CX, 760, DM, 54, PAPER, "fade")], bg="black", trans="whip", cam=(1.0, 1.03))
add(A(b, "The pipelines were still there,"), [Pic("pipeline", A(b, "The pipelines were still there,"), 520, 520, .8, "fade"), Text("pipes: still there", A(b, "The pipelines were still there,"), 520, 700, PM, 36, GREY, "type"),
        Text("bonuses\nstock price\nexcitement", A(b, "the excitement, the bonuses"), 1400, 480, DM, 64, GOLD, "fade", align="center"), Text("→ THE TRADERS", A(b, "now depended on the traders."), 1400, 700, AB, 56, PAPER, "fade"),
        Text("AND THE TRADERS DEPENDED ON ONE ACCOUNTING DECISION", A(b, "one accounting decision."), CX, 900, PB, 36, RED, "type", cps=50)], bg="grid", trans="cut", cam=(1.0, 1.04))

# ================= TRICK 1 · MARK-TO-MARKET =================
b = "c2"; chapter(b)
add(A(b, "When a normal company signs"), [Text("A NORMAL COMPANY", A(b, "When a normal company signs"), CX, 220, PB, 46, GOLD, "type"),
        Bars([(f"YEAR {i}", 10, GREEN, "$10M") for i in range(1, 6)], A(b, "books the profit a little at a time,"), x0=360, y0=330, w=400, h=56, gap=135, dt=.35, lsize=30),
        Text("profit booked as the\ncash comes in", A(b, "as the money actually comes in."), 1400, 560, DM, 64, PAPER, "fade", align="center")], bg="grid", trans="fade", cam=(1.0, 1.03), header=H(b))
add(A(b, "Skilling did not like that."), [Text("MARK-TO-MARKET", A(b, "a method called mark-to-market accounting."), CX, 300, AB, 110, GOLD, "pop"), Text("Skilling's preferred method", A(b, "Skilling did not like that."), CX, 450, PM, 40, GREY, "type")],
    bg="black", trans="cut", cam=(1.0, 1.07))
add(A(b, "Under mark-to-market,"), [Text("ENRON'S WAY", A(b, "Under mark-to-market,"), CX, 220, PB, 46, RED, "type"),
        Bars([("DAY ONE", 50, GOLD, "$50M (EST.)"), ("YEAR 2", 0.2, GREY, "$0"), ("YEAR 3", 0.2, GREY, "$0"), ("YEAR 4", 0.2, GREY, "$0"), ("YEAR 5", 0.2, GREY, "$0")],
             A(b, "you put that estimated profit on your books right away,"), x0=360, y0=330, w=760, h=56, gap=135, dt=.3, lsize=30),
        Text("all of it, on the day you sign", A(b, "on the day you sign."), 1500, 560, DM, 60, PAPER, "fade")], bg="grid", trans="whip", cam=(1.0, 1.03), header="ILLUSTRATION")
add(A(b, "Banks already used this method"), [Text("BANKS: stocks & bonds", A(b, "Banks already used this method"), 520, 360, AB, 54, GREEN, "fade"), Text("a market price every day", A(b, "a market price every day"), 520, 470, PM, 38, PAPER, "type"),
        Text("ENRON: 10-year energy deals", A(b, "Enron wanted to use it for long energy contracts,"), 1400, 360, AB, 54, RED, "fade"), Text("often NO market price", A(b, "often there was no market price at all."), 1400, 470, PM, 38, PAPER, "type"),
        Text("Enron's own people decided\nwhat the future was worth", A(b, "Enron's own people would decide"), CX, 760, DM, 70, GOLD, "fade", align="center")], bg="black", trans="cut", cam=(1.0, 1.04))
add(A(b, "In January 1992,"), [Card("SEC · JANUARY 1992", "Re: mark-to-market accounting\nEnron Gas Services\n\nStatus: ACCEPTED", A(b, "In January 1992,"), 760, 520, w=920, h=420, rot=-2, stampt=A(b, "It was legal."), stamp_txt="LEGAL"),
        Text("signed off by\nArthur Andersen", A(b, "Enron's accountants at Arthur Andersen"), 1540, 460, DM, 60, PAPER, "fade", align="center"), Text("ALSO DANGEROUS", A(b, "It was also dangerous."), 1540, 680, AB, 56, RED, "pop")],
    bg="grid", trans="whip", cam=(1.0, 1.03), header="THE APPROVAL")
add(A(b, "Think about what it does"), [Text("THE TREADMILL", A(b, "Think about what it does"), CX, 200, AB, 70, PAPER, "fade"),
        Bars([("YEAR 1 DEAL", 50, GOLD, "$50M"), ("YEAR 2 NEEDS", 80, GOLD, "$80M"), ("YEAR 3 NEEDS", 120, RED, "$120M")], A(b, "next year you start from zero again."), x0=420, y0=360, w=1000, h=90, gap=170, dt=.9, lsize=34),
        Text("bigger deal, then a bigger one", A(b, "you need an even bigger deal,"), CX, 900, DM, 56, GREY, "fade")], bg="grid", trans="cut", cam=(1.0, 1.03), header="ILLUSTRATION")
add(A(b, "And if your estimate turns out"), [Text("AND IF THE CASH\nNEVER SHOWS UP?", A(b, "And if your estimate turns out to be wrong,"), CX, 380, AB, 90, PAPER, "fade", align="center"),
        Text("the profit you reported vanishes", A(b, "the profit you already reported has vanished."), CX, 620, DM, 64, RED, "fade"), Text("nobody wanted to explain that", A(b, "nobody wanted to explain that."), CX, 760, PM, 40, GREY, "type")],
    bg="black", trans="whip", cam=(1.0, 1.06))
add(A(b, "So the estimates got more optimistic,"), [Line([(300, 820), (700, 720), (1100, 560), (1600, 300)], A(b, "So the estimates got more optimistic,"), d=1.6, color=GOLD, w=9), Text("ESTIMATES ↑", A(b, "So the estimates got more optimistic,"), 520, 300, AB, 70, GOLD, "fade"),
        Text("deals: stranger", A(b, "the deals got stranger."), 520, 420, DM, 60, PAPER, "fade"), Pic("film", A(b, "case number two on this channel."), 1450, 780, .7, "pop"),
        Text("REMEMBER CASE #002?", A(b, "case number two on this channel."), 1450, 950, PB, 38, GOLD, "type")], bg="grid", trans="cut", cam=(1.0, 1.04))

# ================= TRICK 2 · BRAVEHEART =================
b = "c3"; chapter(b)
add(A(b, "In July 2000,"), [Text("JULY 2000", A(b, "In July 2000,"), CX, 220, DM, 80, PAPER, "type", cps=20), Text("ENRON  ×  BLOCKBUSTER", A(b, "partnership with Blockbuster Video."), CX, 380, AB, 90, GOLD, "pop"),
        Text("20-YEAR PARTNERSHIP", A(b, "a twenty-year partnership"), CX, 500, PB, 46, PAPER, "type"), Pic("tv", A(b, "The idea sounded like the future."), CX, 760, .8, "slide_u")],
    bg="grid", trans="fade", cam=(1.0, 1.04), header=H(b))
add(A(b, "Enron had built a high-speed fiber network,"), [Pic("dish", A(b, "Enron had built a high-speed fiber network,"), 420, 540, .8, "pop"), Line([(640, 540), (1180, 540)], A(b, "stream movies directly into people's homes,"), d=1.0, color=GREEN, w=8),
        Pic("play", A(b, "on demand."), 1460, 540, .8, "pop"), Text("BLOCKBUSTER: THE MOVIES", A(b, "Blockbuster would supply the movies."), 520, 840, PB, 38, GOLD, "type"),
        Text("ENRON: THE PIPES", A(b, "Enron would supply the pipes."), 1400, 840, PB, 38, GOLD, "type"), Text("WALL STREET LOVED IT", A(b, "Wall Street loved it."), CX, 220, AB, 64, GREEN, "pop")],
    bg="black", trans="cut", cam=(1.0, 1.03), header="MOVIES ON DEMAND · 2000")
add(A(b, "There was only one problem."), [Text("ONE PROBLEM", A(b, "There was only one problem."), CX, 260, AB, 90, RED, "fade"), Text("the service barely existed", A(b, "The service barely existed."), CX, 400, DM, 70, PAPER, "fade"),
        Text("small test · a handful of cities\nSeattle · Portland", A(b, "It ran as a small test"), CX, 600, PM, 40, GREY, "type", cps=45, align="center"),
        Text("not enough films from the studios", A(b, "the studios never handed over enough films"), CX, 780, PM, 40, PAPER, "type", cps=45)], bg="grid", trans="whip", cam=(1.0, 1.05))
add(A(b, "Blockbuster walked away"), [Text("MARCH 2001", A(b, "Blockbuster walked away"), CX, 300, AB, 120, PAPER, "pop"), Stamp("DEAL OVER", A(b, "by March 2001,"), CX, 520, 110, RED, -6),
        Text("less than a year after the announcement", A(b, "less than a year after it was announced."), CX, 720, PM, 40, GREY, "type", cps=45)], bg="black", trans="cut", cam=(1.0, 1.06))
add(A(b, "But by then,"), [Text("BUT ENRON HAD\nALREADY COUNTED THE MONEY", A(b, "Enron had already counted the money."), CX, 300, AB, 70, GOLD, "fade", align="center"),
        Pic("shell", A(b, "Inside the company,"), 600, 700, .8, "pop"), Text("PROJECT\nBRAVEHEART", A(b, "Project Braveheart."), 1300, 700, AB, 90, PAPER, "pop", align="center")],
    bg="grid", trans="whip", cam=(1.0, 1.04), header="THE SIDE PARTNERSHIP")
add(A(b, "A Canadian bank, CIBC,"), [Card("PROJECT BRAVEHEART · TERMS", "INVESTOR ....... CIBC (Canada)\nGETS .......... share of expected\n                future earnings\n\nSIDE PROMISE .. money back if\n                things go wrong", A(b, "A Canadian bank, CIBC,"), 760, 540, w=1000, h=500, rot=-1.5,
        stampt=A(b, "Enron quietly promised the bank"), stamp_txt="NO REAL RISK"), Text("per later court reports", A(b, "according to later court reports,"), 1560, 900, PM, 30, DIM, "fade")], bg="grid", trans="cut", cam=(1.0, 1.03))
add(A(b, "Using mark-to-market,"), [Text("PROFIT BOOKED · LATE 2000 – EARLY 2001", A(b, "Using mark-to-market,"), CX, 220, PB, 42, GOLD, "type"), Counter(0, 111, "${}M", A(b, "about one hundred and eleven million dollars"), CX, 440, d=1.6, size=220, color=GREEN),
        Text("REAL REVENUE:", A(b, "Prosecutors later said"), 760, 720, AB, 64, PAPER, "fade"), Counter(0, 0, "${}", A(b, "no real revenue at all."), 1260, 720, d=.3, size=110, color=RED),
        Text("according to prosecutors", A(b, "Prosecutors later said"), CX, 840, PM, 34, GREY, "type")], bg="black", trans="whip", cam=(1.0, 1.04))
add(A(b, "Think about that for a second."), [Pic("tv", A(b, "Think about that for a second."), 520, 520, .8, "pop"), Text("KILLED BY\nSTREAMING", A(b, "would one day be killed by streaming,"), 520, 800, AB, 50, RED, "fade", align="center"),
        Pic("play", A(b, "signed a streaming deal with Enron,"), 1400, 520, .8, "pop"), Text("THE ONLY PART\nTHAT WORKED:", A(b, "the only part of it that ever really worked"), 1400, 780, AB, 44, PAPER, "fade", align="center"),
        Text("the profit on Enron's books", A(b, "was the profit on Enron's books."), 1400, 900, DM, 48, GOLD, "fade")], bg="paper", trans="fade", cam=(1.0, 1.04))
add(A(b, "That deal was not unusual."), [Text("NOT UNUSUAL.", A(b, "That deal was not unusual."), CX, 360, DM, 100, GREY, "fade"), Text("IT WAS THE SYSTEM.", A(b, "It was the system."), CX, 520, AB, 110, PAPER, "pop"),
        Text("and the system needed a place to hide things", A(b, "And the system needed somewhere to hide"), CX, 720, PM, 40, GOLD, "type", cps=45)], bg="black", trans="cut", cam=(1.0, 1.07))

# ================= TRICK 3 · SPECIAL PURPOSE ENTITIES =================
b = "c4"; chapter(b)
add(A(b, "Here is the rule"), [Text("THE RULE", A(b, "Here is the rule"), CX, 200, PB, 50, GOLD, "type"),
        Box(220, 320, 860, 820, A(b, "a company could move assets and debt"), outline=PAPER, w=5), Text("ENRON", A(b, "a company could move assets and debt"), 540, 380, AB, 54, PAPER, "fade"),
        Box(1060, 320, 1700, 820, A(b, "called a special purpose entity,"), outline=GOLD, w=5), Text("PARTNERSHIP", A(b, "called a special purpose entity,"), 1380, 380, AB, 54, GOLD, "fade"),
        Text("DEBT", A(b, "move assets and debt") + .5, 540, 580, AB, 90, RED, "pop"), Line([(700, 580), (1200, 580)], A(b, "keep them off its own balance sheet,"), d=.8, color=RED, w=8),
        Text("off the balance sheet", A(b, "keep them off its own balance sheet,"), CX, 900, PM, 38, PAPER, "type")], bg="grid", trans="fade", cam=(1.0, 1.03), header=H(b))
add(A(b, "as long as at least three percent"), [Counter(0, 3, "{}%", A(b, "three percent of that partnership's money"), CX, 400, d=1.0, size=300, color=GOLD), Text("FROM A TRULY INDEPENDENT INVESTOR", A(b, "a truly independent outside investor."), CX, 620, PB, 44, PAPER, "type"),
        Text("find one, and the debt disappears", A(b, "the debt disappears from your books."), CX, 760, DM, 64, RED, "fade")], bg="black", trans="cut", cam=(1.0, 1.05), header="THE 3% RULE")
add(A(b, "The man in charge of finding them"), [Text("ANDREW FASTOW", A(b, "Andrew Fastow."), CX, 320, AB, 110, PAPER, "fade"), Text("CHIEF FINANCIAL OFFICER", A(b, "chief financial officer,"), CX, 450, PB, 44, GOLD, "type"),
        *[Pic("shell", A(b, "Fastow built dozens") + i * .15, 360 + (i % 8) * 170, 680 + (i // 8) * 170, .3, "pop") for i in range(16)]],
    bg="grid", trans="whip", cam=(1.0, 1.03), header="THE ARCHITECT")
add(A(b, "names from Star Wars."), [Text("THE STAR WARS FILES", A(b, "names from Star Wars."), CX, 220, AB, 80, GOLD, "pop"),
        Card("ENTITY", "JEDI", A(b, "There was a joint venture called JEDI."), 560, 560, w=560, h=300, rot=-3, cps=60),
        Text("joint venture", A(b, "There was a joint venture called JEDI."), 560, 780, PM, 36, GREY, "type"),
        Text("1997", A(b, "In 1997,"), 1380, 380, AB, 120, GOLD, "pop"), Text("buy out a California\npension fund", A(b, "a California pension fund,"), 1380, 560, DM, 56, PAPER, "fade", align="center")],
    bg="black", trans="cut", cam=(1.0, 1.04))
add(A(b, "named it Chewco,"), [Card("ENTITY", "CHEWCO", A(b, "named it Chewco,"), 640, 480, w=700, h=300, rot=2, cps=60), Text("after Chewbacca", A(b, "after Chewbacca."), 640, 700, DM, 60, GOLD, "fade"),
        Text("\u201cINDEPENDENT\u201d?", A(b, "Chewco was supposed to be independent."), 1420, 380, AB, 70, PAPER, "fade"),
        Text("run by one of\nFastow's employees", A(b, "It was managed by one of Fastow's own employees,"), 1420, 560, PM, 40, PAPER, "type", align="center", cps=45),
        Stamp("NOT INDEPENDENT", A(b, "was not really independent at all."), 1420, 800, 64, RED, -8)], bg="grid", trans="whip", cam=(1.0, 1.03))
add(A(b, "Then came partnerships called LJM,"), [Card("ENTITY", "LJM", A(b, "Then came partnerships called LJM,"), 560, 440, w=560, h=280, rot=-2, cps=60),
        Text("initials of his wife\nand two sons", A(b, "named after the initials"), 560, 680, DM, 54, PAPER, "fade", align="center"),
        Text("RUN BY:", A(b, "and Fastow himself ran them,"), 1380, 300, PB, 44, GOLD, "type"), Text("FASTOW", A(b, "and Fastow himself ran them,"), 1380, 400, AB, 90, PAPER, "pop"),
        Text("ENRON'S CFO:", A(b, "while also being Enron's chief financial officer."), 1380, 540, PB, 44, GOLD, "type"), Text("FASTOW", A(b, "while also being Enron's chief financial officer."), 1380, 640, AB, 90, PAPER, "pop"),
        Text("negotiating with himself", A(b, "He was negotiating with himself,"), 1380, 800, DM, 56, RED, "fade")], bg="black", trans="cut", cam=(1.0, 1.03), header="BOTH SIDES OF THE TABLE")
add(A(b, "Enron's own later filings"), [Counter(0, 30, "${}M+", A(b, "more than thirty million dollars"), CX, 440, d=1.6, size=230, color=GOLD), Text("PAID TO FASTOW FOR MANAGING THEM", A(b, "from managing them."), CX, 640, PB, 42, PAPER, "type"),
        Text("source: Enron's own SEC filings", A(b, "Enron's own later filings"), CX, 740, PM, 32, DIM, "fade")], bg="grid", trans="whip", cam=(1.0, 1.05))
add(A(b, "Finally, there were the Raptors."), [Card("ENTITY", "THE RAPTORS", A(b, "Finally, there were the Raptors."), 640, 420, w=760, h=280, rot=-2, cps=60),
        Text("meant to protect Enron\nagainst investment losses", A(b, "These were vehicles meant to protect"), 640, 660, PM, 38, PAPER, "type", align="center", cps=45),
        Text("FUNDED WITH:", A(b, "But they were funded largely"), 1420, 380, PB, 44, GOLD, "type"), Text("ENRON'S\nOWN STOCK", A(b, "with Enron's own stock."), 1420, 540, AB, 80, RED, "pop", align="center")],
    bg="grid", trans="cut", cam=(1.0, 1.03))
add(A(b, "Picture buying insurance"), [Pic("tower", A(b, "Picture buying insurance"), 480, 520, .5, "pop"),
        Text("insured by...", A(b, "from a company whose only money"), CX, 520, DM, 56, PAPER, "fade"), Pic("keys", A(b, "a stack of your own house keys."), 1440, 520, 1.0, "pop"),
        Text("STOCK UP: BALANCED", A(b, "As long as Enron's stock kept rising,"), 520, 820, AB, 50, GREEN, "fade"), Text("STOCK DOWN: COLLAPSE", A(b, "If the stock fell,"), 1400, 820, AB, 50, RED, "fade")],
    bg="black", trans="whip", cam=(1.0, 1.04), header="THE CATCH")

# ================= TRICK 4 · CALIFORNIA =================
b = "c5"; chapter(b)
add(A(b, "The fourth trick"), [Text("NOT AN ACCOUNTING OFFICE.", A(b, "did not happen in an accounting office."), CX, 380, DM, 80, GREY, "fade"), Text("A TRADING FLOOR.", A(b, "It happened on a trading floor."), CX, 540, AB, 110, PAPER, "pop")],
    bg="black", trans="cut", cam=(1.0, 1.07), header=H(b))
add(A(b, "In 2000 and 2001,"), [Text("CALIFORNIA · 2000–2001", A(b, "California suffered an electricity crisis."), CX, 220, AB, 70, PAPER, "fade"),
        Chart([1, 2, 3, 4, 5, 6, 7], [1, 1, 1.2, 2.5, 5, 8, 4], A(b, "prices jumped to many times"), box=(320, 320, 1400, 820), d=1.8, vmax=9, ysteps=1, vfmt="", peak=5, xticks=[1, 7], note="ILLUSTRATION · WHOLESALE POWER PRICE, NOT EXACT FIGURES"),
        Text("tight supply\npartial deregulation", A(b, "partly deregulated its power market,"), 1660, 460, PM, 34, GREY, "type", align="center")], bg="grid", trans="whip", cam=(1.0, 1.03), header="THE CRISIS")
add(A(b, "There were rolling blackouts."), [Pic("bulb", A(b, "There were rolling blackouts."), 600, 520, 1.0, "pop", col=(60, 64, 74)), Text("ROLLING\nBLACKOUTS", A(b, "There were rolling blackouts."), 1360, 440, AB, 90, PAPER, "fade", align="center"),
        Text("hospitals · traffic lights", A(b, "Hospitals and traffic lights went dark."), 1360, 640, PM, 40, GREY, "type")], bg="black", trans="cut", cam=(1.0, 1.05))
add(A(b, "Enron's traders saw the chaos"), [Text("AN OPPORTUNITY", A(b, "saw the chaos as an opportunity."), CX, 240, AB, 90, GOLD, "pop"),
        Card("ENRON LEGAL MEMO · DECEMBER 2000", "Trading strategies (code names):\n\n  · DEATH STAR\n  · GET SHORTY\n  · RICOCHET", A(b, "Internal memos written"), 960, 640, w=1000, h=440, rot=-1.5, cps=50)],
    bg="grid", trans="whip", cam=(1.0, 1.03), header="THE MEMOS")
add(A(b, "One was called Death Star."), [Text("DEATH STAR", A(b, "One was called Death Star."), CX, 240, AB, 110, RED, "slam"), Pic("pylon", A(b, "scheduling power transmission"), 420, 640, .7, "pop"),
        Text("paid for \u201crelieving congestion\u201d\nwithout moving power anywhere useful", A(b, "created the appearance of relieving congestion,"), 1160, 640, PM, 38, PAPER, "type", align="center", cps=55)],
    bg="black", trans="cut", cam=(1.0, 1.04))
add(A(b, "Another was Get Shorty,"), [Text("GET SHORTY", A(b, "Another was Get Shorty,"), 520, 320, AB, 80, GOLD, "pop"), Text("selling backup power\nit didn't have", A(b, "selling backup power"), 520, 500, PM, 40, PAPER, "type", align="center", cps=45),
        Text("RICOCHET", A(b, "Another, Ricochet,"), 1400, 320, AB, 80, GOLD, "pop"), Text("out of state and back in,\naround price limits", A(b, "sent power out of the state"), 1400, 500, PM, 40, PAPER, "type", align="center", cps=45),
        Line([(1180, 760), (1600, 760), (1600, 840), (1180, 840)], A(b, "and back in again"), d=1.2, color=RED, w=7)], bg="grid", trans="whip", cam=(1.0, 1.03))
add(A(b, "Years later, recordings"), [Pic("tape", A(b, "Years later, recordings"), CX, 420, 1.2, "pop"), Text("\u201cGrandma Millie\u201d", A(b, "a so-called Grandma Millie"), CX, 700, DM, 90, PAPER, "fade"),
        Text("traders joking about overcharging Californians", A(b, "being overcharged for power,"), CX, 820, PM, 38, GREY, "type", cps=45)], bg="black", trans="cut", cam=(1.0, 1.06), header="THE TAPES")
add(A(b, "Enron's executives blamed"), [Text("ENRON'S DEFENSE:", A(b, "Enron's executives blamed"), CX, 260, PB, 46, GOLD, "type"), Text("a badly designed market", A(b, "California's badly designed market,"), CX, 400, DM, 76, PAPER, "fade"),
        Text("(it really was)", A(b, "the market really was badly designed."), CX, 500, PM, 40, GREY, "type"),
        Text("INNOVATOR", A(b, "Enron was no longer a clever innovator."), 560, 720, AB, 80, GREY, "fade"), Line([(380, 720), (740, 720)], A(b, "Enron was no longer a clever innovator.") + .6, d=.4, color=RED, w=10, dot=False),
        Text("PROFITED IN\nTHE DARK", A(b, "profited while people sat in the dark."), 1380, 720, AB, 64, RED, "fade", align="center")], bg="grid", trans="whip", cam=(1.0, 1.03))
add(A(b, "And while the traders were celebrating,"), [Card("THE ENRON PLAYBOOK · CONFIDENTIAL", "1. COUNT TOMORROW'S MONEY TODAY\n2. THE MOVIE THAT NEVER PLAYED\n3. HIDE THE DEBT IN STAR WARS\n4. SELL THE CRISIS", A(b, "And while the traders were celebrating,"), CX, 480, w=1100, h=360, rot=1, typed=False,
        stampt=A(b, "were starting to come apart."), stamp_txt="COMING APART")], bg="black", trans="cut", cam=(1.0, 1.05))

# ================= EXHIBIT B · TWENTY-FOUR DAYS =================
b = "c6"; chapter(b)
add(A(b, "In February 2001,"), [Text("FEB 2001", A(b, "In February 2001,"), 520, 300, AB, 130, GOLD, "pop"), Text("SKILLING BECOMES CEO", A(b, "finally became Enron's chief executive."), 520, 450, AB, 50, PAPER, "fade"),
        Text("AUG 14, 2001", A(b, "On August fourteenth,"), 1400, 300, AB, 110, RED, "pop"), Text("RESIGNS", A(b, "he resigned,"), 1400, 450, AB, 60, PAPER, "fade"), Text("\u201cpersonal reasons\u201d", A(b, "citing personal reasons."), 1400, 540, DM, 54, GREY, "fade"),
        Text("~6 MONTHS", A(b, "He lasted about six months."), CX, 780, AB, 80, PAPER, "fade")], bg="grid", trans="fade", cam=(1.0, 1.03), header=H(b))
add(A(b, "Inside the company,"), [Card("ANONYMOUS LETTER TO KEN LAY · AUGUST 2001", "\"I am incredibly nervous that we\nwill implode in a wave of\naccounting scandals.\"", A(b, "wrote an anonymous letter"), 860, 480, w=1240, h=380, rot=-1.5),
        Text("Sherron Watkins · vice president", A(b, "Sherron Watkins,"), 860, 760, PM, 40, PAPER, "type"), Text("Lay is back as CEO", A(b, "who had returned as CEO."), 860, 840, PM, 34, GREY, "type")], bg="black", trans="cut", cam=(1.0, 1.03), header="THE WARNING")
add(A(b, "Lay ordered a review."), [Text("LAY ORDERS A REVIEW", A(b, "Lay ordered a review."), CX, 300, AB, 70, PAPER, "fade"), Text("LATE SEPTEMBER, TO EMPLOYEES:", A(b, "In late September,"), CX, 480, PB, 40, GOLD, "type"),
        Text("\u201can incredible bargain\u201d", A(b, "the stock was an incredible bargain."), CX, 620, DM, 100, GREEN, "fade")], bg="grid", trans="whip", cam=(1.0, 1.05))
add(A(b, "Then the dominoes started to fall."), [Text("OCT 16", A(b, "On October sixteenth,"), 360, 260, AB, 90, RED, "pop"), Counter(0, 618, "-${}M", A(b, "six hundred and eighteen million dollars,"), CX, 420, d=1.4, size=180, color=RED),
        Text("QUARTERLY LOSS · ~$1B IN CHARGES", A(b, "driven by about a billion dollars in charges."), CX, 560, PB, 40, PAPER, "type"),
        Counter(0, 1.2, "-${}B", A(b, "a one point two billion dollar reduction"), CX, 740, d=1.2, size=120, color=GOLD, dec=1), Text("SHAREHOLDER EQUITY · TIED TO THE CFO'S PARTNERSHIPS", A(b, "tied to the partnerships run by its own CFO."), CX, 850, PB, 32, PAPER, "type", cps=50)],
    bg="red", trans="cut", cam=(1.0, 1.03), header="THE DOMINOES")
add(A(b, "Days later, the SEC"), [Text("SEC INQUIRY", A(b, "Days later, the SEC opened an inquiry."), 520, 380, AB, 80, PAPER, "pop"), Text("FASTOW OUT", A(b, "Fastow was replaced."), 1400, 380, AB, 80, RED, "pop"),
        Text("RETIREMENT ACCOUNTS FROZEN", A(b, "froze employees' accounts for weeks"), CX, 640, AB, 64, GOLD, "fade"), Text("while the stock kept falling", A(b, "while the stock kept falling."), CX, 760, DM, 56, PAPER, "fade")],
    bg="grid", trans="whip", cam=(1.0, 1.04))
add(A(b, "On November eighth,"), [Text("NOV 8", A(b, "On November eighth,"), CX, 220, AB, 110, RED, "pop"), Card("RESTATEMENT · 1997–2001", "Profits overstated ...... $586M\nDebt ................. billions higher", A(b, "overstated its profits"), CX, 560, w=1100, h=280, rot=-1),
        Text("THE COUNTDOWN STARTS", A(b, "its debt was billions higher than reported."), CX, 860, PB, 44, GOLD, "type")], bg="black", trans="cut", cam=(1.0, 1.04))
add(A(b, "A smaller rival, Dynegy,"), [Text("DYNEGY TO THE RESCUE", A(b, "A smaller rival, Dynegy,"), CX, 260, AB, 80, GREEN, "fade"), Text("NOV 28: DYNEGY WALKS AWAY", A(b, "On November twenty-eighth, Dynegy walked away."), CX, 420, AB, 70, RED, "pop"),
        Stamp("JUNK", A(b, "cut Enron's debt to junk,"), 520, 680, 110, RED, -8), Counter(90.75, 0.61, "${}", A(b, "the stock fell to sixty-one cents."), 1400, 680, d=1.4, size=160, color=RED, dec=2)],
    bg="grid", trans="whip", cam=(1.0, 1.03))
add(A(b, "Four days later,"), [Text("DECEMBER 2, 2001", A(b, "on December second, 2001,"), CX, 220, DM, 80, PAPER, "type", cps=24), Stamp("CHAPTER 11", A(b, "Enron filed for bankruptcy,"), CX, 420, 130, RED, -6),
        Counter(0, 63.4, "${}B+", A(b, "more than sixty-three billion dollars"), CX, 650, d=1.4, size=150, color=PAPER, dec=1), Text("IN ASSETS", A(b, "in assets."), CX, 780, PB, 40, GOLD, "type")],
    bg="black", trans="flash", cam=(1.0, 1.05))
add(A(b, "From the restatement to the filing,"), [Text("NOV 8  →  DEC 2", A(b, "From the restatement to the filing,"), CX, 260, PB, 54, GOLD, "type"), Counter(0, 24, "{}", A(b, "just twenty-four days."), CX, 500, d=1.6, size=320, color=RED),
        Text("DAYS", A(b, "just twenty-four days."), CX, 700, AB, 80, PAPER, "fade")], bg="grid", trans="whip", cam=(1.0, 1.05))
add(A(b, "Thousands of employees were let go"), [Dots(200, A(b, "Thousands of employees were let go"), 360, 280, 20, r=11, step=60, color=PAPER, d=1.6, hi=120, hicol=RED),
        Text("MORE THAN HALF OF THE 401(k) PLAN\nWAS IN ENRON STOCK", A(b, "More than half of the money"), CX, 960 - 60, AB, 48, GOLD, "fade", align="center"),
        Stamp("GONE", A(b, "Most of it was simply gone."), 1640, 640, 100, RED, -8)], bg="black", trans="cut", cam=(1.0, 1.03), header="THE EMPLOYEES")

# ================= EXHIBIT C · THE AUTOPSY REPORT =================
b = "c7"; chapter(b)
add(A(b, "The collapse did not stop with Enron."), [Text("ARTHUR ANDERSEN", A(b, "Its auditor, Arthur Andersen,"), CX, 260, AB, 100, PAPER, "fade"), Text("one of the five largest accounting firms", A(b, "one of the five largest"), CX, 380, PM, 40, GREY, "type", cps=45),
        Pic("shredder", A(b, "shredding Enron documents."), CX, 720, .9, "slide_u")], bg="grid", trans="fade", cam=(1.0, 1.04), header=H(b))
add(A(b, "In June 2002,"), [Text("JUNE 2002", A(b, "In June 2002,"), 520, 300, AB, 100, RED, "pop"), Pic("gavel", A(b, "a jury convicted the firm"), 520, 540, .8, "pop"), Text("GUILTY · OBSTRUCTION", A(b, "of obstructing justice."), 520, 760, AB, 44, PAPER, "fade"),
        Text("2005", A(b, "Three years later,"), 1400, 300, AB, 100, GREEN, "pop"), Text("SUPREME COURT:\nOVERTURNED, 9–0", A(b, "the Supreme Court unanimously overturned"), 1400, 500, AB, 50, PAPER, "fade", align="center"),
        Text("faulty jury instructions", A(b, "because of faulty instructions to the jury."), 1400, 660, PM, 36, GREY, "type")], bg="black", trans="cut", cam=(1.0, 1.03))
add(A(b, "It made no difference."), [Text("IT MADE NO DIFFERENCE", A(b, "It made no difference."), CX, 240, AB, 80, PAPER, "fade"), Counter(0, 85, "~{},000", A(b, "about eighty-five thousand people"), CX, 460, d=1.6, size=170, color=GOLD),
        Text("PEOPLE WORLDWIDE", A(b, "about eighty-five thousand people"), CX, 600, PB, 40, PAPER, "type"), Stamp("CEASED TO EXIST", A(b, "had effectively ceased to exist."), CX, 790, 80, RED, -6)],
    bg="grid", trans="whip", cam=(1.0, 1.04))
add(A(b, "In Washington,"), [Card("PUBLIC LAW · 2002", "SARBANES-OXLEY ACT\n\n· CEOs personally certify the books\n· much tighter rules for auditors", A(b, "the Sarbanes-Oxley Act in 2002."), 820, 520, w=1100, h=440, rot=-1.5),
        Text("the paperwork companies\nstill complain about", A(b, "A lot of the paperwork"), 1600, 820, DM, 44, GOLD, "fade", align="center")], bg="paper", trans="fade", cam=(1.0, 1.03), header="THE NEW RULES")
add(A(b, "Then came the trials."), [Text("THE TRIALS", A(b, "Then came the trials."), CX, 200, AB, 80, PAPER, "fade"),
        Text("FASTOW", A(b, "Andrew Fastow pleaded guilty"), 400, 400, AB, 70, GOLD, "pop"), Text("pleaded guilty · 2004\n6 years", A(b, "Andrew Fastow pleaded guilty"), 400, 540, PM, 38, PAPER, "type", align="center"),
        Text("LAY", A(b, "convicted both Ken Lay"), CX, 400, AB, 70, GOLD, "pop"), Text("convicted · 2006\ndied that July\nconviction wiped away", A(b, "Lay died of a heart attack"), CX, 560, PM, 38, PAPER, "type", align="center", cps=45),
        Text("SKILLING", A(b, "and Jeffrey Skilling of fraud"), 1520, 400, AB, 70, GOLD, "pop"), Text("convicted · 2006", A(b, "and Jeffrey Skilling of fraud"), 1520, 520, PM, 38, PAPER, "type")],
    bg="black", trans="cut", cam=(1.0, 1.03))
add(A(b, "Skilling was sentenced"), [Counter(0, 24, "{} YEARS", A(b, "Skilling was sentenced to twenty-four years."), CX, 360, d=1.0, size=170, color=RED), Text("2006 SENTENCE", A(b, "Skilling was sentenced"), CX, 230, PB, 44, GOLD, "type"),
        Counter(24, 14, "→ {} YEARS", A(b, "the sentence was cut to fourteen."), CX, 560, d=1.0, size=120, color=GOLD), Text("2013 · deal with prosecutors", A(b, "after a deal with prosecutors,"), CX, 670, PM, 38, PAPER, "type"),
        Text("RELEASED · FEB 2019", A(b, "He was released from federal custody"), CX, 820, AB, 60, PAPER, "fade")], bg="grid", trans="whip", cam=(1.0, 1.04))

# ================= THE LESSON =================
b = "end"
add(TL.START[b] - GAPS[b] + .1, [Text("THE VERDICT", TL.START[b] - GAPS[b] + .3, CX, 380, AB, 120, PAPER, "slam"), Text("What killed Enron?", A(b, "So what killed Enron?"), CX, 560, DM, 80, GOLD, "fade")],
    bg="black", trans="glitch", cam=(1.0, 1.06), header="CASE #005 · ENRON · THE VERDICT")
add(A(b, "It was not a competitor,"), [Text("NOT A COMPETITOR", A(b, "It was not a competitor,"), CX, 260, AB, 60, GREY, "fade"), Text("NOT A NEW TECHNOLOGY", A(b, "a new technology"), CX, 360, AB, 60, GREY, "fade"), Text("NOT A BAD PRODUCT", A(b, "or a bad product."), CX, 460, AB, 60, GREY, "fade"),
        Text("real pipes · real customers · real traders", A(b, "Enron had real pipelines,"), CX, 640, PM, 40, PAPER, "type", cps=45), Text("NO HONEST NUMBERS", A(b, "What it did not have was honest numbers."), CX, 800, AB, 90, RED, "pop")],
    bg="grid", trans="whip", cam=(1.0, 1.03))
add(A(b, "The first trick"), [Card("THE ENRON PLAYBOOK · CONFIDENTIAL", "1. counted money that hadn't arrived\n2. a movie service → $111M of profit\n3. debt hidden by the man watching the books\n4. a culture shaped by the pressure", A(b, "The first trick"), CX, 500, w=1300, h=400, rot=-1, cps=40)],
    bg="black", trans="cut", cam=(1.0, 1.03))
add(A(b, "Every trick bought time."), [Pic("clock", A(b, "Every trick bought time."), 560, 520, .9, "pop"), Text("BOUGHT TIME", A(b, "Every trick bought time."), 1360, 420, AB, 80, GOLD, "fade"),
        Text("CREATED NOTHING", A(b, "None of them created value."), 1360, 560, AB, 80, RED, "fade")], bg="grid", trans="whip", cam=(1.0, 1.04))
add(A(b, "The lesson is simple to say"), [Text("THE LESSON", A(b, "The lesson is simple to say"), CX, 220, PB, 50, GOLD, "type"), Text("When results depend on\nthe company's own estimates, ask:", A(b, "When a company's results depend"), CX, 400, DM, 64, PAPER, "fade", align="center"),
        Text("WHO DECIDED THE NUMBER?", A(b, "It is who decided that number,"), CX, 620, AB, 80, GOLD, "pop"), Text("AND WHAT HAPPENS TO THEM IF IT'S WRONG?", A(b, "and what happens to them"), CX, 740, AB, 50, PAPER, "fade")],
    bg="black", trans="cut", cam=(1.0, 1.04))
add(A(b, "At Enron, the people"), [Text("THE PEOPLE WHO MADE\nTHE ESTIMATES", A(b, "At Enron, the people who made the estimates"), CX, 380, AB, 70, PAPER, "fade", align="center"),
        Text("GOT PAID FOR THEM", A(b, "got paid for them."), CX, 620, AB, 100, RED, "pop")], bg="grid", trans="whip", cam=(1.0, 1.05))
add(A(b, "Next time on Boardroom Autopsy,"), [Text("NEXT CASE", A(b, "Next time on Boardroom Autopsy,"), CX, 220, PB, 50, GOLD, "type"), Text("CASE #006", A(b, "we open the file"), CX, 380, AB, 140, PAPER, "pop"),
        Text("the DNA of millions · once worth ~$6B", A(b, "held the DNA of millions"), CX, 560, DM, 60, PAPER, "fade"), Stamp("BANKRUPTCY COURT", A(b, "still ended up in bankruptcy court."), 1500, 720, 60, RED, -8),
        Text("23andMe", A(b, "It's 23andMe,"), CX, 760, AB, 120, GOLD, "pop")], bg="grid", trans="whip", cam=(1.0, 1.05))
add(A(b, "and it's case number six."), [Text("BOARDROOM AUTOPSY", A(b, "and it's case number six."), CX, 440, AB, 130, PAPER, "fade"), Line([(560, 600), (800, 600), (840, 560), (880, 650), (920, 600), (1360, 600)], A(b, "and it's case number six."), d=1.0, color=GREEN, w=8, dot=False),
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
