# Case #006 · 23andMe · 3 shorts verticais (1080x1920) · dia ímpar: Who Killed It?, What Would You Do?, Then vs Now
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../motor"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bae import *
import icons_23andme  # noqa: F401
from icons_23andme import TEAL, PINK
HERE = os.path.dirname(os.path.abspath(__file__)); BL = json.load(open(HERE + "/blocks.json"))
X = 540

def s1():  # Who Killed It? · fila de suspeitos, cada um com ficha e veredito
    TL = Timeline(BL, HERE + "/audio", ["s1"], start=.3, tail=1.5); A = TL.A; b = "s1"
    E = Engine(1080, 1920, ticker=None); add = E.add
    add(0, [Text("WHO\nKILLED IT?", .05, X, 420, AB, 140, RED, "slam", align="center"), Text("CASE #006 · 23ANDME", .5, X, 640, PB, 40, GOLD, "type"),
            Pic("helix", A(b, "23andMe once held the DNA"), X, 1000, .5, "fade"),
            Text("15M+ DNA SAMPLES", A(b, "more than fifteen million people,"), X, 1300, AB, 56, PAPER, "fade"), Text("~$6B AT THE PEAK", A(b, "worth around six billion dollars."), X, 1400, AB, 56, GREEN, "fade")], bg="black", cam=(1.0, 1.05))
    add(A(b, "In 2025, it filed for bankruptcy."), [Text("2025", A(b, "In 2025,"), X, 520, AB, 160, PAPER, "pop"), Stamp("BANKRUPT", A(b, "it filed for bankruptcy."), X, 760, 120, RED, -8),
            Text("SO WHO\nKILLED IT?", A(b, "So who killed it?"), X, 1080, AB, 100, GOLD, "fade", align="center")], bg="red", trans="flash", cam=(1.0, 1.05))
    def suspect(n, who, anchor, pic, lines, verdict, vanchor, vcol=GREY, sc=.5):
        t = A(b, anchor)
        add(t, [Text(f"SUSPECT #{n}", t, X, 330, PB, 50, GOLD, "type"), Text(who, t + .3, X, 470, AB, 100, PAPER, "pop"), Pic(pic, t + .4, X, 760, sc, "pop"),
                *[Text(l, A(b, a), X, 1040 + i * 90, PM, 40, PAPER, "type", cps=45) for i, (l, a) in enumerate(lines)],
                Stamp(verdict, A(b, vanchor), X, 1420, 80, vcol, -6)], bg="grid", trans="whip", cam=(1.0, 1.04))
    suspect(1, "THE HACKERS", "Suspect number one:", "login", [("2023 · reused stolen passwords", "attackers reused stolen passwords,"), ("~6.9M people exposed", "about six point nine million people.")],
            "LOSING MONEY BEFORE", "But the company was already losing money", RED, .6)
    suspect(2, "THE REGULATORS", "Suspect number two:", "report", [("2013 · FDA: stop marketing", "the FDA ordered 23andMe"), ("hurt for years · then approvals", "That hurt for years,")],
            "RECOVERED", "the company recovered", GREEN, .45)
    suspect(3, "WALL STREET", "Suspect number three:", "dollar", [("2021 · SPAC at the bubble's peak", "went public through a SPAC"), ("stock fell below $1", "the stock fell below one dollar.")],
            "NOT THE ROOT CAUSE", "Painful, but not the root cause.", GREY, .8)
    add(A(b, "The real culprit is the product itself."), [Text("THE REAL CULPRIT", A(b, "The real culprit"), X, 340, AB, 80, RED, "slam"), Pic("tube", A(b, "is the product itself."), X, 700, .7, "pop"),
            Text("YOUR DNA NEVER CHANGES", A(b, "Your DNA never changes,"), X, 1020, AB, 54, PAPER, "fade"), Text("BUY ONCE. NEVER AGAIN.", A(b, "buys a test once and never again."), X, 1120, AB, 60, GOLD, "pop"),
            Text("a company that needed repeat customers", A(b, "a company that needed customers to keep paying,"), X, 1260, PM, 36, GREY, "type", cps=50)], bg="black", trans="cut", cam=(1.0, 1.05))
    add(A(b, "Everything else just sped up the ending."), [Text("EVERYTHING ELSE\nSPED UP THE ENDING", A(b, "Everything else just sped up the ending."), X, 520, AB, 70, PAPER, "fade", align="center"),
            Text("hackers · regulators · Wall Street", A(b, "The hackers, the regulators and Wall Street"), X, 780, PM, 40, GREY, "type", cps=45),
            Text("pushed a company already\nat the edge", A(b, "already standing at the edge."), X, 940, DM, 64, RED, "fade", align="center"),
            Text("FULL CASE ON THE CHANNEL", A(b, "Full case on the channel."), X, 1240, PB, 40, GOLD, "type")], bg="grid", trans="whip", cam=(1.0, 1.06))
    E.finalize(TL.TOTAL); return E, TL

