# Case #003 · Nokia · 3 shorts verticais (1080x1920)
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../motor"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bae import *
import icons_nokia  # noqa: F401
HERE = os.path.dirname(os.path.abspath(__file__)); BL = json.load(open(HERE + "/blocks.json"))
X = 540

def s1():
    TL = Timeline(BL, HERE + "/audio", ["s1"], start=.3, tail=1.5); A = TL.A; b = "s1"
    E = Engine(1080, 1920, ticker=None); add = E.add
    add(0, [Text("THE FATAL\nDECISION", .05, X, 480, AB, 120, RED, "slam", align="center"), Text("CASE #003 · NOKIA", .5, X, 720, PB, 38, GOLD, "type"),
            Text("NOT 2011.", A(b, "was not made in 2011."), X, 920, AB, 100, GREY, "slam"), Text("~2004.", A(b, "It was made around 2004,"), X, 1080, AB, 150, RED, "slam")], bg="black", cam=(1.0, 1.06))
    add(A(b, "According to former employees,"), [Pic("touch", A(b, "a working touchscreen phone"), X, 620, .9, "pop"), Text("TOUCHSCREEN · INTERNET", A(b, "that could go on the internet."), X, 960, AB, 56, GREEN, "slam"),
            Text("big display · almost no buttons", A(b, "A big display."), X, 1060, PM, 38, PAPER, "type"), Text("shown to business customers", A(b, "showed it to business customers."), X, 1160, PM, 38, GREY, "type")],
        bg="grid", trans="whip", cam=(1.0, 1.05))
    add(A(b, "And then the company put it away."), [Pic("drawer", A(b, "put it away."), X, 560, .9, "pop"), Text("EXPENSIVE = RISKY", A(b, "expensive meant risky."), X, 860, AB, 80, RED, "slam"),
            Text("hundreds of millions of keypad phones", A(b, "hundreds of millions of phones"), X, 1000, PM, 36, PAPER, "type"), Text("WHY GAMBLE?", A(b, "Why gamble?"), X, 1140, AB, 90, GOLD, "slam")], bg="black", trans="cut", cam=(1.0, 1.06))
    add(A(b, "On January 9, 2007,"), [Text("JAN 9, 2007", A(b, "On January 9, 2007,"), X, 420, AB, 110, PAPER, "slam"), Pic("phone", A(b, "pulled almost the same idea"), X, 820, .75, "slide_u"),
            Text("SAN FRANCISCO", A(b, "on a stage in San Francisco."), X, 1180, PB, 44, GOLD, "type")], bg="grid", trans="flash", cam=(1.0, 1.06))
    add(A(b, "Nokia still felt safe."), [Text("STILL SAFE?", A(b, "Nokia still felt safe."), X, 400, AB, 110, GREEN, "slam"), Counter(0, 50, "~{}%", A(b, "about half of all the smartphones"), X, 620, d=1.0, size=200, color=GREEN),
            Text("of smartphones · end of 2007", A(b, "about half of all the smartphones"), X, 800, PM, 40, PAPER, "type"), Text("but inside: managers afraid\nto deliver bad news", A(b, "managers were afraid"), X, 1020, DM, 60, RED, "fade", align="center")],
        bg="black", trans="whip", cam=(1.0, 1.05))
    add(A(b, "In April 2012,"), [Text("APRIL 2012", A(b, "In April 2012,"), X, 380, DM, 90, PAPER, "type", cps=18), Text("SAMSUNG #1", A(b, "Samsung passed Nokia"), X, 560, AB, 120, PAPER, "slam"),
            Text("2013", A(b, "In 2013,"), X, 800, AB, 150, GOLD, "slam"), Stamp("SOLD TO MICROSOFT", A(b, "sold its phone business to Microsoft."), X, 1020, 70, RED, -8)], bg="red", trans="glitch", cam=(1.0, 1.06))
    add(A(b, "Nokia did not miss the future."), [Text("IT DIDN'T MISS\nTHE FUTURE.", A(b, "Nokia did not miss the future."), X, 480, DM, 90, PAPER, "fade", align="center"),
            Text("IT BUILT IT,\nCALLED IT RISKY,", A(b, "It built the future,"), X, 780, AB, 80, GOLD, "slam", align="center"), Text("AND WATCHED\nSOMEONE ELSE\nSELL IT.", A(b, "watched someone else sell it."), X, 1050, AB, 80, RED, "slam", align="center"),
            Text("FULL CASE ON THE CHANNEL", A(b, "Full case on"), X, 1260, PB, 40, GOLD, "type")], bg="black", trans="flash", cam=(1.0, 1.08))
    E.finalize(TL.TOTAL); return E, TL

