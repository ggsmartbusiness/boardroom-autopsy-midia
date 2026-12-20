# Case #005 · Enron · 3 shorts verticais (1080x1920) · dia par: The Fatal Decision, By the Numbers, Myth vs Fact
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../motor"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bae import *
import icons_enron  # noqa: F401
HERE = os.path.dirname(os.path.abspath(__file__)); BL = json.load(open(HERE + "/blocks.json"))
X = 540

def s1():  # The Fatal Decision · uma escolha contábil, mostrada como uma esteira que acelera
    TL = Timeline(BL, HERE + "/audio", ["s1"], start=.3, tail=1.5); A = TL.A; b = "s1"
    E = Engine(1080, 1920, ticker=None); add = E.add
    add(0, [Text("THE FATAL\nDECISION", .05, X, 460, AB, 130, RED, "slam", align="center"), Text("CASE #005 · ENRON", .5, X, 700, PB, 40, GOLD, "type"),
            Text("NOT A FRAUD.", A(b, "was not a fraud."), X, 920, AB, 80, PAPER, "fade"), Text("(at first, perfectly legal)", A(b, "At first, it was perfectly legal."), X, 1030, PM, 42, GREY, "type")], bg="black", cam=(1.0, 1.06))
    add(A(b, "In January 1992,"), [Text("JANUARY 1992", A(b, "In January 1992,"), X, 380, PB, 54, GOLD, "type"), Text("MARK-TO-\nMARKET", A(b, "mark-to-market accounting."), X, 600, AB, 120, PAPER, "pop", align="center"),
            Card("SEC", "Status: ACCEPTED", A(b, "Enron got permission"), X, 960, w=760, h=220, rot=-2, cps=60)], bg="grid", trans="whip", cam=(1.0, 1.05))
    add(A(b, "When most companies sign"), [Text("MOST COMPANIES", A(b, "When most companies sign"), X, 340, PB, 50, GREEN, "type"),
            Bars([(f"Y{i}", 10, GREEN, "") for i in range(1, 6)], A(b, "they record the profit slowly,"), x0=200, y0=470, w=500, h=50, gap=115, dt=.3, lsize=30),
            Text("profit as the cash comes in", A(b, "as the cash comes in."), X, 1100, PM, 42, PAPER, "type", cps=45)], bg="grid", trans="cut", cam=(1.0, 1.04))
    add(A(b, "Under mark-to-market,"), [Text("ENRON", A(b, "Under mark-to-market,"), X, 340, PB, 50, RED, "type"),
            Bars([("DAY 1", 50, GOLD, "10 YEARS"), ("Y2", .2, GREY, ""), ("Y3", .2, GREY, ""), ("Y4", .2, GREY, ""), ("Y5", .2, GREY, "")], A(b, "record all of it on the day"), x0=200, y0=470, w=420, h=50, gap=115, dt=.3, lsize=30),
            Text("estimated, then booked\non day one", A(b, "estimate the profit of the entire ten years"), X, 1120, DM, 60, PAPER, "fade", align="center")], bg="grid", trans="whip", cam=(1.0, 1.04))
    add(A(b, "The problem was that"), [Text("THE PROBLEM", A(b, "The problem was that"), X, 400, AB, 100, RED, "fade"), Text("no market price\nto check against", A(b, "had no market price to check against."), X, 620, DM, 70, PAPER, "fade", align="center"),
            Text("ENRON DECIDED\nWHAT THE FUTURE\nWAS WORTH", A(b, "Enron's own people decided"), X, 940, AB, 70, GOLD, "pop", align="center")], bg="black", trans="cut", cam=(1.0, 1.06))
    add(A(b, "Now imagine running"), [Text("THE TREADMILL", A(b, "Now imagine running"), X, 340, AB, 90, PAPER, "fade"),
            Text("THIS YEAR: HUGE PROFIT", A(b, "This year, you report a huge profit."), X, 520, AB, 52, GREEN, "fade"), Text("NEXT YEAR: ZERO", A(b, "Next year, you start from zero,"), X, 640, AB, 52, GREY, "fade"),
            Text("→ NEED A BIGGER DEAL", A(b, "you need an even bigger deal"), X, 760, AB, 52, GOLD, "fade"), Text("DEAL GOES BAD:\nTHE PROFIT VANISHES", A(b, "And if a deal goes bad,"), X, 960, AB, 56, RED, "pop", align="center")],
        bg="grid", trans="whip", cam=(1.0, 1.04))
    add(A(b, "So the estimates got more optimistic."), [Text("optimistic estimates", A(b, "So the estimates got more optimistic."), X, 440, DM, 66, PAPER, "fade"), Text("stranger deals", A(b, "Then the deals got stranger."), X, 580, DM, 66, GOLD, "fade"),
            Text("hidden losses", A(b, "Then the losses had to be hidden somewhere."), X, 720, DM, 66, RED, "fade"), Pic("shell", A(b, "Then the losses had to be hidden somewhere."), X, 980, .7, "pop")], bg="black", trans="cut", cam=(1.0, 1.06))
    add(A(b, "Less than ten years later,"), [Text("DECEMBER 2001", A(b, "in December 2001,"), X, 400, PB, 54, GOLD, "type"), Stamp("BANKRUPT", A(b, "Enron filed for"), X, 600, 130, RED, -8),
            Text("the largest in U.S. history\n(at the time)", A(b, "the largest bankruptcy in American history."), X, 820, PM, 42, PAPER, "type", align="center")], bg="red", trans="flash", cam=(1.0, 1.05))
    add(A(b, "One accounting choice"), [Pic("pipeline", A(b, "One accounting choice"), X, 520, .9, "pop"), Text("ONE CHOICE", A(b, "One accounting choice"), X, 380, AB, 80, GOLD, "fade"),
            Text("a machine that had to\nkeep inventing its own future", A(b, "a machine that had to keep inventing"), X, 820, DM, 58, PAPER, "fade", align="center"),
            Text("FULL CASE ON THE CHANNEL", A(b, "The full case"), X, 1180, PB, 40, GOLD, "type")], bg="grid", trans="whip", cam=(1.0, 1.06))
    E.finalize(TL.TOTAL); return E, TL