def s2():  # What Would You Do? · cenário, duas portas, pausa com relógio e a resposta
    TL = Timeline(BL, HERE + "/audio", ["s2"], start=.3, tail=1.5); A = TL.A; b = "s2"
    E = Engine(1080, 1920, ticker=None); add = E.add
    add(0, [Text("WHAT WOULD\nYOU DO?", .05, X, 420, AB, 120, GOLD, "slam", align="center"), Text("2018", A(b, "It's 2018."), X, 700, AB, 160, PAPER, "pop"),
            Text("YOU RUN 23ANDME", A(b, "You run 23andMe."), X, 880, AB, 64, TEAL, "fade"), Pic("tube", A(b, "Millions of people have mailed you"), X, 1240, .6, "pop"),
            Text("millions of samples · most opted into research", A(b, "most of them agreed"), X, 1520, PM, 34, PAPER, "type", cps=50)], bg="black", cam=(1.0, 1.05))
    add(A(b, "But there is a problem."), [Text("THE PROBLEM", A(b, "But there is a problem."), X, 420, AB, 90, RED, "fade"), Text("almost nobody buys\na second DNA test", A(b, "Almost nobody buys a second DNA test,"), X, 640, DM, 70, PAPER, "fade", align="center"),
            Pic("kit", A(b, "kit sales won't grow forever."), X, 1000, .6, "pop")], bg="grid", trans="whip", cam=(1.0, 1.04))
    add(A(b, "A giant drug company,"), [Text("THE OFFER", A(b, "A giant drug company,"), X, 380, PB, 50, GOLD, "type"), Text("GLAXOSMITHKLINE", A(b, "GlaxoSmithKline,"), X, 520, AB, 70, PAPER, "fade"),
            Counter(0, 300, "${}M", A(b, "three hundred million dollars"), X, 780, d=1.2, size=190, color=GREEN), Text("to build medicines from your data", A(b, "to work together on new medicines"), X, 960, PM, 38, PAPER, "type", cps=45)],
        bg="black", trans="cut", cam=(1.0, 1.04))
    add(A(b, "You have two options."), [Text("TWO OPTIONS", A(b, "You have two options."), X, 300, AB, 80, PAPER, "fade"),
            Box(80, 420, 1000, 860, A(b, "Option one:"), outline=GOLD, w=6), Text("A · THE MOONSHOT", A(b, "Option one:"), X, 490, AB, 56, GOLD, "fade"),
            Text("take the money · build\nyour own drug unit", A(b, "Build your own drug development unit,"), X, 640, PM, 40, PAPER, "type", align="center", cps=45), Text("huge payoff?", A(b, "the payoff could be enormous."), X, 800, DM, 50, GREEN, "fade"),
            Box(80, 940, 1000, 1380, A(b, "Option two:"), outline=TEAL, w=6), Text("B · SMALL & CAREFUL", A(b, "Option two:"), X, 1010, AB, 56, TEAL, "fade"),
            Text("focus on the test ·\nprofit first", A(b, "Focus on the test,"), X, 1160, PM, 40, PAPER, "type", align="center", cps=45), Text("research on the side", A(b, "treat research as a side business."), X, 1320, DM, 50, GREY, "fade")],
        bg="grid", trans="whip", cam=(1.0, 1.03))
    add(A(b, "Think about it for a second."), [Pic("clock", A(b, "Think about it for a second."), X, 700, 1.0, "pop"), Text("A OR B?", A(b, "Think about it for a second."), X, 1080, AB, 120, GOLD, "pop")], bg="black", trans="cut", cam=(1.0, 1.08))
    add(A(b, "Here is what really happened."), [Text("WHAT REALLY HAPPENED", A(b, "Here is what really happened."), X, 340, AB, 60, PAPER, "fade"), Stamp("THEY CHOSE A", A(b, "23andMe took the deal"), X, 540, 90, GOLD, -6),
            Pic("flask", A(b, "built its own drug unit."), X, 820, .7, "pop"), Text("exciting · extremely expensive", A(b, "It was exciting, and extremely expensive."), X, 1040, PM, 40, PAPER, "type"),
            Text("10+ years per drug · no steady profit", A(b, "Drugs take more than a decade"), X, 1140, PM, 40, GREY, "type", cps=45)], bg="grid", trans="whip", cam=(1.0, 1.04))
    add(A(b, "In November 2024,"), [Text("NOVEMBER 2024", A(b, "In November 2024,"), X, 380, PB, 54, GOLD, "type"), Text("DRUG UNIT: SHUT", A(b, "it shut the unit down"), X, 540, AB, 70, RED, "pop"),
            Counter(0, 40, "-{}%", A(b, "cut forty percent of its staff."), X, 760, d=1.0, size=200, color=RED), Text("OF THE STAFF", A(b, "of its staff."), X, 900, PB, 44, PAPER, "type"),
            Stamp("BANKRUPT", A(b, "Four months later, it was bankrupt."), X, 1150, 120, RED, -8)], bg="red", trans="flash", cam=(1.0, 1.05))
    add(A(b, "Would you have taken the moonshot?"), [Text("WOULD YOU HAVE\nTAKEN THE MOONSHOT?", A(b, "Would you have taken the moonshot?"), X, 600, AB, 76, PAPER, "fade", align="center"),
            Text("TELL ME IN THE COMMENTS", A(b, "Tell me in the comments."), X, 900, PB, 44, GOLD, "type"), Text("FULL CASE ON THE CHANNEL", A(b, "Tell me in the comments.") + .8, X, 1100, PB, 40, GREY, "type")], bg="black", trans="cut", cam=(1.0, 1.06))
    E.finalize(TL.TOTAL); return E, TL

