# Case #007 · BlackBerry · 3 shorts verticais (1080x1920) · dia par: The Fatal Decision, By the Numbers, Myth vs Fact
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../motor"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bae import *
import icons_bb  # noqa: F401
from icons_bb import BLUE, NIGHT, LED, Bubble
HERE = os.path.dirname(os.path.abspath(__file__)); BL = json.load(open(HERE + "/blocks.json"))
X = 540
class Kit:
    """atalhos de um short: S = cena, T = texto, P = ilustração, A = instante da frase"""
    def __init__(s, b):
        s.b = b; s.TL = Timeline(BL, HERE + "/audio", [b], start=.3, tail=1.5); s.E = Engine(1080, 1920, ticker=None)
    def A(s, w, off=0.0): return s.TL.A(s.b, w, off=off)
    def at(s, w): return s.A(w) if isinstance(w, str) else w
    def T(s, txt, w, y, f=AB, z=60, c=PAPER, an="fade", x=X, **k): return Text(txt, s.at(w), x, y, f, z, c, an, align="center", **k)
    def P(s, k, w, x, y, sc=.6, an="pop", **q): return Pic(k, s.at(w), x, y, sc, an, **q)
    def S(s, w, items, bg="grid", tr="cut", z=1.05): return s.E.add(s.at(w), items, bg=bg, trans=tr, cam=(1.0, z))
    def done(s): s.E.finalize(s.TL.TOTAL); return s.E, s.TL

def s1():  # The Fatal Decision · contado como uma conversa de mensagens
    k = Kit("s1"); A, T, P, S = k.A, k.T, k.P, k.S
    S(0, [T("THE FATAL\nDECISION", .05, 400, z=130, c=RED, an="slam"), T("CASE #007 · BLACKBERRY", .5, 610, PB, 40, GOLD, "type"), P("berry", .7, X, 900, .75, "fade"), T("it said no to its\nown best idea", "It was saying no", 1220, DM, 64)], "black")
    S("In 2005, the company launched", [T("BBM · 2005", "In 2005, the company launched", 330, z=110), T("BLACKBERRY MESSENGER", "BlackBerry Messenger,", 450, PB, 46, GOLD, "type"), Bubble("free", A("It was free,"), 120, 640, "l", 60), Bubble("instant", A("it was instant,"), 960, 800, "r", 60, tread=A("when it was read.")),
        T("D = delivered", "was delivered", 960, PM, 46, GREY), T("R = read", "when it was read.", 1040, PM, 46, GREEN), T("some people stayed just for it", "some of them stayed with BlackBerry", 1200, DM, 60)], tr="whip")
    S("But by 2011,", [T("2011", "But by 2011,", 340, z=150, c=GOLD), P("berry", "customers in America were leaving", 270, 720, .75), T("→", "customers in America were leaving", 720, z=110, c=GREY), P("glass", "for the iPhone and Android,", 810, 720, .75), T("customers were leaving", "customers in America were leaving", 1060, DM, 72, RED)], "black")
    S("co-CEO Jim Balsillie had a plan.", [T("BALSILLIE'S PLAN", "co-CEO Jim Balsillie had a plan.", 340, z=80), Bubble("Put BBM on every\nphone in the world", A("He wanted to put BBM"), 960, 640, "r", 66, tread=A("turn it into the replacement")), T("the new text message", "turn it into the replacement", 940, DM, 76, GOLD)], tr="whip")
    S("Other people in the company", [T("THE FEAR", "Other people in the company", 340, z=80, c=RED), Bubble("If BBM works on an\niPhone, why would anyone\nbuy a BlackBerry?", A("If BBM works on an iPhone,"), 90, 680, "l", 62)], "black")
    S("In January 2012,", [T("JANUARY 2012", "In January 2012,", 340, PB, 58, GOLD, "type"), P("person", "a new CEO took over,", X, 650, .85, col=GOLD), T("a new CEO", "a new CEO took over,", 870, DM, 66), Stamp("PLAN CANCELED", A("he canceled the plan"), X, 1080, 92, RED, -6)], tr="whip")
    S("Balsillie left the board,", [P("person", "Balsillie left the board,", X, 620, .9, col=BLUE), T("BALSILLIE LEAVES\nTHE BOARD", "Balsillie left the board,", 960, z=72), T("he later said this was why", "this decision was the reason.", 1150, DM, 58, GREY)], "black")
    S("The new phones arrived in 2013,", [P("boxes", "The new phones arrived in 2013,", X, 680, 1.15, "slide_u"), T("2013: THE NEW PHONES FAIL", "and they failed.", 1090, z=56, c=RED)], tr="cut")
    S("BBM did finally come", [T("OCTOBER 2013", "BBM did finally come", 340, PB, 54, GOLD, "type"), T("BBM ARRIVES ON\nIPHONE & ANDROID", "to the iPhone and Android that October,", 520, z=70), T("too late", "but by then WhatsApp", 740, DM, 110, RED), T("WhatsApp: hundreds of\nmillions of users", "hundreds of millions of users.", 1000, DM, 72)], "black", "whip")
    S("Four months later,", [T("FACEBOOK BUYS WHATSAPP", "Facebook agreed to buy", 440, z=58), Counter(0, 19, "~${}B", A("about nineteen billion dollars."), X, 720, d=1.2, size=250, color=GREEN), T("February 2014", "Four months later,", 960, DM, 66, GREY)])
    S("BlackBerry protected the phone,", [T("PROTECTED\nTHE PHONE", "BlackBerry protected the phone,", 500, z=100), T("LOST THE\nMESSAGE", "and lost the message.", 830, z=100, c=RED), T("FULL CASE ON THE CHANNEL", "The full case", 1130, PB, 44, GOLD, "type")], "black", "flash")
    return k.done()

