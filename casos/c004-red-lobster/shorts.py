# Case #004 · Red Lobster · 3 shorts verticais (1080x1920) · dia ímpar: Who Killed It?, What Would You Do?, Then vs Now
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../motor"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bae import *
import icons_rl  # noqa: F401
HERE = os.path.dirname(os.path.abspath(__file__)); BL = json.load(open(HERE + "/blocks.json"))
X = 540

def s1():  # Who Killed It? · fila de suspeitos
    TL = Timeline(BL, HERE + "/audio", ["s1"], start=.3, tail=1.5); A = TL.A; b = "s1"
    E = Engine(1080, 1920, ticker=None); add = E.add
    add(0, [Text("WHO\nKILLED IT?", .05, X, 480, AB, 140, RED, "slam", align="center"), Text("CASE #004 · RED LOBSTER", .5, X, 720, PB, 38, GOLD, "type"),
            Pic("lobster", .8, X, 1020, .7, "pop"), Text("BANKRUPT · MAY 2024", A(b, "filed for bankruptcy in May 2024."), X, 1300, AB, 56, PAPER, "fade")], bg="black", cam=(1.0, 1.06))
    add(A(b, "Let's line up the suspects."), [Text("THE SUSPECTS", A(b, "Let's line up the suspects."), X, 380, AB, 90, PAPER, "fade"),
            Pic("plate", A(b, "Let's line up the suspects.") + .3, X, 640, .55, "pop"), Pic("can", A(b, "Let's line up the suspects.") + .6, 300, 960, .6, "pop"), Pic("house", A(b, "Let's line up the suspects.") + .9, 780, 960, .5, "pop"),
            Text("#1 · #2 · #3", A(b, "Let's line up the suspects.") + 1.2, X, 1200, PB, 50, GOLD, "type")], bg="grid", trans="whip", cam=(1.0, 1.05))
    def suspect(n, anchor, name, pic, facts, verdict_anchor, verdict, vcol):
        t = A(b, anchor)
        its = [Text(f"SUSPECT #{n}", t, X, 330, PB, 50, GOLD, "type"), Text(name, t + .2, X, 470, AB, 90, PAPER, "fade"), Pic(pic, t + .3, X, 740, .8, "pop")]
        its += [Text(f, A(b, a), X, 1000 + i * 90, PM, 40, PAPER, "type", cps=45) for i, (f, a) in enumerate(facts)]
        its.append(Stamp(verdict, A(b, verdict_anchor), X, 1300, 80, vcol, -6))
        add(t, its, bg="grid" if n % 2 else "black", trans="whip" if n % 2 else "cut", cam=(1.0, 1.05))
    suspect(1, "Suspect number one", "ENDLESS SHRIMP", "plate", [("$20 · all you can eat", "twenty-dollar, all-you-can-eat"), ("made permanent in 2023", "made its twenty-dollar"),
            ("-$11M in one quarter", "lost more than eleven million")], "Guilty? It hurt,", "ACCOMPLICE", GOLD)
    suspect(2, "Suspect number two", "THE OWNER", "can", [("Thai Union: owner AND supplier", "controlled Red Lobster and also sold it shrimp."),
            ("\"outsized influence\" · filing", "outsized influence")], "Suspicious, but", "UNPROVEN", GREY)
    suspect(3, "Suspect number three", "THE LEASES", "house", [("~500 buildings sold for $1.5B", "about five hundred of its buildings"), ("25-year leases · rent +2%/yr", "twenty-five year leases,"),
            ("$190M+ rent a year by 2024", "more than one hundred and ninety million")], "The verdict?", "PRIME SUSPECT", RED)
    t = A(b, "The verdict?")
    add(t, [Text("THE VERDICT", t, X, 380, AB, 100, GOLD, "fade"), Text("the shrimp was\nthe witness\neveryone saw", A(b, "The shrimp was the witness"), X, 680, DM, 80, PAPER, "fade", align="center"),
            Text("THE LEASES WERE\nTHE SLOW POISON", A(b, "The leases were the slow poison."), X, 1020, AB, 80, RED, "fade", align="center"),
            Text("FULL CASE ON THE CHANNEL", A(b, "The full case"), X, 1260, PB, 40, GOLD, "type")], bg="black", trans="flash", cam=(1.0, 1.07))
    E.finalize(TL.TOTAL); return E, TL

