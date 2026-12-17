# Case #001 · Kodak · 3 shorts verticais (1080x1920): Fatal Decision, By the Numbers, Myth vs Fact
# zona segura: elementos entre y 300 e 1250; legenda queimada perto de y 1420
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../motor"))
from bae import *
HERE = os.path.dirname(os.path.abspath(__file__)); BL = json.load(open(HERE + "/blocks.json"))
X = 540

def s1():
    TL = Timeline(BL, HERE + "/audio", ["s1"], start=.3, tail=1.5); A = TL.A; b = "s1"
    E = Engine(1080, 1920, ticker=None); add = E.add
    add(0, [Text("THE FATAL\nDECISION", .05, X, 560, AB, 120, RED, "slam", align="center"), Text("CASE #001 · KODAK", .5, X, 820, PB, 40, GOLD, "type"),
            Text("ONE MEETING", A(b, "One meeting."), X, 1000, AB, 64, PAPER, "pop"), Text("ONE BOX", A(b, "One box."), X, 1090, AB, 64, PAPER, "pop"), Text("ONE DECISION", A(b, "One decision"), X, 1180, AB, 64, RED, "slam")],
        bg="black", cam=(1.0, 1.06))
    add(A(b, "Rochester, New York,"), [Text("ROCHESTER · 1975", A(b, "Rochester, New York,"), X, 360, PB, 44, GOLD, "type"), Pic("camera75", A(b, "puts an eight-pound box"), X, 680, 1.4, "pop"),
            Text("~8 LB", A(b, "eight-pound box"), 300, 1000, AB, 90, PAPER, "slam"), Counter(0, 23, "{} SEC", A(b, "twenty-three seconds"), 780, 1000, d=1.0, size=90, color=GOLD),
            Text("PER PHOTO · ON CASSETTE", A(b, "onto a cassette tape."), X, 1130, PB, 36, GREY, "fade")], bg="black", trans="whip", cam=(1.0, 1.05))
    add(A(b, "It is the world's first"), [Text("THE WORLD'S\nFIRST DIGITAL\nCAMERA", A(b, "It is the world's first"), X, 700, AB, 110, GREEN, "slam", align="center")], bg="black", trans="flash", cam=(1.0, 1.1))
    add(A(b, "And the room has to decide"), [Text("THE ROOM\nHAS TO DECIDE", A(b, "And the room has to decide"), X, 520, AB, 110, PAPER, "slam", align="center"),
            Line([(140, 900), (540, 900)], A(b, "what to do with it."), d=.4, color=GREY, w=6, dot=False), Text("?", A(b, "what to do with it.") + .2, X, 1000, AB, 200, GOLD, "pop")], bg="black", trans="cut", cam=(1.0, 1.08))
    add(A(b, "Here's the problem."), [Text("THE PROBLEM", A(b, "Here's the problem."), X, 360, PB, 48, RED, "type"), Pic("film", A(b, "Kodak makes its money from film."), X, 620, 1.0, "pop"),
            Text("ANOTHER ROLL", A(b, "another roll,"), X, 900, AB, 70, PAPER, "pop"), Text("MORE PAPER · MORE CHEMICALS", A(b, "more paper,"), X, 1010, PB, 38, GREY, "fade"),
            Text("MORE CASH", A(b, "more cash"), X, 1120, AB, 80, GREEN, "slam")], bg="black", trans="whip", cam=(1.0, 1.05))
    add(A(b, "A camera that needs no film"), [Text("NO FILM\n=\nNO KODAK", A(b, "A camera that needs no film"), X, 720, AB, 150, RED, "slam", align="center")], bg="red", trans="glitch", cam=(1.0, 1.1))
    add(A(b, "So the decision is made."), [Card("DECISION · 1975", "Protect film first.\nPatent it.\nStudy it.\nKeep it away from\nthe main business.", A(b, "So the decision is made."), X, 700, 900, 620, rot=-2, cps=30, stampt=A(b, "don't tell anyone.") , stamp_txt="BURIED")],
        bg="black", trans="cut", cam=(1.0, 1.05))
    add(A(b, "Kodak would get"), [Text("1981", A(b, "a written warning in 1981"), X, 480, AB, 220, GOLD, "slam"), Text("INTERNAL WARNING:", A(b, "a written warning"), X, 680, PB, 44, PAPER, "fade"),
            Text("DIGITAL IN ~10 YEARS", A(b, "about ten years."), X, 780, AB, 70, RED, "slam"), Text("KODAK KEPT CHOOSING FILM", A(b, "keep choosing film anyway."), X, 1000, PB, 40, GREY, "type")], bg="black", trans="whip", cam=(1.0, 1.06))
    add(A(b, "Thirty-seven years"), [Counter(1975, 2012, "{}", A(b, "Thirty-seven years"), X, 620, d=2.0, size=220, color=PAPER, col_to=RED), Stamp("BANKRUPT", A(b, "filed for bankruptcy."), X, 900, 120, RED, -10)],
        bg="black", trans="cut", cam=(1.0, 1.08))
    add(A(b, "The future was on the table."), [Text("THE FUTURE WAS\nON THE TABLE.", A(b, "The future was on the table."), X, 560, DM, 96, PAPER, "fade", align="center"),
            Text("THEY CHOSE\nTHE PAST.", A(b, "They chose the past."), X, 880, AB, 120, RED, "slam", align="center"), Text("FULL CASE ON THE CHANNEL", A(b, "Full case on"), X, 1150, PB, 40, GOLD, "type")], bg="black", trans="flash", cam=(1.0, 1.08))
    E.finalize(TL.TOTAL); return E, TL