def s2():
    TL = Timeline(BL, HERE + "/audio", ["s2"], start=.3, tail=1.5); A = TL.A; b = "s2"
    E = Engine(1080, 1920, ticker=None); add = E.add
    k = [0]
    def num(anchor, a, bb, fmt, label, col=GREEN, extra=(), dec=0, bg=None):
        t = A(b, anchor); k[0] += 1
        add(t, [Text(f"{k[0]:02d}", t, 150, 330, PB, 40, DIM, "fade"), Counter(a, bb, fmt, t + .05, X, 560, d=1.0, size=190 if len(fmt.format(f"{bb:,.{dec}f}")) < 6 else 110, color=col, dec=dec),
                Text(label, t + .4, X, 790, PB, 40, PAPER, "type", align="center", cps=45), *extra], bg=bg or ("grid" if k[0] % 2 else "black"), trans="whip" if k[0] % 3 else "cut", cam=(1.0, 1.06))
    add(0, [Text("BY THE\nNUMBERS", .05, X, 520, AB, 140, GOLD, "slam", align="center"), Text("NOKIA'S RISE AND FALL", .5, X, 780, PB, 44, PAPER, "type"), Pic("candybar", .9, X, 1070, .6, "pop")], bg="grid", cam=(1.0, 1.05))
    num("1865.", 1800, 1865, "{}", "NOKIA BEGINS\nAS A WOOD PULP MILL", GOLD, extra=[Pic("mill", A(b, "1865.") + .4, X, 1060, .7, "pop")])
    num("Eight hundred grams.", 0, 800, "{} g", "THE MOBIRA CITYMAN\nGORBACHEV'S CALL TO MOSCOW", PAPER, extra=[Pic("brick", A(b, "Eight hundred grams.") + .4, X, 1100, .55, "pop")])
    num("1992.", 1980, 1992, "{}", "ALL-IN ON MOBILE PHONES", GOLD)
    num("Fourteen.", 0, 14, "{}", "YEARS AS THE WORLD'S\n#1 PHONE MAKER", GREEN)
    num("Four percent.", 0, 4, "{}%", "OF FINLAND'S ECONOMY\nAT THE PEAK", GREEN)
    num("Seventy percent.", 0, 70, "{}%", "OF THE HELSINKI\nSTOCK EXCHANGE'S VALUE", GREEN)
    num("Sixty-two percent.", 0, 62, "{}%", "SMARTPHONES ON SYMBIAN\nEND OF 2007", GOLD)
    t = A(b, "January 9, 2007.")
    add(t, [Text("JANUARY 9, 2007", t, X, 500, DM, 90, PAPER, "type", cps=18), Pic("phone", t + .6, X, 900, .6, "pop"), Text("THE IPHONE IS UNVEILED", t + .8, X, 1200, AB, 56, RED, "slam")], bg="black", trans="flash", cam=(1.0, 1.06))
    num("Thirty-one percent.", 40, 31, "{}%", "NOKIA'S SHARE OF ALL PHONES\nEND OF 2010 (FROM ~40%)", RED)
    t = A(b, "Ninety-three million")
    add(t, [Text("Q1 2012", t, X, 360, PB, 50, GOLD, "type"), Text("SAMSUNG", t, X, 520, AB, 90, PAPER, "pop"), Counter(0, 93, "{}M", t + .2, X, 660, d=1.0, size=130, color=GREEN),
            Text("NOKIA", A(b, "against eighty-three million.") - .3, X, 860, AB, 90, PAPER, "pop"), Counter(0, 83, "{}M", A(b, "against eighty-three million."), X, 1000, d=1.0, size=130, color=RED)], bg="grid", trans="whip", cam=(1.0, 1.05))
    num("Seven point two billion", 0, 7.2, "${}B", "MICROSOFT BUYS\nNOKIA'S PHONES · 2013", GOLD, dec=1)
    num("Seven point six billion", 0, 7.6, "${}B", "WRITTEN OFF\nTWO YEARS LATER", RED, dec=1, bg="red", extra=[Stamp("WRITE-OFF", A(b, "What Microsoft wrote off"), X, 1080, 90, RED, -8)])
    num("And one billion dollars.", 0, 1, "${}B", "NVIDIA'S INVESTMENT IN\nTHE NOKIA THAT SURVIVED", GREEN, extra=[Pic("tower", A(b, "And one billion dollars.") + .4, X, 1100, .5, "pop")])
    t = A(b, "Every number tells")
    add(t, [Text("EVERY NUMBER\nTELLS THE\nSAME STORY", t, X, 640, AB, 110, PAPER, "slam", align="center"), Text("FULL CASE ON THE CHANNEL", A(b, "Full case on"), X, 1050, PB, 40, GOLD, "type")], bg="grid", trans="whip", cam=(1.0, 1.08))
    E.finalize(TL.TOTAL); return E, TL

