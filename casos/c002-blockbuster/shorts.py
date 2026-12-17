# Case #002 · Blockbuster · 3 shorts verticais (1080x1920)
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../motor"))
from bae import *
HERE = os.path.dirname(os.path.abspath(__file__)); BL = json.load(open(HERE + "/blocks.json"))
X = 540

def s1():
    TL = Timeline(BL, HERE + "/audio", ["s1"], start=.3, tail=1.5); A = TL.A; b = "s1"
    E = Engine(1080, 1920, ticker=None); add = E.add
    add(0, [Text("THE FATAL\nDECISION", .05, X, 520, AB, 120, RED, "slam", align="center"), Text("CASE #002 · BLOCKBUSTER", .5, X, 760, PB, 38, GOLD, "type"),
            Text("NOT 2000.", A(b, "did not happen in 2000."), X, 960, AB, 90, GREY, "slam"), Text("2007.", A(b, "It happened in 2007."), X, 1100, AB, 150, RED, "slam")], bg="black", cam=(1.0, 1.06))
    add(A(b, "Everyone knows the first part."), [Text("2000", A(b, "In 2000,"), X, 420, AB, 180, GOLD, "slam"), Pic("envelope", A(b, "Netflix offered"), X, 700, .9, "pop"),
            Counter(0, 50, "${}M", A(b, "fifty million dollars."), X, 940, d=.8, size=120, color=GREEN), Stamp("REJECTED", A(b, "Blockbuster said no."), X, 1120, 90, RED, -8),
            Text("BIG MISTAKE. NOT THE FATAL ONE.", A(b, "But not the fatal one."), X, 1260, PB, 36, PAPER, "type")], bg="black", trans="whip", cam=(1.0, 1.05))
    add(A(b, "Because Blockbuster fought back."), [Text("THE COMEBACK", A(b, "Because Blockbuster fought back."), X, 360, AB, 90, GREEN, "slam"),
            Text("2004 · ONLINE RENTALS", A(b, "In 2004,"), X, 560, AB, 56, PAPER, "slide_l"), Text("2005 · NO MORE LATE FEES", A(b, "In 2005,"), X, 680, AB, 56, PAPER, "slide_l"),
            Text("2006 · TOTAL ACCESS", A(b, "In 2006,"), X, 800, AB, 56, PAPER, "slide_l"), Pic("store", A(b, "swap your disc"), X, 1060, .55, "pop"),
            Text("NETFLIX: -SUBSCRIBERS", A(b, "Netflix was actually losing"), X, 1250, AB, 56, RED, "slam")], bg="black", trans="cut", cam=(1.0, 1.04))
    add(A(b, "Blockbuster was winning."), [Text("BLOCKBUSTER\nWAS WINNING.", A(b, "Blockbuster was winning."), X, 720, AB, 120, GREEN, "slam", align="center")], bg="green", trans="flash", cam=(1.0, 1.1))
    add(A(b, "But the comeback was expensive,"), [Counter(0, 1, "~${}B DEBT", A(b, "around a billion dollars"), X, 460, d=.6, size=110, color=RED), Text("CARL ICAHN", A(b, "Carl Icahn,"), X, 680, AB, 100, PAPER, "slam"),
            Text("fought the CEO on the board", A(b, "fought the CEO"), X, 800, PM, 40, GREY, "type"), Stamp("CEO OUT · 2007", A(b, "left in 2007."), X, 1050, 80, RED, -8)], bg="black", trans="whip", cam=(1.0, 1.05))
    add(A(b, "The new CEO made"), [Text("THE FATAL DECISION:", A(b, "The new CEO made"), X, 400, PB, 46, GOLD, "type"), Text("STOP SPENDING\nON ONLINE.", A(b, "stop spending on online,"), X, 640, AB, 100, RED, "slam", align="center"),
            Text("FOCUS ON\nTHE STORES.", A(b, "focus on the stores."), X, 950, AB, 100, PAPER, "slam", align="center")], bg="red", trans="glitch", cam=(1.0, 1.08))
    add(A(b, "Three years later,"), [Pic("kiosk", A(b, "Redbox kiosks"), 300, 620, .8, "slide_l"), Pic("play", A(b, "Netflix streaming"), 780, 620, .6, "slide_r"),
            Text("EMPTIED THE STORES", A(b, "had emptied those stores."), X, 940, AB, 70, PAPER, "slam"), Stamp("BANKRUPT · 2010", A(b, "Blockbuster went bankrupt."), X, 1150, 90, RED, -8)], bg="black", trans="cut", cam=(1.0, 1.05))
    add(A(b, "They did not lose"), [Text("THEY DIDN'T MISS\nTHE FUTURE.", A(b, "They did not lose"), X, 580, DM, 90, PAPER, "fade", align="center"),
            Text("THEY QUIT WHILE\nTHEY WERE WINNING.", A(b, "quit while they were winning."), X, 900, AB, 90, RED, "slam", align="center"), Text("FULL CASE ON THE CHANNEL", A(b, "Full case on"), X, 1180, PB, 40, GOLD, "type")],
        bg="black", trans="flash", cam=(1.0, 1.08))
    E.finalize(TL.TOTAL); return E, TL