def s2():  # By the Numbers · um número gigante por cena, cada um com sua cor
    TL = Timeline(BL, HERE + "/audio", ["s2"], start=.3, tail=1.5); A = TL.A; b = "s2"
    E = Engine(1080, 1920, ticker=None); add = E.add
    add(0, [Text("BY THE\nNUMBERS", .05, X, 480, AB, 140, GOLD, "slam", align="center"), Text("THE FALL OF ENRON", .5, X, 720, PB, 44, PAPER, "type"), Pic("tower", .8, X, 1050, .5, "pop")], bg="black", cam=(1.0, 1.05))
    def num(anchor, c, label, sub=None, bg="grid", col=PAPER, extra=()):
        t = A(b, anchor)
        add(t, [c, Text(label, t + .4, X, 860, PB, 42, col if col != PAPER else GOLD, "type", align="center"), *([Text(sub, t + 1.2, X, 980, PM, 38, GREY, "type", align="center", cps=45)] if sub else []), *extra],
            bg=bg, trans="whip" if bg == "grid" else "cut", cam=(1.0, 1.05))
    num("Six. That's how many", Counter(0, 6, "{}", A(b, "Six. That's how many"), X, 640, d=.8, size=380, color=GOLD), "YEARS IN A ROW AS \u201cMOST\nINNOVATIVE\u201d (FORTUNE)", "last time: February 2001")
    num("One hundred billion dollars.", Counter(0, 100, "${}B", A(b, "One hundred billion dollars."), X, 640, d=1.2, size=230, color=GREEN), "REVENUE · 2000", "7th largest company in America", bg="black")
    num("Ninety dollars and seventy-five cents.", Counter(0, 90.75, "${}", A(b, "Ninety dollars and seventy-five cents."), X, 640, d=1.2, size=210, color=GREEN, dec=2), "SHARE PRICE AT THE PEAK", "August 2000")
    num("Three percent.", Counter(0, 3, "{}%", A(b, "Three percent."), X, 640, d=.8, size=380, color=GOLD), "OUTSIDE MONEY NEEDED TO\nHIDE DEBT OFF THE BOOKS", "the CFO ran several partnerships: $30M+", bg="black")
    num("Five hundred and eighty-six million dollars.", Counter(0, 586, "${}M", A(b, "Five hundred and eighty-six million dollars."), X, 640, d=1.2, size=210, color=RED), "PROFITS OVERSTATED SINCE 1997", "admitted November 8, 2001", bg="red", col=PAPER)
    num("Sixty-one cents.", Counter(90.75, 0.61, "${}", A(b, "Sixty-one cents."), X, 640, d=1.4, size=230, color=RED, dec=2), "CLOSE · NOV 28, 2001", None, bg="black")
    num("And twenty-four days.", Counter(0, 24, "{}", A(b, "And twenty-four days."), X, 600, d=1.0, size=380, color=RED), "DAYS FROM RESTATEMENT\nTO BANKRUPTCY", "Dec 2, 2001 · $63.4B in assets",
        extra=[Dots(60, A(b, "Thousands of employees"), 300, 1150, 10, r=10, step=50, color=PAPER, d=1.2, hi=40, hicol=RED)])
    num("One last number.", Counter(0, 24, "{} YRS", A(b, "Twenty-four years."), X, 600, d=1.0, size=220, color=PAPER), "SKILLING'S FIRST SENTENCE", None, bg="black",
        extra=[Counter(24, 14, "→ {}", A(b, "It was later cut to fourteen."), X, 1100, d=1.0, size=160, color=GOLD), Text("FULL CASE ON THE CHANNEL", A(b, "The full case"), X, 1300, PB, 40, GOLD, "type")])
    E.finalize(TL.TOTAL); return E, TL