class Phone(El):
    """moldura de celular que fica na tela o tempo todo; a barra do topo conta os números"""
    def __init__(s, t0, n):
        s.t0 = t0; im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([90, 240, 990, 1290], radius=80, fill=(20, 24, 33, 255), outline=(88, 96, 114, 255), width=10)
        for i in range(8): d.rounded_rectangle([170 + i * 95, 310, 245 + i * 95, 326], radius=8, fill=(GOLD if i < n else (52, 58, 72)) + (255,))
        s.L = im
    def draw(s, c, t): paste(c, s.L, 0, 0, "lt")
def s2():  # By the Numbers · cada número é uma tela do mesmo celular
    k = Kit("s2"); A, T, P, S = k.A, k.T, k.P, k.S
    S(0, [Phone(0, 0), T("BY THE\nNUMBERS", .05, 590, z=130, c=GOLD, an="slam"), T("THE RISE AND FALL\nOF BLACKBERRY", .5, 860, PB, 50, PAPER, "type"), LED(.6, X, 1080, 26)], "black")
    def num(n, w, c, lab, lw, sub=None, sw=None, pic=None, bg="grid", col=GOLD):
        t = A(w); S(t, [Phone(t, n), *([P(pic[0], t + .15, X, 540, pic[1], "pop", **(pic[2] if len(pic) > 2 else {}))] if pic else []), c, T(lab, lw, 990, PB, 44, col, "type"), *([T(sub, sw or t + 1.6, 1150, DM, 54, GREY)] if sub else [])], bg, "whip" if n % 2 else "cut", 1.03)
    num(1, "Seven million.", Counter(0, 7, "~{}M", A("Seven million."), X, 830, d=.8, size=210, color=PAPER), "SUBSCRIBERS\nEND OF 2006", "how many subscribers", "just before the iPhone", "just before the iPhone", ("berry", .52))
    num(2, "Eighty-three billion dollars.", Counter(0, 83, "~${}B", A("Eighty-three billion dollars."), X, 780, d=1.2, size=200, color=GREEN), "MARKET VALUE\nJUNE 2008", "what the company was worth", "the most valuable in Canada", "the most valuable company in Canada.", ("dollar", .9), "black")
    num(3, "Forty-one percent.", Counter(0, 41, "{}%", A("Forty-one percent."), X, 840, d=1.0, size=210, color=BLUE), "OF U.S. SMARTPHONES\nEND OF 2009", "its share of American smartphones"); k.E.SC[-1].items.append(Dots(100, A("Forty-one percent."), 198, 420, 20, r=13, step=36, color=(64, 70, 84), d=.8, hi=41, hicol=BLUE))
    num(4, "Fifty-two million.", Counter(0, 52, "{}M", A("Fifty-two million."), X, 780, d=1.0, size=220, color=GREEN), "PHONES SHIPPED\nIN ITS RECORD YEAR", "how many phones it shipped", "4 years after the iPhone", "four years after", ("berry", .47, {"col": GREEN}), "black")
    num(5, "Four hundred and eighty-five", Counter(0, 485, "-${}M", A("Four hundred and eighty-five"), X, 800, d=1.2, size=180, color=RED), "CHARGE ON THE\nPLAYBOOK TABLET", "That's the charge it took", "no email app of its own", "without its own email app.", ("tablet", .62))
    num(6, "Nine hundred and sixty-five", Counter(0, 965, "-${}M", A("Nine hundred and sixty-five"), X, 800, d=1.2, size=180, color=RED), "LOST IN ONE QUARTER\n2013", "what it lost in a single quarter", "mostly unsold phones", "mostly because of unsold phones.", ("boxes", .62), "black")
    num(7, "Zero point zero percent.", Counter(20, 0, "{}%", A("Zero point zero percent."), X, 760, d=1.2, size=250, color=RED, dec=1), "OF THE WORLD'S SMARTPHONES\nEND OF 2016", "its share of the world's", "after rounding", "after rounding.")
    S("And one last number,", [Phone(A("And one last number,"), 7), T("ONE LAST NUMBER", "And one last number,", 640, z=72), T("a strange ending", "a strange ending.", 800, DM, 76, GOLD)], "black")
    num(8, "Two hundred and seventy-five million.", Counter(0, 275, "{}M", A("Two hundred and seventy-five million."), X, 800, d=1.2, size=210, color=GREEN), "VEHICLES RUNNING\nQNX SOFTWARE", "how many vehicles", "bought by BlackBerry in 2010", "a company BlackBerry bought", ("car", .85, {"col": GREEN}))
    S("The phones are gone,", [Phone(A("The phones are gone,"), 8), T("the phones are gone", "The phones are gone,", 520, DM, 76, GREY), T("CHECK YOUR CAR", "a little BlackBerry in your car.", 680, z=74, c=GREEN), P("car", "a little BlackBerry in your car.", X, 900, .9, "slide_l"), T("FULL CASE ON THE CHANNEL", "The full case", 1150, PB, 44, GOLD, "type")], "black", "flash")
    return k.done()