def s2():  # What Would You Do? · a decisão vira pergunta
    TL = Timeline(BL, HERE + "/audio", ["s2"], start=.3, tail=1.5); A = TL.A; b = "s2"
    E = Engine(1080, 1920, ticker=None); add = E.add
    add(0, [Text("WHAT WOULD\nYOU DO?", .05, X, 470, AB, 130, GOLD, "slam", align="center"), Text("2023 · YOU RUN RED LOBSTER", .5, X, 700, PB, 38, PAPER, "type"),
            Text("visits falling", A(b, "Visits are falling,"), X, 900, PM, 44, RED, "type"), Text("costs rising", A(b, "costs are rising,"), X, 980, PM, 44, RED, "type"),
            Text("your owner supplies your shrimp", A(b, "your owner is a seafood company"), X, 1060, PM, 40, GREY, "type", cps=45)], bg="black", cam=(1.0, 1.05))
    add(A(b, "Your team brings you an idea."), [Text("THE IDEA", A(b, "Your team brings you an idea."), X, 360, AB, 90, PAPER, "fade"), Pic("plate", A(b, "Endless Shrimp has always worked"), X, 640, .9, "pop"),
            Text("ENDLESS SHRIMP", A(b, "Endless Shrimp has always worked"), X, 880, AB, 70, GOLD, "fade"), Text("PERMANENT?", A(b, "So why not make it permanent?"), X, 1040, AB, 100, RED, "pop"),
            Text("$20 · every day · all year", A(b, "Twenty dollars, all you can eat,"), X, 1180, PM, 42, PAPER, "type")], bg="grid", trans="whip", cam=(1.0, 1.05))
    add(A(b, "Option one is"), [Box(90, 380, 990, 760, A(b, "Option one is"), outline=GREEN, w=6), Text("OPTION 1", A(b, "Option one is"), X, 460, AB, 70, GREEN, "fade"),
            Text("make it permanent,\nbet on drinks & dessert", A(b, "make it permanent"), X, 620, PM, 40, PAPER, "type", align="center", cps=45),
            Box(90, 860, 990, 1240, A(b, "Option two is"), outline=GOLD, w=6), Text("OPTION 2", A(b, "Option two is"), X, 940, AB, 70, GOLD, "fade"),
            Text("keep it short,\nprotect your margins", A(b, "keep it as a short promotion"), X, 1100, PM, 40, PAPER, "type", align="center", cps=45)], bg="black", trans="cut", cam=(1.0, 1.03))
    add(A(b, "Before you answer,"), [Text("ONE MORE FACT", A(b, "Before you answer,"), X, 360, AB, 80, PAPER, "fade"), Text("2003", A(b, "in 2003,"), X, 520, AB, 150, GOLD, "pop"),
            Pic("crab", A(b, "all-you-can-eat snow crab."), X, 800, .8, "pop"), Counter(0, 3.3, "-${}M", A(b, "about three point three million"), X, 1070, d=1.0, size=130, color=RED, dec=1),
            Text("in 7 weeks · then pulled", A(b, "in seven weeks"), X, 1200, PM, 42, PAPER, "type")], bg="grid", trans="whip", cam=(1.0, 1.05))
    t = A(b, "So, what would you do?")
    add(t, [Text("WHAT WOULD\nYOU DO?", t, X, 560, AB, 120, GOLD, "fade", align="center"), Text("1 or 2? comment below", t + .6, X, 820, PM, 44, PAPER, "type"),
            Counter(3, 0, "{}", t + .4, X, 1060, d=2.2, size=200, color=RED)], bg="black", trans="flash", cam=(1.0, 1.08))
    add(A(b, "Here's what really happened."), [Text("WHAT HAPPENED", A(b, "Here's what really happened."), X, 360, PB, 50, GOLD, "type"), Text("OPTION 1", A(b, "chose option one,"), X, 520, AB, 130, GREEN, "pop"),
            Text("CEO Paul Kenny · \"significant pushback\"", A(b, "despite significant pushback"), X, 680, PM, 36, PAPER, "type", cps=45),
            Text("far more guests picked it", A(b, "Far more guests picked the deal"), X, 800, DM, 60, PAPER, "fade"),
            Counter(0, 11, "-${}M", A(b, "more than eleven million dollars"), X, 980, d=1.0, size=150, color=RED), Text("in one quarter", A(b, "in one quarter,"), X, 1100, PM, 40, PAPER, "type"),
            Stamp("BANKRUPT", A(b, "it filed for bankruptcy."), X, 1260, 90, RED, -8)], bg="red", trans="whip", cam=(1.0, 1.04))
    add(A(b, "The full case"), [Pic("lobster", A(b, "The full case"), X, 640, .7, "pop"), Text("FULL CASE ON THE CHANNEL", A(b, "The full case"), X, 1000, PB, 44, GOLD, "type")], bg="grid", trans="cut", cam=(1.0, 1.06))
    E.finalize(TL.TOTAL); return E, TL