def s3():  # Myth vs Fact · carimbos MYTH / FACT
    TL = Timeline(BL, HERE + "/audio", ["s3"], start=.3, tail=1.5); A = TL.A; b = "s3"
    E = Engine(1080, 1920, ticker=None); add = E.add
    add(0, [Text("MYTH", .05, X, 380, AB, 170, RED, "slam"), Text("\u201cEnron was a fake company\nthat never really did anything\u201d", .4, X, 640, DM, 60, PAPER, "fade", align="center"),
            Text("CASE #005 · ENRON", .8, X, 860, PB, 40, GOLD, "type")], bg="black", cam=(1.0, 1.05))
    add(A(b, "Fact: Enron was very real."), [Text("FACT", A(b, "Fact: Enron was very real."), X, 340, AB, 170, GREEN, "slam"), Text("VERY REAL", A(b, "Enron was very real."), X, 520, AB, 80, PAPER, "fade"),
            Pic("pipeline", A(b, "thousands of miles of natural gas pipelines."), X, 720, .9, "slide_l"), Text("thousands of miles of pipelines", A(b, "thousands of miles"), X, 860, PM, 40, PAPER, "type"),
            Pic("pylon", A(b, "energy trading operations"), X, 1080, .4, "pop"), Text("a giant energy trading desk", A(b, "energy trading operations"), X, 1260, PM, 40, PAPER, "type")], bg="green", trans="whip", cam=(1.0, 1.04))
    add(A(b, "In 2000,"), [Counter(0, 100, "~${}B", A(b, "about one hundred billion dollars"), X, 560, d=1.2, size=190, color=GREEN), Text("REVENUE · 2000", A(b, "In 2000,"), X, 420, PB, 44, GOLD, "type"),
            Counter(0, 20, "~{},000", A(b, "around twenty thousand people"), X, 860, d=1.0, size=150, color=PAPER), Text("EMPLOYEES", A(b, "worked there."), X, 980, PB, 44, GOLD, "type")], bg="grid", trans="cut", cam=(1.0, 1.04))
    add(A(b, "So what was fake?"), [Text("SO WHAT WAS FAKE?", A(b, "So what was fake?"), X, 520, AB, 80, PAPER, "fade"), Stamp("THE NUMBERS", A(b, "The numbers."), X, 760, 110, RED, -6)], bg="black", trans="cut", cam=(1.0, 1.07))
    add(A(b, "Enron used an accounting method"), [Text("1 · PROFIT ON DAY ONE", A(b, "Enron used an accounting method"), X, 380, AB, 54, GOLD, "fade"),
            Text("expected profit of a long\ncontract, booked immediately", A(b, "book the expected profit"), X, 520, PM, 40, PAPER, "type", align="center", cps=45),
            Text("2 · DEBT IN SIDE PARTNERSHIPS", A(b, "Then it moved debt"), X, 760, AB, 50, GOLD, "fade"), Pic("shell", A(b, "Then it moved debt"), X, 960, .55, "pop"),
            Card("ENTITY", "CHEWCO", A(b, "One of them was called Chewco,"), X, 1220, w=600, h=220, rot=-2, cps=60)], bg="grid", trans="whip", cam=(1.0, 1.03))
    add(A(b, "Here is the part that surprises people."), [Text("THE SURPRISE", A(b, "Here is the part that surprises people."), X, 380, PB, 50, GOLD, "type"), Text("MUCH OF IT\nSTARTED LEGAL", A(b, "Much of this started out legal."), X, 560, AB, 90, GREEN, "pop", align="center"),
            Text("method accepted by regulators · 1992", A(b, "accepted by regulators in 1992,"), X, 800, PM, 38, PAPER, "type", cps=45), Text("partnerships allowed by the rules", A(b, "those side partnerships were allowed"), X, 880, PM, 38, PAPER, "type", cps=45),
            Text("THE CRIME: HOW\nTHEY WERE USED", A(b, "The crime was in how Enron used them,"), X, 1080, AB, 70, RED, "fade", align="center")], bg="black", trans="cut", cam=(1.0, 1.04))
    add(A(b, "In November 2001,"), [Text("NOV 2001", A(b, "In November 2001,"), X, 380, PB, 54, GOLD, "type"), Counter(0, 586, "${}M", A(b, "five hundred and eighty-six million"), X, 580, d=1.2, size=200, color=RED),
            Text("PROFITS OVERSTATED", A(b, "overstated its profits"), X, 740, AB, 56, PAPER, "fade"), Stamp("BANKRUPT", A(b, "it was bankrupt."), X, 1000, 120, RED, -8)], bg="red", trans="whip", cam=(1.0, 1.04))
    add(A(b, "A real company,"), [Text("REAL PIPES.", A(b, "A real company, with real pipes,"), X, 520, AB, 100, GREEN, "fade"), Text("FAKE NUMBERS.", A(b, "can still die from fake numbers."), X, 680, AB, 100, RED, "fade"),
            Text("FULL CASE ON THE CHANNEL", A(b, "The full case"), X, 1000, PB, 40, GOLD, "type")], bg="black", trans="flash", cam=(1.0, 1.07))
    E.finalize(TL.TOTAL); return E, TL

SH = {"s1": s1, "s2": s2, "s3": s3}
if __name__ == "__main__":
    cmd, name = sys.argv[1], sys.argv[2]; E, TL = SH[name]()
    if cmd == "timing":
        json.dump({"TOTAL": TL.TOTAL, "ORDER": TL.ORDER, "START": TL.START, "DUR": TL.DUR, "BT": TL.BT, "WORDS": TL.WORDS, "events": E.events()}, open(f"{HERE}/tm_{name}.json", "w"))
        print(name, "total", round(TL.TOTAL, 1), "s", len(E.SC), "cenas | não achadas:", TL.missing, "| aproximadas:", TL.fallback)
    elif cmd == "still":
        for t in map(float, sys.argv[3:]): E.frame(t).save(f"/tmp/{name}_{t:.1f}.jpg", quality=88)
    elif cmd == "render":
        render(E, f"{HERE}/frames_{name}", fps=24, procs=int(os.environ.get("PROCS", "4")))