def s3():  # Myth vs Fact · duas curvas que se cruzam: assinantes no mundo x fatia nos EUA
    k = Kit("s3"); A, T, P, S = k.A, k.T, k.P, k.S
    S(0, [T("MYTH", .05, 370, z=190, c=RED, an="slam"), P("glass", .3, 330, 760, .75), T("→", .5, 760, z=100, c=GREY), P("berry", .5, 760, 760, .75, col=RED), T("“the iPhone killed\nBlackBerry overnight”", .5, 1130, DM, 72)], "black")
    S("Fact: BlackBerry had its best year", [T("FACT", "Fact: BlackBerry had its best year", 370, z=190, c=GREEN, an="slam"), T("BEST YEAR EVER:\n4 YEARS AFTER\nTHE IPHONE", "BlackBerry had its best year ever", 740, z=90), T("fiscal year ended February 2011", "four years after the iPhone", 1000, PM, 42, GREY, "type")], "green", "whip")
    S("In January 2007,", [T("SUBSCRIBERS", "In January 2007,", 320, PB, 52, GOLD, "type"), T("JANUARY 2007", "In January 2007,", 470, PM, 40, GREY), Box(140, 510, 210, 640, A("around seven million subscribers."), fill=BLUE), Text("~7M", A("around seven million subscribers."), 250, 575, AB, 100, PAPER, "fade", "lm"),
        T("SEPTEMBER 2012", "By September 2012,", 790, PM, 40, GREY), Box(140, 830, 940, 960, A("it had eighty million."), fill=GREEN), T("80M", "it had eighty million.", 1080, z=150, c=GREEN)], "black")
    S("In its record year,", [T("THE RECORD YEAR", "In its record year,", 340, z=76, c=GOLD), Counter(0, 52.3, "{}M", A("more than fifty million phones"), X, 580, d=1.0, size=190, dec=1), T("phones shipped", "more than fifty million phones", 720, DM, 64, GREY), Counter(0, 3.4, "${}B", A("three point four billion dollars"), X, 940, d=1.0, size=190, color=GREEN, dec=1), T("profit", "three point four billion dollars", 1080, DM, 64, GREY)], tr="whip")
    S("So what really happened?", [T("SO WHAT REALLY\nHAPPENED?", "So what really happened?", 620, z=90), T("two things at once", "Two things were going on at once.", 860, DM, 80, GOLD)], "black")
    S("Around the world,", [T("AROUND THE WORLD", "Around the world,", 340, z=76, c=GREEN), Line([(160, 1000), (380, 900), (600, 730), (920, 480)], A("people were buying their first smartphone,"), d=2.0, color=GREEN, w=14), T("first-time buyers", "people were buying their first smartphone,", 1090, DM, 70), T("affordable · sales go up", "the affordable choice.", 1190, PM, 44, GREY, "type")])
    S("But in the United States,", [T("IN THE U.S.", "But in the United States,", 340, z=90, c=RED), T("JULY 2010", "In July 2010,", 490, PM, 40, GREY), Box(140, 530, 900, 650, A("almost forty percent"), fill=BLUE), T("39.3%", "almost forty percent", 730, z=100, c=BLUE), T("JULY 2011", "A year later,", 860, PM, 40, GREY), Box(140, 900, 560, 1020, A("less than twenty-two."), fill=RED), T("21.7%", "less than twenty-two.", 1100, z=100, c=RED), T("share of smartphones · comScore", "In July 2010,", 1210, PM, 34, GREY)], "black", "whip")
    S("The record sales covered up", [T("RECORD SALES HID\nTHE PROBLEM", "The record sales covered up", 560, z=82), T("...and gave the bosses\na reason to wait", "gave the people in charge", 850, DM, 76, GOLD)])
    S("Here's another part of the myth:", [T("MYTH #2", "Here's another part of the myth:", 380, z=130, c=RED, an="slam"), T("“BlackBerry never tried\na touchscreen”", "BlackBerry never tried a touchscreen.", 660, DM, 76)], "black")
    S("It did, in 2008,", [T("IT DID: 2008", "It did, in 2008,", 330, z=100, c=GREEN), P("glass", "It was called the Storm,", X, 730, .85, "slide_u", col=RED), T("BLACKBERRY STORM", "It was called the Storm,", 1060, z=68), T("virtually every unit had to be\nreplaced, one book says", "according to one book,", 1190, DM, 54, RED)], tr="whip")
    S("The iPhone didn't kill", [T("NOT OVERNIGHT", "The iPhone didn't kill", 480, z=96), T("it took years, and for most\nof them, business looked great", "It took years,", 720, DM, 62, GOLD), T("FULL CASE ON THE CHANNEL", "The full case", 1000, PB, 44, GOLD, "type")], "black", "flash")
    return k.done()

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