def s3():  # Then vs Now · tela dividida
    TL = Timeline(BL, HERE + "/audio", ["s3"], start=.3, tail=1.5); A = TL.A; b = "s3"
    E = Engine(1080, 1920, ticker=None); add = E.add
    add(0, [Text("THEN", .05, X, 440, AB, 180, GREEN, "slam"), Text("vs", .3, X, 600, DM, 100, PAPER, "pop"), Text("NOW", .5, X, 760, AB, 180, RED, "slam"),
            Pic("lobster", .9, X, 1080, .55, "pop"), Text("RED LOBSTER", 1.2, X, 1300, PB, 44, GOLD, "type")], bg="black", cam=(1.0, 1.05))
    add(A(b, "Then, in 2014,"), [Text("THEN · 2014", A(b, "Then, in 2014,"), X, 330, PB, 54, GREEN, "type"), Counter(0, 706, "{}", A(b, "seven hundred and six restaurants"), X, 520, d=1.4, size=200, color=PAPER),
            Text("RESTAURANTS · US & CANADA", A(b, "seven hundred and six restaurants"), X, 680, PB, 36, PAPER, "type"),
            Counter(0, 2.1, "${}B", A(b, "two point one billion dollars."), X, 880, d=1.0, size=130, color=GREEN, dec=1), Text("sale price · Darden flagship", A(b, "It is the flagship"), X, 1010, PM, 40, GREY, "type"),
            Text("owns hundreds of its buildings", A(b, "It owns hundreds of its own buildings,"), X, 1110, PM, 40, PAPER, "type", cps=45), Pic("biscuit", A(b, "Cheddar Bay Biscuits"), X, 1290, .55, "pop")],
        bg="green", trans="whip", cam=(1.0, 1.04))
    add(A(b, "Now, the buildings are gone."), [Text("NOW", A(b, "Now, the buildings are gone."), X, 330, AB, 110, RED, "slam"), Pic("house", A(b, "the buildings are gone."), X, 560, .6, "pop"),
            Stamp("SOLD & RENTED BACK", A(b, "rented back on long leases"), X, 820, 64, RED, -6),
            Counter(0, 190, "${}M+", A(b, "more than one hundred and ninety million"), X, 1040, d=1.2, size=130, color=RED), Text("rent per year by 2024", A(b, "a year. The seafood"), X, 1160, PM, 40, PAPER, "type")],
        bg="black", trans="cut", cam=(1.0, 1.04))
    add(A(b, "The seafood company that later"), [Pic("can", A(b, "The seafood company that later"), X, 500, .8, "pop"), Text("THAI UNION WALKED AWAY", A(b, "walked away"), X, 720, AB, 56, PAPER, "fade"),
            Counter(0, 530, "-${}M", A(b, "about five hundred and thirty million"), X, 900, d=1.2, size=130, color=RED), Text("written off", A(b, "wrote off"), X, 1030, PM, 40, GREY, "type")],
        bg="grid", trans="whip", cam=(1.0, 1.04))
    add(A(b, "In May 2024,"), [Pic("locked", A(b, "close to a hundred restaurants"), X, 560, .7, "pop"), Text("~100 CLOSED OVERNIGHT", A(b, "close to a hundred restaurants"), X, 860, AB, 60, RED, "fade"),
            Pic("tag", A(b, "equipment was auctioned off."), X, 1060, .6, "pop", rot=-8), Stamp("BANKRUPT", A(b, "The chain went bankrupt"), X, 1260, 90, RED, -6)], bg="red", trans="cut", cam=(1.0, 1.05))
    add(A(b, "Today it is still open,"), [Text("TODAY", A(b, "Today it is still open,"), X, 330, PB, 54, GOLD, "type"), Counter(706, 550, "~{}", A(b, "about five hundred and fifty locations,"), X, 520, d=1.4, size=200, color=GOLD),
            Text("LOCATIONS (REPORTED, 2026)", A(b, "about five hundred and fifty locations,"), X, 680, PB, 34, PAPER, "type"), Text("owned by its former lenders", A(b, "Today it is still open,"), X, 780, PM, 38, GREY, "type"),
            Text("still turning around", A(b, "still trying to turn things around."), X, 880, DM, 60, PAPER, "fade")], bg="grid", trans="whip", cam=(1.0, 1.04))
    add(A(b, "The biscuits survived."), [Pic("biscuit", A(b, "The biscuits survived."), X, 600, 1.1, "pop"), Text("THE BISCUITS SURVIVED.", A(b, "The biscuits survived."), X, 860, AB, 64, GOLD, "fade"),
            Text("THE EMPIRE DIDN'T.", A(b, "The empire did not."), X, 980, AB, 64, RED, "fade"), Text("FULL CASE ON THE CHANNEL", A(b, "The full case"), X, 1200, PB, 40, GOLD, "type")], bg="black", trans="flash", cam=(1.0, 1.07))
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