def s2():
    TL = Timeline(BL, HERE + "/audio", ["s2"], start=.3, tail=1.5); A = TL.A; b = "s2"
    E = Engine(1080, 1920, ticker=None); add = E.add
    def num(anchor, a, bb, fmt, label, col=GREEN, extra=(), bg="grid"):
        t = A(b, anchor)
        add(t, [Counter(a, bb, fmt, t + .05, X, 560, d=1.0, size=200 if len(fmt.format(bb)) < 6 else 120, color=col), Text(label, t + .4, X, 820, PB, 42, PAPER, "type", align="center", cps=45), *extra],
            bg=bg, trans="whip", cam=(1.0, 1.06))
    add(0, [Text("BY THE\nNUMBERS", .05, X, 560, AB, 140, GOLD, "slam", align="center"), Text("BLOCKBUSTER'S COLLAPSE", .5, X, 820, PB, 44, PAPER, "type"), Pic("dvd", .9, X, 1100, .6, "pop")], bg="grid", cam=(1.0, 1.05))
    num("1985. The first", 1980, 1985, "{}", "THE FIRST STORE OPENS\nDALLAS, TEXAS", GOLD, extra=[Pic("store", A(b, "1985. The first") + .4, X, 1080, .6, "pop")])
    num("One. Roughly", 0, 1, "{}", "NEW STORES PER DAY\nAT THE FASTEST PACE", PAPER)
    num("Eight hundred million", 0, 800, "${}M", "LATE FEES COLLECTED\nIN 2000 ALONE", RED, extra=[Pic("clock", A(b, "Eight hundred million") + .4, X, 1080, .6, "pop")])
    num("Fifty million dollars.", 0, 50, "${}M", "NETFLIX'S ASKING PRICE · 2000\nBLOCKBUSTER SAID NO", GREEN, extra=[Stamp("REJECTED", A(b, "Blockbuster said no.") , X, 1080, 90, RED, -8)])
    num("Nine thousand.", 0, 9000, "{}", "STORES AT THE PEAK · 2004", PAPER, extra=[Dots(300, A(b, "Nine thousand.") + .4, 160, 980, 20, r=8, step=40, color=GOLD, d=1.5)])
    num("Six billion dollars.", 0, 6, "${}B", "YEARLY REVENUE AT THE TOP", GREEN)
    num("Two million.", 0, 2, "{}M", "BLOCKBUSTER ONLINE SUBSCRIBERS\nEND OF 2006", GREEN)
    num("Fifty-five thousand.", 0, 55000, "-{}", "NETFLIX SUBSCRIBERS LOST\nIN ONE QUARTER OF 2007", RED)
    num("One billion dollars.", 0, 1, "${}B", "DEBT BLOCKBUSTER WAS CARRYING", RED, bg="red")
    num("One dollar.", 0, 1, "${}", "ONE NIGHT AT REDBOX", GOLD, extra=[Pic("kiosk", A(b, "One dollar.") + .4, X, 1100, .5, "pop")])
    t = A(b, "September 23, 2010.")
    add(t, [Text("SEPTEMBER 23, 2010", t, X, 520, DM, 86, PAPER, "type", cps=18), Stamp("BANKRUPT", A(b, "files for bankruptcy."), X, 800, 130, RED, -10)], bg="red", trans="flash", cam=(1.0, 1.08))
    num("Three hundred and twenty", 0, 320, "${}M", "WHAT DISH PAID\nFOR WHAT WAS LEFT · 2011", RED)
    num("And one.", 0, 1, "{}", "BLOCKBUSTER STORE STILL OPEN\nBEND, OREGON", GOLD, extra=[Pic("store", A(b, "And one.") + .4, X, 1080, .6, "pop")])
    t = A(b, "Every number tells")
    add(t, [Text("EVERY NUMBER\nTELLS THE\nSAME STORY", t, X, 640, AB, 110, PAPER, "slam", align="center"), Text("FULL CASE ON THE CHANNEL", A(b, "Full case on"), X, 1050, PB, 40, GOLD, "type")], bg="grid", trans="whip", cam=(1.0, 1.08))
    E.finalize(TL.TOTAL); return E, TL