def s3():
    TL = Timeline(BL, HERE + "/audio", ["s3"], start=.3, tail=1.5); A = TL.A; b = "s3"
    E = Engine(1080, 1920, ticker=None); add = E.add
    add(0, [Text("MYTH", .05, X, 460, AB, 190, RED, "slam"), Text("vs", .3, X, 620, DM, 100, PAPER, "pop"), Text("FACT", .5, X, 780, AB, 190, GREEN, "slam"),
            Pic("candybar", .9, X, 1100, .45, "pop"), Text("WHAT REALLY HAPPENED TO NOKIA", A(b, "Let's check.") - .4, X, 1280, PB, 36, GOLD, "type")], bg="black", cam=(1.0, 1.05))
    def pair(n, myth_anchor, myth, fact_anchor, fact, pic=None):
        t = A(b, myth_anchor)
        add(t, [Text(f"MYTH #{n}", t, X, 380, PB, 48, RED, "type"), Text(myth, t + .3, X, 600, DM, 80, PAPER, "fade", align="center"), Stamp("FALSE", A(b, fact_anchor) - .3, X, 860, 110, RED, -8)],
            bg="black", trans="whip", cam=(1.0, 1.05))
        t2 = A(b, fact_anchor) + .6
        its = [Text("FACT", t2, X, 360, AB, 110, GREEN, "slam"), *[Text(line, tt, X, 560 + i * 110, AB, 54, INK, "pop", align="center") for i, (line, tt) in enumerate(fact)]]
        if pic: its.append(Pic(pic, t2 + .3, X, 1100, .5, "pop"))
        add(t2, its, bg="paper", trans="cut", cam=(1.0, 1.05))
    pair(1, "Myth number one:", "\u201cNokia is dead.\u201d", "Fact: Nokia sold its phone", [("IT SOLD THE PHONES,", A(b, "not the company.")), ("NOT THE COMPANY", A(b, "not the company.") + .3),
         ("TOP 5G EQUIPMENT MAKER", A(b, "biggest makers of 5G"))], pic="tower")
    pair(2, "Myth number two:", "\u201cNokia never saw\nthe iPhone coming.\u201d", "Fact: According to former", [("TOUCHSCREEN PROTOTYPES", A(b, "touchscreen prototypes")), ("YEARS BEFORE 2007", A(b, "years before 2007.")),
         ("NOT LAUNCHED: TOO EXPENSIVE", A(b, "expensive to make."))], pic="drawer")
    pair(3, "Myth number three:", "\u201cMicrosoft\nkilled Nokia.\u201d", "Fact: Nokia's share", [("~40% IN 2008", A(b, "from about forty percent in 2008")), ("31% END OF 2010", A(b, "to thirty-one percent")),
         ("BEFORE THE MICROSOFT DEAL", A(b, "before the Microsoft deal."))])
    pair(4, "Myth number four:", "\u201cNokia was always\na phone company.\u201d", "Fact: It started", [("1865: A WOOD PULP MILL", A(b, "It started in 1865")), ("PAPER · BOOTS · TIRES", A(b, "paper, rubber boots,")),
         ("· CABLES ·", A(b, "and cables."))], pic="boot")
    t = A(b, "So what really killed")
    add(t, [Text("SO WHAT REALLY\nKILLED THE PHONES?", t, X, 460, AB, 70, PAPER, "slam", align="center"), Text("FEAR.", A(b, "found fear."), X, 720, AB, 200, RED, "slam"),
            Text("the truth arrived too late", A(b, "the truth arrived too late."), X, 960, DM, 70, GOLD, "fade"), Text("FULL CASE ON THE CHANNEL", A(b, "Full case on"), X, 1200, PB, 40, GOLD, "type")], bg="black", trans="flash", cam=(1.0, 1.08))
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