def s3():  # Then vs Now · tela dividida: em cima THEN (verde), embaixo NOW (vermelho)
    TL = Timeline(BL, HERE + "/audio", ["s3"], start=.3, tail=1.5); A = TL.A; b = "s3"
    E = Engine(1080, 1920, ticker=None); add = E.add
    add(0, [Text("THEN", .05, X, 520, AB, 190, GREEN, "slam"), Text("vs", .4, X, 720, DM, 90, PAPER, "fade"), Text("NOW", .7, X, 920, AB, 190, RED, "slam"),
            Text("CASE #006 · 23ANDME", 1.1, X, 1150, PB, 40, GOLD, "type")], bg="black", cam=(1.0, 1.05))
    def pair(n, top, bot, ta=None, ba=None, extra=()):
        t1 = A(b, "Then:", n); t2 = A(b, "Now:", n)
        add(t1, [Box(0, 260, 1080, 930, t1, fill=(14, 40, 30), anim="none"), Text("THEN", t1, 90, 320, AB, 60, GREEN, "fade", anchor="lm"),
                 *[Text(s, (A(b, a) if a else t1 + .3 + i * .5), X, 470 + i * 130, f, z, c, "fade", align="center") for i, (s, a, f, z, c) in enumerate(top)],
                 Box(0, 990, 1080, 1660, t2, fill=(50, 18, 16), anim="none"), Text("NOW", t2, 90, 1050, AB, 60, RED, "fade", anchor="lm"),
                 *[Text(s, (A(b, a) if a else t2 + .3 + i * .5), X, 1200 + i * 130, f, z, c, "fade", align="center") for i, (s, a, f, z, c) in enumerate(bot)], *extra],
            bg="grid", trans="whip" if n % 2 else "cut", cam=(1.0, 1.03))
    pair(1, [("2008", "2008.", AB, 90, PAPER), ("TIME: INVENTION OF THE YEAR", "Time magazine names", AB, 44, GOLD), ("backed by Google · $999 kit", "backed by Google,", PM, 40, PAPER), ("spit parties", "spit parties", DM, 60, PAPER)],
         [("BANKRUPTCY", "went through bankruptcy", AB, 90, RED), ("2025", "in 2025.", AB, 70, PAPER)])
    pair(2, [("2021 · SPAC", "2021.", AB, 80, PAPER), ("~$6 BILLION", "worth about six billion dollars.", AB, 110, GREEN), ("within days", "within days", DM, 56, PAPER)],
         [("$305 MILLION", "three hundred and five million dollars,", AB, 110, RED), ("sold at a bankruptcy auction", "sold in a bankruptcy auction", PM, 38, PAPER), ("to its founder's nonprofit", "to a nonprofit led by its own founder.", PM, 38, PAPER)])
    pair(3, [("15M+ CUSTOMERS' DNA", "more than fifteen million customers,", AB, 64, PAPER), ("\u201cwe'll keep it safe\u201d", "promised to keep it safe.", DM, 60, GOLD)],
         [("2023 BREACH: ~6.9M", "after a 2023 breach", AB, 64, RED), ("AGs: consider deleting", "attorneys general told customers", PM, 40, PAPER), ("~2M asked for deletion", "close to two million asked", AB, 54, GOLD)])
    pair(4, [("7 INDEPENDENT DIRECTORS", "seven independent directors", AB, 60, PAPER)],
         [("SEPT 2024", "in September 2024,", AB, 70, PAPER), ("ALL 7 QUIT", "all seven quit on the same day.", AB, 90, RED)],
         extra=[*[Pic("chair", A(b, "seven independent directors") + i * .12, 120 + i * 140, 760, .28, "pop") for i in range(7)]])
    pair(5, [("THE FUTURE OF MEDICINE", "the future of medicine.", AB, 60, GREEN)],
         [("a product customers", "a lesson in what happens", DM, 60, PAPER), ("ONLY NEED ONCE", "only need once.", AB, 80, RED)])
    add(A(b, "Same name, same website,"), [Pic("helix", A(b, "Same name, same website,"), X, 560, .5, "fade"), Text("SAME NAME.\nSAME WEBSITE.", A(b, "Same name, same website,"), X, 960, AB, 80, PAPER, "fade", align="center"),
            Text("a very different company", A(b, "a very different company."), X, 1180, DM, 64, GOLD, "fade"), Text("FULL AUTOPSY ON THE CHANNEL", A(b, "The full autopsy"), X, 1400, PB, 40, GOLD, "type")],
        bg="black", trans="flash", cam=(1.0, 1.06))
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