def s2():
    TL = Timeline(BL, HERE + "/audio", ["s2"], start=.3, tail=1.5); A = TL.A; b = "s2"
    E = Engine(1080, 1920, ticker=None); add = E.add
    def num(anchor, a, bb, fmt, label, col=GREEN, dec=0, extra=(), bg="grid", key=None):
        t = A(b, anchor)
        add(t, [Counter(a, bb, fmt, t + .05, X, 560, d=1.0, size=200 if len(fmt.format(bb)) < 6 else 130, color=col, dec=dec), Text(label, t + .4, X, 820, PB, 42, PAPER, "type", align="center", cps=45), *extra],
            bg=bg, trans="whip", cam=(1.0, 1.06))
    add(0, [Text("BY THE\nNUMBERS", .05, X, 560, AB, 140, GOLD, "slam", align="center"), Text("KODAK'S COLLAPSE", .5, X, 820, PB, 48, PAPER, "type"), Line([(140, 1000), (400, 960), (600, 1000), (800, 1140), (940, 1230)], .9, d=2.0, color=GREEN, w=10, turn=2)],
        bg="grid", cam=(1.0, 1.05))
    num("One dollar.", 0, 1, "${}", "THE BROWNIE CAMERA · 1900", GREEN, extra=[Pic("brownie", A(b, "One dollar.") + .3, X, 1080, .8, "pop")])
    num("Ninety percent.", 0, 90, "{}%", "OF ALL FILM SOLD IN THE U.S.\nMID-1970s", GOLD, extra=[Bars([("", 90, GOLD, "")], A(b, "Ninety percent.") + .3, x0=140, y0=1000, w=800, h=80, vmax=100)])
    num("Twenty-three seconds.", 0, 23, "{} SEC", "TO SAVE ONE PHOTO ON THE FIRST\nDIGITAL CAMERA · 1975", PAPER, extra=[Pic("cassette", A(b, "Twenty-three seconds.") + .5, X, 1080, .8, "pop")])
    num("Ten. The years", 0, 10, "{}", "YEARS KODAK'S OWN 1981 REPORT\nSAID IT HAD TO PREPARE", GOLD)
    num("Nine hundred and twenty-five", 0, 925, "${}M", "PAID TO POLAROID · 1991\nAFTER LOSING A PATENT WAR", RED)
    num("One hundred and forty-five", 0, 145000, "{}", "EMPLOYEES AT THE PEAK\nLATE 1980s", PAPER, extra=[Dots(400, A(b, "One hundred and forty-five") + .4, 160, 980, 20, r=7, step=40, color=GREEN, d=1.5)])
    num("Thirty billion dollars.", 0, 30, "${}B", "WHAT THE MARKET SAID KODAK\nWAS WORTH · LATE 1990s", GREEN)
    t = A(b, "Then the line turns red.")
    add(t, [Line([(100, 500), (400, 420), (560, 460), (700, 700), (860, 980), (980, 1200)], t, d=1.4, color=GREEN, w=14, turn=2), Text("THEN THE LINE\nTURNS RED.", t + .2, X, 1250, AB, 90, RED, "slam", align="center")],
        bg="grid", trans="glitch", cam=(1.0, 1.06))
    t = A(b, "January 19, 2012.")
    add(t, [Text("JANUARY 19, 2012", t, X, 520, DM, 90, PAPER, "type", cps=18), Stamp("BANKRUPT", A(b, "Kodak files for bankruptcy."), X, 800, 130, RED, -10)], bg="red", trans="flash", cam=(1.0, 1.08))
    num("Five hundred and twenty-five", 0, 525, "${}M", "FOR 1,000+ DIGITAL IMAGING\nPATENTS · 2012", RED, extra=[Pic("patent", A(b, "Five hundred and twenty-five") + .4, X, 1090, .6, "pop")])
    num("And thirteen.", 0, 13, "{}", "INSTAGRAM EMPLOYEES WHEN IT SOLD\nFOR $1 BILLION · APRIL 2012", GREEN, extra=[Dots(13, A(b, "And thirteen.") + .4, 220, 1020, 7, r=26, step=106, color=GREEN, d=.8)])
    t = A(b, "Every number tells")
    add(t, [Text("EVERY NUMBER\nTELLS THE\nSAME STORY", t, X, 640, AB, 110, PAPER, "slam", align="center"), Text("FULL CASE ON THE CHANNEL", A(b, "Full case on"), X, 1050, PB, 40, GOLD, "type")], bg="grid", trans="whip", cam=(1.0, 1.08))
    E.finalize(TL.TOTAL); return E, TL