def s3():
    TL = Timeline(BL, HERE + "/audio", ["s3"], start=.3, tail=1.5); A = TL.A; b = "s3"
    E = Engine(1080, 1920, ticker=None); add = E.add
    add(0, [Text("MYTH", .05, X, 480, AB, 190, RED, "slam"), Text("vs", .3, X, 640, DM, 100, INK, "pop"), Text("FACT", .5, X, 800, AB, 190, GREEN, "slam"),
            Text("WHY BLOCKBUSTER REALLY DIED", A(b, "Let's check.") - .4, X, 1050, PB, 40, INK, "type")], bg="paper", cam=(1.0, 1.05))
    def pair(n, myth_anchor, myth, fact_anchor, fact):
        t = A(b, myth_anchor)
        add(t, [Text(f"MYTH #{n}", t, X, 380, PB, 48, RED, "type"), Text(myth, t + .3, X, 600, DM, 78, INK, "fade", align="center"), Stamp("FALSE", A(b, fact_anchor) - .3, X, 820, 110, RED, -8)],
            bg="paper", trans="whip", cam=(1.0, 1.05))
        t2 = A(b, fact_anchor) + .6
        add(t2, [Text("FACT", t2, X, 380, AB, 110, GREEN, "slam"), *[Text(line, tt, X, 600 + i * 120, AB, 60, PAPER, "pop", align="center") for i, (line, tt) in enumerate(fact)]], bg="green", trans="cut", cam=(1.0, 1.05))
    pair(1, "Myth number one:", "\u201cNetflix killed it\nwith streaming.\u201d", "Fact: Netflix streaming", [("STREAMING STARTED SMALL", A(b, "it was tiny at first.")), ("~$1B OF DEBT", A(b, "a billion dollars of debt.")),
         ("$1 REDBOX KIOSKS", A(b, "Cheap Redbox kiosks"))])
    pair(2, "Myth number two:", "\u201cIt never tried\nto go online.\u201d", "Fact: Blockbuster Online", [("ONLINE SINCE 2004", A(b, "launched in 2004")), ("~2 MILLION SUBSCRIBERS", A(b, "two million subscribers.")),
         ("NETFLIX LOST SUBSCRIBERS", A(b, "Netflix lost subscribers"))])
    pair(3, "Myth number three:", "\u201cToo greedy to drop\nlate fees.\u201d", "Fact: It dropped them", [("DROPPED IN 2005", A(b, "dropped them in 2005,")), ("COST: HUNDREDS OF MILLIONS", A(b, "hundreds of millions"))])
    pair(4, "Myth number four:", "\u201cBlockbuster is\ncompletely gone.\u201d", "Fact: One store", [("ONE STORE STILL OPEN", A(b, "One store is still open,")), ("BEND, OREGON", A(b, "in Bend, Oregon,")), ("A TOURIST ATTRACTION", A(b, "a tourist attraction."))])
    t = A(b, "So what really killed Blockbuster?")
    add(t, [Text("SO WHAT REALLY\nKILLED IT?", t, X, 460, AB, 96, PAPER, "slam", align="center"), Text("A BOARD THAT CHOSE\nTHE STORES", A(b, "A board that looked"), X, 720, AB, 70, GOLD, "slam", align="center"),
            Text("NOT THE LAUGH.\nQUITTING WHILE WINNING.", A(b, "The fatal mistake"), X, 990, AB, 70, RED, "slam", align="center"), Text("FULL CASE ON THE CHANNEL", A(b, "Full case on"), X, 1200, PB, 40, GOLD, "type")], bg="black", trans="flash", cam=(1.0, 1.08))
    E.finalize(TL.TOTAL); return E, TL

SH = {"s1": s1, "s2": s2, "s3": s3}
if __name__ == "__main__":
    cmd, name = sys.argv[1], sys.argv[2]; E, TL = SH[name]()
    if cmd == "timing":
        json.dump({"TOTAL": TL.TOTAL, "ORDER": TL.ORDER, "START": TL.START, "DUR": TL.DUR, "BT": TL.BT, "WORDS": TL.WORDS, "events": E.events()}, open(f"{HERE}/tm_{name}.json", "w"))
        print(name, "total", round(TL.TOTAL, 1), "s", len(E.SC), "cenas | não achadas:", TL.missing, "| aproximadas:", TL.fallback)
    elif cmd == "render":
        render(E, f"{HERE}/frames_{name}", fps=24, procs=int(os.environ.get("PROCS", "4")))