def s3():
    TL = Timeline(BL, HERE + "/audio", ["s3"], start=.3, tail=1.5); A = TL.A; b = "s3"
    E = Engine(1080, 1920, ticker=None); add = E.add
    add(0, [Text("MYTH", .05, X, 480, AB, 190, RED, "slam"), Text("vs", .3, X, 640, DM, 100, INK, "pop"), Text("FACT", .5, X, 800, AB, 190, GREEN, "slam"),
            Text("WHY KODAK REALLY DIED", A(b, "Most of them are wrong.") - .6, X, 1050, PB, 44, INK, "type")], bg="paper", cam=(1.0, 1.05))
    def pair(n, myth_anchor, myth, fact_anchor, fact, extra=()):
        t = A(b, myth_anchor)
        add(t, [Text(f"MYTH #{n}", t, X, 380, PB, 48, RED, "type"), Text(myth, t + .3, X, 600, DM, 82, INK, "fade", align="center"), Stamp("FALSE", A(b, fact_anchor) - .3, X, 820, 110, RED, -8)],
            bg="paper", trans="whip", cam=(1.0, 1.05))
        t2 = A(b, fact_anchor) + .6
        add(t2, [Text("FACT", t2, X, 380, AB, 110, GREEN, "slam"), *[Text(line, tt, X, 600 + i * 120, AB, 64, PAPER, "pop", align="center") for i, (line, tt) in enumerate(fact)], *extra],
            bg="green", trans="cut", cam=(1.0, 1.05))
    pair(1, "Myth number one:", "\u201cKodak ignored\ndigital photography.\u201d", "Fact: Kodak invented", [("INVENTED THE DIGITAL", A(b, "Kodak invented the digital camera,")), ("CAMERA IN 1975", A(b, "in 1975.")),
         ("PATENTED IT", A(b, "It patented it,")), ("PREDICTED THE SWITCH", A(b, "in 1981 its own"))])
    pair(2, "Myth number two:", "\u201cKodak never made\ndigital cameras.\u201d", "Fact: By the mid-2000s,", [("A TOP-SELLING DIGITAL", A(b, "one of the best-selling")), ("CAMERA BRAND IN THE U.S.", A(b, "brands in America.")),
         ("EASYSHARE", A(b, "Its EasyShare cameras"))])
    pair(3, "Myth number three:", "\u201cKodak was just too\nslow and too dumb.\u201d", "Fact: Kodak was full", [("BRILLIANT SCIENTISTS", A(b, "brilliant scientists.")), ("THE PROBLEM:", A(b, "The problem was")),
         ("THE BUSINESS MODEL", A(b, "the business model.")), ("FILM: $ EVERY PHOTO", A(b, "Film made money")), ("DIGITAL: $ ONCE", A(b, "A digital camera made money once,"))])
    pair(4, "Myth number four:", "\u201cKodak\ndisappeared.\u201d", "Fact: Kodak is still alive.", [("STILL ALIVE", A(b, "Kodak is still alive.")), ("OUT OF BANKRUPTCY 2013", A(b, "came out of bankruptcy")),
         ("SMALLER · PRINTING", A(b, "a much smaller company"))])
    t = A(b, "So what really killed Kodak?")
    add(t, [Text("SO WHAT REALLY\nKILLED KODAK?", t, X, 460, AB, 90, PAPER, "slam", align="center"), Text("NOT IGNORANCE.", A(b, "Not ignorance."), X, 720, AB, 80, GREY, "slam"),
            Text("SUCCESS.", A(b, "Success."), X, 900, AB, 170, RED, "slam"), Text("FULL CASE ON THE CHANNEL", A(b, "Full case on"), X, 1150, PB, 40, GOLD, "type")], bg="black", trans="flash", cam=(1.0, 1.08))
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
