# Case #003 · Nokia · vídeo longo (1920x1080)
# Estrutura própria: arquivo de autópsia com três "ferimentos" (WOUND #1-3) e ficha do paciente; transições e gráficos diferentes dos casos 1 e 2.
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../motor"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bae import *
import icons_nokia  # noqa: F401  (registra as ilustrações do caso)

HERE = os.path.dirname(os.path.abspath(__file__))
BL = json.load(open(HERE + "/blocks.json")); TITLES = json.load(open(HERE + "/titles.json"))
ORDER = ["h0", "c1", "c2", "c3", "c4", "c5", "c6", "end"]
GAPS = {"c1": 4.4, **{c: 2.8 for c in ORDER[2:]}}
TL = Timeline(BL, HERE + "/audio", ORDER, gaps=GAPS, tail=6.0); A = TL.A
TICK = [("NOKIA PHONES", "SOLD 2013", False), ("SYMBIAN", "62% → 47%", False), ("IPHONE", "2007", True), ("ANDROID", "2008", True),
        ("SAMSUNG", "#1 · 2012", True), ("WINDOWS PHONE", "DISCONTINUED", False), ("NOKIA NETWORKS", "5G", True)]
E = Engine(case="CASE #003 · NOKIA", ticker=TICK); add = E.add
CX = 960
def H(n, extra=""): return f"CASE #003 · NOKIA · CHAPTER {n}" + (f" · {extra}" if extra else "")
def chapter(b, n, wound=None):
    t = TL.START[b] - GAPS[b] + .1
    items = [Text(f"CHAPTER {n}", t + .1, CX, 330, PB, 40, GOLD, "fade"), Text(TITLES[b].split(": ")[-1].upper() if wound else TITLES[b], t + .3, CX, 480, DM, 110, INK if wound else PAPER, "slide_u"),
             Line([(560, 620), (1360, 620)], t + .5, d=.8, color=RED, w=5, dot=False)]
    if wound: items.append(Stamp(f"WOUND #{wound}", t + .9, CX, 770, 80, RED, -6))
    add(t, items, bg="paper" if wound else "grid", cam=(1.0, 1.04), trans="glitch" if not wound else "flash")

# ================= COLD OPEN =================
b = "h0"
add(0, [Text("LATE 2007", .2, CX, 260, PB, 54, GOLD, "type"), Text("1 IN 2", A(b, "fifty-fifty chance"), CX, 470, AB, 260, PAPER, "slam"),
        Text("smartphones sold on Earth came from one company", A(b, "it was made by one company."), CX, 700, DM, 56, GREY, "fade")], bg="black", cam=(1.0, 1.1))
add(A(b, "Not Apple."), [Text("NOT APPLE.", A(b, "Not Apple."), 560, 400, AB, 100, GREY, "slam"), Text("NOT SAMSUNG.", A(b, "Not Samsung."), 1360, 400, AB, 100, GREY, "slam"),
        Pic("mill", A(b, "as a paper mill."), CX, 740, .8, "slide_u"), Text("FINLAND · A PAPER MILL", A(b, "A company from Finland"), CX, 980 - 60, PB, 40, GOLD, "type")], bg="grid", trans="cut", cam=(1.0, 1.05))
add(A(b, "Nokia. At its peak,"), [Text("NOKIA", A(b, "Nokia. At its peak,"), CX, 300, AB, 200, PAPER, "slam"),
        Counter(0, 4, "{}% OF FINLAND'S ECONOMY", A(b, "about four percent"), CX, 540, d=.8, size=80, color=GOLD),
        Counter(0, 70, "~{}% OF THE HELSINKI STOCK EXCHANGE", A(b, "around seventy percent"), CX, 680, d=1.0, size=64, color=GREEN)], bg="grid", trans="flash", cam=(1.0, 1.06), header="AT THE PEAK")
add(A(b, "In September 2013,"), [Text("SEPTEMBER 2013", A(b, "In September 2013,"), 520, 300, DM, 70, PAPER, "type", cps=22), Text("PHONES SOLD TO MICROSOFT", A(b, "sold its phone business"), 520, 420, PB, 40, GREY, "fade"),
        Counter(0, 7.2, "~${}B", A(b, "about seven billion dollars."), 520, 560, d=1.0, size=130, color=GOLD, dec=1),
        Text("2 YEARS LATER", A(b, "Two years later,"), 1400, 300, DM, 70, PAPER, "type", cps=22), Stamp("WRITTEN OFF", A(b, "wrote almost all of it off."), 1400, 520, 90, RED, -8)], trans="whip", cam=(1.0, 1.05))
add(A(b, "Six years."), [Timeline_(2007, 2013, A(b, "Six years."), [(2007, "owning the market", GREEN, A(b, "From owning the market")), (2013, "selling what was left", RED, A(b, "to selling what was left."))], x0=360, x1=1560, y=560),
        Text("6 YEARS", A(b, "Six years."), CX, 300, AB, 150, PAPER, "slam")], bg="grid", trans="cut", cam=(1.0, 1.04))
add(A(b, "And here is the strange part:"), [Text("THE STRANGE PART", A(b, "And here is the strange part:"), CX, 220, PB, 50, GOLD, "type"), Pic("touch", A(b, "Nokia saw the touchscreen future"), 640, 580, .9, "pop"),
        Text("BUILT IT.", A(b, "Its engineers built it."), 1320, 480, AB, 110, GREEN, "slam"), Text("NEVER SHIPPED IT.", A(b, "just never shipped it."), 1320, 650, AB, 90, RED, "slam")], bg="black", trans="flash", cam=(1.0, 1.08))
add(A(b, "So who killed the king"), [Card("AUTOPSY FILE · CASE #003", "PATIENT: NOKIA (FINLAND)\nCAUSE OF DEATH: UNDER REVIEW\n\nWOUND #1 ............ ?\nWOUND #2 ............ ?\nWOUND #3 ............ ?",
        A(b, "So who killed the king"), CX, 520, w=1100, h=560, rot=-1.5, stampt=A(b, "Only one of them was fatal."), stamp_txt="1 WAS FATAL")], bg="grid", trans="cut", cam=(1.0, 1.05))
t = TL.START["c1"] - GAPS["c1"] + .1
add(t, [Pic("candybar", t + .1, CX, 300, .55, "pop"), Text("BOARDROOM AUTOPSY", t + .3, CX, 620, AB, 110, PAPER, "slam"), Text("CASE #003 · NOKIA", t + .9, CX, 760, PB, 54, GOLD, "type", cps=34),
        Stamp("CASE OPEN", t + 2.4, 1560, 900, 60, RED, -8)], bg="grid", trans="glitch", cam=(1.0, 1.06))

# ================= CHAPTER 1 · THE PATIENT =================
b = "c1"; chapter(b, 1)
add(A(b, "Before the autopsy,"), [Text("MEET THE PATIENT", A(b, "meet the patient."), CX, 480, AB, 120, PAPER, "slam")], bg="black", trans="cut", cam=(1.0, 1.08), header=H(1, "THE PATIENT"))
add(A(b, "In 1865,"), [Text("1865", A(b, "In 1865,"), 520, 300, AB, 200, GOLD, "slam"), Text("Fredrik Idestam\nmining engineer", A(b, "Fredrik Idestam"), 520, 520, DM, 60, PAPER, "fade", align="center"),
        Pic("mill", A(b, "a wood pulp mill"), 1360, 480, 1.0, "slide_r"), Text("WOOD PULP MILL", A(b, "a wood pulp mill"), 1360, 780, PB, 40, GREY, "type")], bg="grid", trans="whip", cam=(1.0, 1.05))
add(A(b, "A few years later"), [Text("NOKIA", A(b, "near a small town called Nokia."), CX, 420, DM, 220, PAPER, "fade"), Text("a small town on a river", A(b, "a second mill on a river"), CX, 640, PM, 46, GREY, "type"),
        Text("THE TOWN GAVE THE COMPANY ITS NAME", A(b, "The town gave the company its name."), CX, 760, AB, 54, GOLD, "pop")], bg="paper", trans="fade", cam=(1.0, 1.06))
add(A(b, "For most of the twentieth century,"), [Text("NOT A TECH COMPANY", A(b, "was not a tech company at all."), CX, 200, AB, 80, RED, "slam"),
        Text("PAPER", A(b, "it made paper,"), 330, 420, AB, 70, PAPER, "pop"), Pic("boot", A(b, "rubber boots,"), 760, 520, .7, "pop"), Text("TIRES", A(b, "car tires"), 1180, 420, AB, 70, PAPER, "pop"),
        Text("CABLES", A(b, "electrical cables."), 1600, 420, AB, 70, PAPER, "pop"), Text("Finnish Rubber Works + Finnish Cable Works", A(b, "After merging"), CX, 300, PM, 36, GREY, "type")],
    bg="grid", trans="cut", cam=(1.0, 1.04), header="NOKIA, BEFORE PHONES")
add(A(b, "A Finnish kid"), [Pic("boot", A(b, "A Finnish kid"), 640, 540, 1.1, "slide_u"), Text("NOKIA BOOTS\nBEFORE\nNOKIA PHONES", A(b, "might have worn Nokia boots"), 1300, 520, AB, 90, PAPER, "slam", align="center")], bg="black", trans="whip", cam=(1.0, 1.06))
add(A(b, "Then came radio."), [Text("THE 1980s", A(b, "In the eighties,"), 560, 260, PB, 50, GOLD, "type"), Text("MOBIRA", A(b, "Mobira,"), 560, 400, AB, 140, PAPER, "slam"),
        Text("some of the first handheld phones", A(b, "some of the first handheld phones"), 560, 540, PM, 40, GREY, "type"), Pic("brick", A(b, "The Mobira Cityman"), 1380, 560, .95, "slide_u"),
        Counter(0, 800, "~{} g", A(b, "about eight hundred grams"), 560, 700, d=1.0, size=110, color=GOLD), Text("(nearly two pounds)", A(b, "nearly two pounds,"), 560, 820, PM, 40, PAPER, "fade")],
    bg="grid", trans="cut", cam=(1.0, 1.05), header="THE CITYMAN")
add(A(b, "It became a status symbol."), [Text("STATUS SYMBOL", A(b, "It became a status symbol."), CX, 220, AB, 90, GOLD, "slam"), Pic("brick", A(b, "Mikhail Gorbachev"), 560, 600, .8, "pop", rot=8),
        Text("HELSINKI · 1989", A(b, "visited Helsinki in 1989,"), 1340, 450, DM, 70, PAPER, "type", cps=20), Text("Gorbachev calls Moscow", A(b, "he used one to call Moscow,"), 1340, 570, PM, 44, GREY, "type"),
        Text("\u201cTHE GORBA\u201d", A(b, "the Gorba."), 1340, 720, AB, 100, RED, "slam")], bg="grid", trans="whip", cam=(1.0, 1.05))
add(A(b, "In 1992,"), [Text("1992", A(b, "In 1992,"), CX, 220, AB, 150, GOLD, "slam"), Text("JORMA OLLILA · NEW CEO", A(b, "Jorma Ollila,"), CX, 360, PB, 44, PAPER, "type"),
        Stamp("SELL", A(b, "Sell almost everything."), 400, 620, 80, RED, -8), Text("boots · tires · TVs", A(b, "Forget the boots,"), 400, 780, PM, 40, GREY, "type"),
        Text("FOCUS:", A(b, "Focus on one thing:"), 1350, 520, PB, 50, GOLD, "type"), Text("MOBILE PHONES", A(b, "mobile phones."), 1350, 640, AB, 90, GREEN, "slam")], bg="grid", trans="cut", cam=(1.0, 1.04), header="THE BET")
add(A(b, "The bet worked"), [Text("1998", A(b, "In 1998,"), 520, 360, AB, 180, PAPER, "slam"), Text("WORLD'S #1 PHONE MAKER", A(b, "the biggest phone maker"), 520, 540, PB, 44, GOLD, "type"),
        Counter(0, 14, "{} YEARS", A(b, "for fourteen years."), 1400, 420, d=1.2, size=150, color=GREEN), Text("on the throne", A(b, "held that crown"), 1400, 560, PM, 44, GREY, "fade")], bg="green", trans="flash", cam=(1.0, 1.06))
add(A(b, "You probably remember why."), [Pic("candybar", A(b, "You probably remember why."), 420, 560, 1.0, "slide_l"),
        Text("SURVIVED THE STAIRS", A(b, "dropped down the stairs."), 1250, 300, AB, 60, PAPER, "pop"), Text("BATTERY FOR DAYS", A(b, "Batteries that lasted"), 1250, 420, AB, 60, PAPER, "pop"),
        Text("SNAKE", A(b, "A game called Snake."), 1250, 540, AB, 60, GREEN, "pop"), Text("THAT RINGTONE", A(b, "A ringtone that half"), 1250, 660, AB, 60, GOLD, "pop"),
        Text("Nokia was simply the phone.", A(b, "Nokia was simply the phone."), 1250, 800, DM, 56, PAPER, "fade")], bg="grid", trans="whip", cam=(1.0, 1.04), header="WHY EVERYONE HAD ONE")

# ================= CHAPTER 2 · WOUND ONE =================
b = "c2"; chapter(b, 2, wound=1)
add(A(b), [Pic("candybar", A(b) + .2, 560, 540, 1.0, "pop"), Text("INSIDE THE PHONE", A(b, "because it was inside the phone."), 1350, 440, AB, 80, RED, "slam"),
        Text("invisible from the outside", A(b, "invisible from the outside,"), 1350, 560, PM, 44, GREY, "type")], bg="grid", trans="cut", cam=(1.0, 1.06), header=H(2, "WOUND ONE"))
add(A(b, "Nokia's smartphones ran"), [Text("SYMBIAN", A(b, "called Symbian."), CX, 260, AB, 150, GOLD, "slam"), Text("the most popular smartphone system in the world", A(b, "the most popular smartphone system"), CX, 410, DM, 52, PAPER, "fade"),
        Dots(100, A(b, "about sixty-two percent"), 560, 520, 25, r=11, step=32, color=GREY, d=1.4, hi=62, hicol=GOLD), Counter(0, 62, "{}%", A(b, "about sixty-two percent"), 1400, 600, d=1.2, size=180, color=GOLD),
        Text("OF SMARTPHONES SOLD · Q4 2007 · GARTNER", A(b, "according to the research firm Gartner."), 1400, 760, PB, 30, PAPER, "type")], bg="grid", trans="whip", cam=(1.0, 1.04), header="SMARTPHONE OS SHARE")
add(A(b, "But Symbian was built"), [Text("BUILT FOR A DIFFERENT ERA", A(b, "built for a different era,"), CX, 220, AB, 80, PAPER, "slam"),
        Text("small screens", A(b, "small screens,"), 420, 420, PM, 48, GREY, "pop"), Text("physical keypads", A(b, "physical keypads"), CX, 420, PM, 48, GREY, "pop"), Text("little memory", A(b, "very little memory."), 1500, 420, PM, 48, GREY, "pop"),
        Text("DIFFERENT SCREENS · DIFFERENT VERSIONS · DIFFERENT CODE", A(b, "Different screens,"), CX, 600, PB, 40, RED, "type", cps=50),
        Text("apps: famously painful", A(b, "Writing apps for it"), CX, 740, DM, 64, PAPER, "fade")], bg="black", trans="cut", cam=(1.0, 1.05))
add(A(b, "Nokia was a hardware genius,"), [Text("HARDWARE", A(b, "Nokia was a hardware genius,"), 520, 360, AB, 120, GREEN, "slam"), Text("genius", A(b, "a hardware genius,") + .3, 520, 490, DM, 64, PAPER, "fade"),
        Text("SOFTWARE", A(b, "it treated software"), 1400, 360, AB, 120, RED, "slam"), Text("bolted on at the end", A(b, "a part you bolt on"), 1400, 490, DM, 64, PAPER, "fade")], bg="grid", trans="whip", cam=(1.0, 1.05))
add(A(b, "And Nokia made a lot of models."), [Text("A LOT OF MODELS", A(b, "And Nokia made a lot of models."), CX, 200, AB, 90, PAPER, "slam"),
        *[Pic("candybar", A(b, "Cheap phones for India,") + i * .25, 260 + i * 280, 560, .45, "pop", col=c) for i, c in enumerate([(40, 60, 110), (90, 40, 40), (40, 90, 60), (90, 80, 40), (70, 70, 80), (30, 30, 34)])],
        Text("cheap · business · music · camera · slide-out keyboards", A(b, "music phones,"), CX, 860, PM, 38, GREY, "type", cps=45)], bg="grid", trans="cut", cam=(1.0, 1.03), header="ONE COMPANY, DOZENS OF PHONES")
add(A(b, "Making many devices"), [Text("AGE OF HARDWARE", A(b, "in the age of hardware."), 520, 360, PB, 46, GREEN, "type"), Text("SUPERPOWER", A(b, "was its superpower"), 520, 470, AB, 90, GREEN, "slam"),
        Text("AGE OF SOFTWARE", A(b, "In the age of software,"), 1400, 360, PB, 46, RED, "type"), Text("TRAP", A(b, "turned into a trap:"), 1400, 470, AB, 130, RED, "slam"),
        Text("dozens of devices, slightly different versions of an aging system", A(b, "dozens of devices,"), CX, 720, DM, 52, PAPER, "fade")], bg="black", trans="flash", cam=(1.0, 1.05))
add(A(b, "This wound did not kill"), [Card("AUTOPSY FILE · WOUND #1", "SOFTWARE: AGING SYMBIAN\nFATAL: NO\n\n\"Software can be rebuilt.\"\nEFFECT: MADE NOKIA SLOW", A(b, "This wound did not kill"), CX, 500, w=1000, h=500, rot=1.5,
        stampt=A(b, "But it made Nokia slow,"), stamp_txt="NOT FATAL")], bg="grid", trans="cut", cam=(1.0, 1.05))

# ================= CHAPTER 3 · WOUND TWO =================
b = "c3"; chapter(b, 3, wound=2)
add(A(b, "Here is the part"), [Text("THE PART THAT\nSOUNDS MADE UP", A(b, "sounds made up."), CX, 480, AB, 110, PAPER, "slam", align="center")], bg="black", trans="cut", cam=(1.0, 1.08), header=H(3, "WOUND TWO"))
add(A(b, "According to former Nokia employees"), [Card("THE NEW YORK TIMES · WALL STREET JOURNAL", "Former Nokia employees:\nworking touchscreen phones\nthat could go online,\nyears before the iPhone.", A(b, "According to former Nokia employees"), 700, 520, w=980, h=460, rot=-2),
        Pic("touch", A(b, "had working touchscreen phones"), 1520, 540, .9, "slide_r")], bg="grid", trans="whip", cam=(1.0, 1.04), header="WHAT FORMER EMPLOYEES SAID")
add(A(b, "One former marketing manager"), [Text("~2004", A(b, "around 2004."), 520, 340, AB, 180, GOLD, "slam"), Text("shown to business customers", A(b, "to business customers"), 520, 520, PM, 44, PAPER, "type"),
        Pic("drawer", A(b, "The company decided not to develop it."), 1360, 520, .9, "pop"), Text("EXPENSIVE = RISKY", A(b, "expensive meant risky."), 1360, 800, AB, 70, RED, "slam")], bg="grid", trans="cut", cam=(1.0, 1.05), header="THE PROTOTYPE")
add(A(b, "Then, on January 9, 2007,"), [Text("JANUARY 9, 2007", A(b, "Then, on January 9, 2007,"), CX, 220, DM, 90, PAPER, "type", cps=20), Text("SAN FRANCISCO", A(b, "in San Francisco"), CX, 340, PB, 44, GOLD, "type"),
        Pic("phone", A(b, "pulled out a phone"), CX, 680, .85, "slide_u"), Text("almost no buttons", A(b, "with almost no buttons."), 1460, 700, DM, 60, PAPER, "fade")], bg="black", trans="flash", cam=(1.0, 1.08))
add(A(b, "A lot of people in the industry"), [Text("NOT IMPRESSED", A(b, "were not impressed."), CX, 200, AB, 90, GREY, "slam"),
        Text("EXPENSIVE", A(b, "The first iPhone was expensive."), 480, 420, AB, 70, RED, "pop"), Text("NO 3G", A(b, "It had no 3G."), CX, 420, AB, 70, RED, "pop"), Text("NO APP STORE", A(b, "install apps at first."), 1440, 420, AB, 70, RED, "pop"),
        Text("\u201ca toy for rich people\u201d", A(b, "a toy for rich people."), CX, 660, DM, 90, PAPER, "fade")], bg="grid", trans="cut", cam=(1.0, 1.04), header="THE FIRST IPHONE, AS THE INDUSTRY SAW IT")
add(A(b, "And for a while,"), [Text("END OF 2007", A(b, "At the end of 2007,"), CX, 240, PB, 50, GOLD, "type"),
        Bars([("NOKIA", 50.9, GREEN, "~1 IN 2"), ("EVERYONE ELSE", 49.1, GREY, "")], A(b, "Nokia was still selling about half") + .1, x0=420, y0=420, w=1000, h=110, gap=220, dt=.4, lsize=40),
        Text("share of smartphones sold · Q4 2007 · Gartner", A(b, "smartphones in the world.") + .2, CX, 900 - 40, PM, 32, DIM, "fade")], bg="grid", trans="whip", cam=(1.0, 1.03))
add(A(b, "But something was rotting"), [Text("SOMETHING WAS\nROTTING INSIDE", A(b, "But something was rotting"), CX, 300, AB, 90, RED, "slam", align="center"),
        Text("TIMO VUORI & QUY HUY", A(b, "Timo Vuori and Quy Huy,"), CX, 560, PB, 50, GOLD, "type"), Counter(0, 76, "{} INTERVIEWS", A(b, "seventy-six Nokia managers"), CX, 700, d=1.2, size=100, color=PAPER),
        Text("managers · engineers · consultants", A(b, "engineers and consultants"), CX, 820, PM, 40, GREY, "type")], bg="black", trans="cut", cam=(1.0, 1.05), header="THE RESEARCH")
add(A(b, "Their conclusion surprised"), [Text("not lazy", A(b, "lazy or stupid."), 600, 360, DM, 80, GREY, "fade"), Text("not stupid", A(b, "lazy or stupid.") + .5, 1320, 360, DM, 80, GREY, "fade"),
        Text("FEAR.", A(b, "It was fear."), CX, 640, AB, 260, RED, "slam")], bg="black", trans="flash", cam=(1.0, 1.1), shake=A(b, "It was fear."))
add(A(b, "Top managers were afraid"), [Text("TOP MANAGERS", A(b, "Top managers were afraid"), CX, 200, AB, 64, GOLD, "pop"), Text("afraid of competitors & investors → push for short-term results", A(b, "of competitors and of investors,"), CX, 290, PM, 36, PAPER, "type", cps=50),
        Line([(CX, 340), (CX, 470)], A(b, "Middle managers were afraid") - .2, d=.5, color=RED, w=6, dot=False),
        Text("MIDDLE MANAGERS", A(b, "Middle managers were afraid"), CX, 520, AB, 64, GOLD, "pop"), Text("afraid of bosses & each other → bad news stops moving up", A(b, "of their bosses and of each other,"), CX, 610, PM, 36, PAPER, "type", cps=50),
        Stamp("BAD NEWS BLOCKED", A(b, "stopped passing bad news"), CX, 800, 70, RED, -4)], bg="grid", trans="cut", cam=(1.0, 1.03), header="HOW FEAR TRAVELED")
add(A(b, "Leaders believed"), [Pic("touch", A(b, "Leaders believed"), 520, 540, .9, "pop"), Text("\u201cALMOST READY\u201d", A(b, "closer to ready"), 1350, 420, AB, 90, GREEN, "slam"),
        Stamp("NOT READY", A(b, "than it really was,"), 1350, 600, 90, RED, -8), Text("nobody wanted to tell them the truth", A(b, "almost nobody wanted"), 1350, 760, PM, 38, GREY, "type")], bg="grid", trans="whip", cam=(1.0, 1.05))
add(A(b, "In 2008, Google's Android"), [Text("2008", A(b, "In 2008, Google's Android"), 520, 280, AB, 160, GOLD, "slam"), Pic("android", A(b, "Google's Android arrived,"), 520, 580, .9, "slide_u"),
        Text("FREE FOR ANY PHONE MAKER", A(b, "free for any phone maker"), 1360, 340, AB, 56, GREEN, "pop"), Text("SAMSUNG", A(b, "companies like Samsung"), 1360, 480, AB, 80, PAPER, "pop"), Text("HTC", A(b, "and HTC"), 1360, 600, AB, 80, PAPER, "pop"),
        Text("Nokia vs everyone at once", A(b, "It was fighting everyone at once."), 1360, 740, DM, 56, RED, "fade")], bg="grid", trans="cut", cam=(1.0, 1.04), header="THE SECOND FRONT")
add(A(b, "You could see it in the data."), [Chart([2007, 2008], [62.3, 47.1], A(b, "You could see it in the data.") + .2, box=(360, 300, 1360, 860), d=2.0, vmax=80, ysteps=4, vfmt="{:.0f}%", peak=0, xticks=[2007, 2008], note="SYMBIAN SHARE OF SMARTPHONE SALES, Q4 · GARTNER"),
        Counter(62, 47, "{}%", A(b, "to about forty-seven percent"), 1620, 450, d=1.4, size=140, color=GOLD, col_to=RED), Text("-15 POINTS IN ONE YEAR", A(b, "fifteen points gone."), 1620, 600, PB, 36, RED, "type")],
    bg="grid", trans="whip", cam=(1.0, 1.03), header="SYMBIAN, ONE YEAR LATER")
add(A(b, "And the smartphone market itself"), [Text("THE MARKET WAS EXPLODING", A(b, "was exploding,"), CX, 380, AB, 90, GREEN, "slam"), Text("every point lost was worth more than the one before", A(b, "every point lost"), CX, 560, DM, 60, PAPER, "fade")],
    bg="black", trans="cut", cam=(1.0, 1.06))
add(A(b, "Inside Nokia, the answer"), [Text("THE ANSWER: MORE SYMBIAN", A(b, "the answer was more Symbian."), CX, 220, AB, 80, GOLD, "slam"),
        Text("ROAD 1 · SYMBIAN (TOUCH)", A(b, "Touchscreen Symbian,"), 540, 460, PB, 40, PAPER, "type"), Line([(240, 540), (840, 540)], A(b, "Touchscreen Symbian,") + .2, d=3.0, color=GOLD, w=8),
        Text("ROAD 2 · MEEGO (LINUX)", A(b, "called MeeGo."), 1380, 460, PB, 40, PAPER, "type"), Line([(1080, 540), (1680, 540)], A(b, "called MeeGo.") + .2, d=3.0, color=GOLD, w=8),
        Text("TWO ROADS. BOTH SLOW.", A(b, "Two roads, both slow."), CX, 760, AB, 80, RED, "slam")], bg="grid", trans="whip", cam=(1.0, 1.04))
add(A(b, "Nokia's share of the whole phone market"), [Chart([2008, 2009, 2010], [40, 36, 31], A(b, "Nokia's share of the whole phone market") + .2, box=(360, 300, 1360, 860), d=2.2, vmax=50, ysteps=5, vfmt="{:.0f}%", peak=0, xticks=[2008, 2010],
        note="NOKIA SHARE OF ALL MOBILE PHONES · Q2 2008 → Q4 2010 · ILLUSTRATIVE PATH BETWEEN REPORTED POINTS"),
        Text("STILL #1", A(b, "Still number one."), 1640, 420, AB, 80, GREEN, "pop"), Text("BLEEDING", A(b, "But bleeding."), 1640, 560, AB, 80, RED, "slam")], bg="grid", trans="cut", cam=(1.0, 1.03), header="ALL PHONES, NOT JUST SMARTPHONES")

# ================= CHAPTER 4 · WOUND THREE =================
b = "c4"; chapter(b, 4, wound=3)
add(A(b), [Text("SEPTEMBER 2010", A(b), CX, 240, DM, 80, PAPER, "type", cps=20), Text("FIRST NON-FINNISH CEO", A(b, "who was not Finnish."), CX, 380, AB, 80, GOLD, "slam"),
        Text("STEPHEN ELOP", A(b, "Stephen Elop,"), CX, 560, AB, 130, PAPER, "slam"), Text("Canadian · ex-Microsoft (Office)", A(b, "came from Microsoft,"), CX, 700, PM, 44, GREY, "type")], bg="grid", trans="cut", cam=(1.0, 1.05), header=H(4, "WOUND THREE"))
add(A(b, "Five months later,"), [Card("INTERNAL MEMO · ALL EMPLOYEES", "FROM: STEPHEN ELOP\nRE: Our platform\n\n...", A(b, "Five months later,"), CX, 520, w=1000, h=520, rot=-1.5)], bg="grid", trans="whip", cam=(1.0, 1.04), header="FEBRUARY 2011")
add(A(b, "He told the story"), [Pic("platform", A(b, "on an oil platform"), CX, 520, 1.3, "fade"), Text("THE NORTH SEA", A(b, "in the North Sea."), CX, 200, PB, 50, GOLD, "type")], bg="black", trans="fade", cam=(1.0, 1.12))
add(A(b, "One night the platform"), [Pic("platform", A(b, "One night the platform"), CX, 560, 1.2, "none"), Text("STAY AND BURN", A(b, "He can stay and burn,"), 420, 220, AB, 70, RED, "slam"),
        Text("OR JUMP", A(b, "or jump into the freezing water"), 1500, 220, AB, 70, PAPER, "slam"), Text("HE JUMPS.", A(b, "He jumps."), CX, 960 - 60, AB, 90, GOLD, "slam")], bg="black", trans="flash", cam=(1.0, 1.08), shake=A(b, "One night the platform"))
add(A(b, "Nokia, Elop wrote,"), [Text("\u201cOUR PLATFORM\nIS BURNING\u201d", A(b, "was standing on a burning platform."), CX, 300, AB, 110, RED, "slam", align="center"),
        Text("\u201cThe first iPhone shipped in 2007,\nand we still don't have a product\nthat is close to their experience.\u201d", A(b, "The first iPhone shipped"), CX, 680, DM, 60, PAPER, "fade", align="center")], bg="black", trans="cut", cam=(1.0, 1.06))
add(A(b, "Days later,"), [Text("FEBRUARY 11, 2011", A(b, "on February 11, 2011,"), CX, 220, DM, 80, PAPER, "type", cps=20), Text("WHERE NOKIA JUMPED", A(b, "where it was jumping."), CX, 340, PB, 44, GOLD, "type"),
        Pic("android", A(b, "Not to Android."), 520, 640, .8, "pop"), Stamp("NO", A(b, "Not to Android.") + .3, 520, 640, 110, RED, -10),
        Text("WINDOWS\nPHONE", A(b, "To Microsoft's Windows Phone."), 1400, 640, AB, 110, PAPER, "slam", align="center")], bg="grid", trans="whip", cam=(1.0, 1.05))
add(A(b, "On paper, the logic"), [Text("THE LOGIC ON PAPER", A(b, "On paper, the logic"), CX, 200, PB, 50, GOLD, "type"),
        Text("Android: crowded, a price war with Samsung", A(b, "Android was crowded,"), CX, 360, PM, 44, PAPER, "type", cps=45),
        Text("Windows Phone: needed a champion", A(b, "Windows Phone badly needed a champion,"), CX, 470, PM, 44, PAPER, "type", cps=45),
        Text("Microsoft: help pay for the switch", A(b, "help pay for the switch."), CX, 580, PM, 44, PAPER, "type", cps=45),
        Text("KING OF A THIRD ECOSYSTEM?", A(b, "the king of a third ecosystem."), CX, 760, AB, 80, GREEN, "slam")], bg="paper", trans="cut", cam=(1.0, 1.04))
add(A(b, "Investors did not buy it."), [Line([(300, 400), (700, 380), (900, 420), (1000, 760), (1600, 800)], A(b, "Investors did not buy it."), d=1.4, color=GREEN, turn=2, w=10),
        Text("SHARES FELL SHARPLY", A(b, "Nokia's shares fell sharply"), CX, 220, AB, 90, RED, "slam"), Text("FEBRUARY 11, 2011", A(b, "that day."), 1300, 900, PB, 36, GREY, "type")], bg="red", trans="glitch", cam=(1.0, 1.05))
add(A(b, "And the memo had a side effect"), [Text("THE SIDE EFFECT", A(b, "a side effect nobody planned for."), CX, 220, AB, 90, GOLD, "slam"),
        Text("\u201cOur phones are a burning platform.\u201d", A(b, "When the boss tells the world"), CX, 420, DM, 66, PAPER, "fade"),
        Text("→ PEOPLE STOP BUYING THEM", A(b, "people stop buying your current phones."), CX, 580, AB, 70, RED, "slam"),
        Text("Symbian sales collapsed before the new phones were ready", A(b, "Symbian sales collapsed"), CX, 760, PM, 40, GREY, "type", cps=45)], bg="black", trans="cut", cam=(1.0, 1.05))
add(A(b, "The first Lumia phones,"), [Pic("touch", A(b, "The first Lumia phones,"), 460, 560, .9, "pop", col=(40, 140, 200)), Text("LUMIA · LATE 2011", A(b, "launched in late 2011,"), 1300, 280, AB, 70, PAPER, "pop"),
        Text("beautifully designed", A(b, "beautifully designed."), 1300, 380, DM, 60, GREEN, "fade"),
        Bars([("APPS: IPHONE & ANDROID", 100, GREEN, "MANY"), ("APPS: WINDOWS PHONE", 18, RED, "FEW")], A(b, "Windows Phone had few apps,") + .1, x0=900, y0=520, w=700, h=70, gap=170, dt=.4, lsize=30)],
    bg="grid", trans="whip", cam=(1.0, 1.04), header="THE NEW PHONES")
add(A(b, "Customers walked into stores,"), [Text("COMPARED.", A(b, "compared,"), CX, 320, AB, 110, PAPER, "slam"), Text("PICKED IPHONE & ANDROID.", A(b, "picked iPhones and Androids."), CX, 470, AB, 80, RED, "slam"),
        Text("\u201cIs our boss a Microsoft mole?\u201d", A(b, "a Microsoft mole."), CX, 680, DM, 72, GOLD, "fade"), Text("Elop always denied it.", A(b, "Elop always denied it."), CX, 800, PM, 40, GREY, "type")], bg="grid", trans="cut", cam=(1.0, 1.05))
add(A(b, "In April 2012,"), [Text("Q1 2012 · PHONES SHIPPED", A(b, "In the first quarter,"), CX, 200, PB, 46, GOLD, "type"),
        Bars([("SAMSUNG", 93.5, GREEN, "93.5M"), ("NOKIA", 82.7, RED, "82.7M")], A(b, "Samsung shipped about") + .1, x0=360, y0=380, w=1000, h=120, gap=240, dt=1.6, lsize=44, vmax=110),
        Stamp("14-YEAR REIGN OVER", A(b, "fourteen-year run"), 1400, 860, 70, RED, -6)], bg="grid", trans="whip", cam=(1.0, 1.03), header="APRIL 2012 · STRATEGY ANALYTICS")

# ================= CHAPTER 5 · TIME OF DEATH =================
b = "c5"; chapter(b, 5)
add(A(b), [Text("SEPTEMBER 3, 2013", A(b), CX, 240, DM, 90, PAPER, "type", cps=20), Text("MICROSOFT BUYS NOKIA'S PHONES", A(b, "Microsoft announced it would buy"), CX, 380, AB, 64, PAPER, "pop"),
        Counter(0, 7.2, "~${}B", A(b, "about seven point two billion"), CX, 560, d=1.2, size=160, color=GOLD, dec=1), Text("Elop goes back to Microsoft with it", A(b, "Stephen Elop went back"), CX, 740, PM, 44, GREY, "type")],
    bg="grid", trans="cut", cam=(1.0, 1.05), header=H(5, "TIME OF DEATH"))
add(A(b, "By then, the damage"), [Dots(100, A(b, "lost about three quarters"), 560, 380, 10, r=18, step=48, color=GREEN, d=1.0, hi=75, hicol=RED), Counter(0, 75, "-{}%", A(b, "lost about three quarters"), 1380, 480, d=1.2, size=180, color=RED),
        Text("MARKET VALUE · 2007 → 2012", A(b, "between 2007 and 2012"), 1380, 640, PB, 36, PAPER, "type"), Text("according to one analysis", A(b, "According to one analysis,"), 1380, 720, PM, 30, DIM, "fade")], bg="black", trans="whip", cam=(1.0, 1.04))
add(A(b, "And the sale did not save"), [Text("JULY 2015", A(b, "In July 2015,"), 520, 240, DM, 80, PAPER, "type", cps=20), Counter(0, 7.6, "${}B", A(b, "seven point six billion"), 520, 420, d=1.2, size=150, color=RED, dec=1),
        Text("WRITTEN DOWN", A(b, "almost its entire value,"), 520, 560, AB, 60, RED, "slam"),
        Counter(0, 7800, "{} JOBS", A(b, "seven thousand eight hundred job cuts,"), 1400, 400, d=1.2, size=100, color=PAPER), Text("~2,300 IN FINLAND", A(b, "two thousand three hundred"), 1400, 540, AB, 60, GOLD, "pop"),
        Stamp("WINDOWS PHONE: GONE", A(b, "Windows Phone itself was gone."), CX, 830, 70, RED, -5)], bg="grid", trans="cut", cam=(1.0, 1.04), header="MICROSOFT, TWO YEARS LATER")
add(A(b, "For Finland, this was not just"), [Text("FINLAND", A(b, "For Finland,"), CX, 220, AB, 120, PAPER, "slam"), Counter(0, 24000, "{}+ JOBS IN FINLAND", A(b, "more than twenty-four thousand"), CX, 420, d=1.2, size=80, color=GOLD),
        Text("€1B+ IN TAXES A YEAR", A(b, "more than a billion euros"), CX, 560, AB, 80, GREEN, "pop"), Text("at the peak, around 2000 · source: Yle", A(b, "according to the Finnish broadcaster Yle."), CX, 680, PM, 34, GREY, "type")],
    bg="grid", trans="whip", cam=(1.0, 1.04), header="A WHOLE COUNTRY'S COMPANY")
add(A(b, "Whole towns had grown"), [Pic("mill", A(b, "Whole towns had grown"), 560, 560, .9, "pop", col=(60, 64, 76)), Text("a piece of the\nnational economy", A(b, "a piece of the national economy"), 1350, 520, DM, 80, PAPER, "fade", align="center")], bg="black", trans="cut", cam=(1.0, 1.06))
add(A(b, "In 2014, during a long"), [Text("ALEXANDER STUBB · PRIME MINISTER · 2014", A(b, "Alexander Stubb"), CX, 240, PB, 40, GOLD, "type"),
        Text("\u201cThe iPhone killed Nokia,\nand the iPad killed the\nFinnish paper industry.\u201d", A(b, "the iPhone killed Nokia,"), CX, 560, DM, 84, PAPER, "fade", align="center")], bg="paper", trans="fade", cam=(1.0, 1.06))
add(A(b, "That is the time of death."), [Text("TIME OF DEATH", A(b, "That is the time of death."), CX, 300, AB, 130, RED, "slam"), Text("not one dramatic day", A(b, "Not one dramatic day,"), CX, 480, DM, 70, PAPER, "fade"),
        Line([(300, 680), (800, 680), (900, 680), (1000, 700), (1620, 720)], A(b, "but a slow fade,"), d=2.5, color=GREEN, turn=2, w=8, dot=True)], bg="black", trans="cut", cam=(1.0, 1.08))

# ================= CHAPTER 6 · THE PART THAT SURVIVED =================
b = "c6"; chapter(b, 6)
add(A(b), [Text("THE TWIST", A(b), CX, 300, PB, 54, GOLD, "type"), Text("NOKIA DID NOT DIE.", A(b, "Nokia did not die."), CX, 480, AB, 120, GREEN, "slam")], bg="green", trans="flash", cam=(1.0, 1.08), header=H(6, "THE PART THAT SURVIVED"))
add(A(b, "What Microsoft bought"), [Box(160, 300, 900, 820, A(b, "What Microsoft bought"), outline=RED, w=6), Pic("candybar", A(b, "was the phone business."), 530, 520, .6, "pop"), Text("PHONES → MICROSOFT", A(b, "was the phone business."), 530, 760, PB, 36, RED, "type"),
        Box(1020, 300, 1760, 820, A(b, "Nokia kept its other half:"), outline=GREEN, w=6), Pic("tower", A(b, "the networks."), 1390, 520, .6, "pop"), Text("NETWORKS + PATENTS → NOKIA", A(b, "a huge collection of patents."), 1390, 760, PB, 36, GREEN, "type")],
    bg="grid", trans="cut", cam=(1.0, 1.03), header="THE SPLIT · 2013")
add(A(b, "That smaller company rebuilt itself."), [Text("2016 · ALCATEL-LUCENT", A(b, "In 2016 it bought"), CX, 260, AB, 80, PAPER, "pop"), Pic("tower", A(b, "one of the largest makers of 5G"), CX, 590, .75, "slide_u"),
        Text("ONE OF THE LARGEST MAKERS OF 5G BASE STATIONS", A(b, "one of the largest makers of 5G"), CX, 880, PB, 40, GREEN, "type")], bg="grid", trans="whip", cam=(1.0, 1.05), header="NOKIA TODAY")
add(A(b, "In October 2025,"), [Text("OCTOBER 2025", A(b, "In October 2025,"), CX, 240, DM, 80, PAPER, "type", cps=20), Text("NVIDIA", A(b, "the chip giant Nvidia"), CX, 380, AB, 120, GREEN, "slam"),
        Counter(0, 1, "~${}B INVESTMENT", A(b, "about one billion dollars"), CX, 560, d=.6, size=100, color=GOLD), Text("~3% stake · AI + future 6G networks", A(b, "a stake of close to three percent,"), CX, 700, PM, 44, PAPER, "type")],
    bg="black", trans="cut", cam=(1.0, 1.05))
add(A(b, "And for years after"), [Pic("candybar", A(b, "the Nokia name lived on"), 560, 560, .8, "pop", col=(30, 60, 120)), Text("THE NAME LIVED ON", A(b, "the Nokia name lived on"), 1350, 420, AB, 70, PAPER, "pop"),
        Text("licensed to HMD (Finland)", A(b, "a separate Finnish company called HMD."), 1350, 540, PM, 44, GREY, "type")], bg="grid", trans="whip", cam=(1.0, 1.04))
add(A(b, "So the patient was not killed."), [Card("AUTOPSY FILE · UPDATE", "PATIENT: ALIVE\nLOST: THE PHONE BUSINESS\nNOW: THE PLUMBING BEHIND\nOTHER PEOPLE'S PHONES", A(b, "So the patient was not killed."), CX, 520, w=1000, h=500, rot=-1,
        stampt=A(b, "the plumbing behind"), stamp_txt="SURVIVED")], bg="grid", trans="cut", cam=(1.0, 1.05))

# ================= ENDING =================
b = "end"; chapter(b, 7)
add(A(b), [Text("WHICH WOUND WAS FATAL?", A(b), CX, 460, AB, 100, PAPER, "slam")], bg="black", trans="cut", cam=(1.0, 1.08), header="CASE #003 · NOKIA · THE LESSON")
add(A(b, "Not the old software."), [Text("#1 SOFTWARE", A(b, "Not the old software."), 400, 360, AB, 64, GREY, "pop"), Stamp("NO", A(b, "Software can be replaced."), 400, 500, 80, RED, -8),
        Text("#2 THE IPHONE", A(b, "Not even the iPhone."), 1000, 360, AB, 64, GREY, "pop"), Stamp("NO", A(b, "and the prototypes to answer it."), 1000, 500, 80, RED, -8),
        Text("#3 SILENCE", A(b, "The fatal wound was silence."), 1560, 360, AB, 64, RED, "slam"), Stamp("FATAL", A(b, "The fatal wound was silence.") + .5, 1560, 500, 80, RED, -8)], bg="paper", trans="whip", cam=(1.0, 1.04))
add(A(b, "A company where middle managers"), [Text("too afraid to tell the truth", A(b, "too afraid to tell leaders the truth,"), CX, 340, DM, 76, PAPER, "fade"), Text("too afraid to slow down", A(b, "too afraid of investors"), CX, 480, DM, 76, PAPER, "fade"),
        Text("BY THE TIME SOMEONE SAID \u201cFIRE\u201d,", A(b, "By the time a chief executive"), CX, 680, AB, 60, GOLD, "pop"), Text("IT HAD BEEN BURNING FOR 4 YEARS", A(b, "spreading for four years,"), CX, 790, AB, 60, RED, "slam")],
    bg="black", trans="cut", cam=(1.0, 1.05))
add(A(b, "Nokia's story is not really"), [Pic("drawer", A(b, "left it in a drawer,"), CX, 300, .7, "pop"), Text("NOKIA BUILT THE FUTURE", A(b, "Nokia built the future"), CX, 560, AB, 90, GREEN, "slam"),
        Text("AND LEFT IT IN A DRAWER.", A(b, "left it in a drawer,"), CX, 690, AB, 90, RED, "slam"), Text("because nobody felt safe enough to say the old phones were dying", A(b, "felt safe enough"), CX, 850, PM, 36, GREY, "type", cps=50)],
    bg="grid", trans="flash", cam=(1.0, 1.08))
add(A(b, "Next time,"), [Text("NEXT CASE", A(b, "Next time,"), CX, 240, PB, 50, GOLD, "type"), Text("CASE #004", A(b, "a very different kind of collapse."), CX, 400, AB, 150, PAPER, "slam"),
        Text("hundreds of seafood restaurants", A(b, "A seafood chain"), CX, 580, DM, 64, PAPER, "fade"), Text("ALL-YOU-CAN-EAT SHRIMP", A(b, "an all-you-can-eat shrimp deal"), CX, 720, AB, 70, RED, "slam")], bg="grid", trans="whip", cam=(1.0, 1.05))
add(A(b, "This is Boardroom Autopsy."), [Text("BOARDROOM AUTOPSY", A(b, "This is Boardroom Autopsy."), CX, 440, AB, 130, PAPER, "slam"), Line([(560, 600), (800, 600), (840, 560), (880, 650), (920, 600), (1360, 600)], A(b, "This is Boardroom Autopsy."), d=1.0, color=GREEN, w=8, dot=False),
        Text("SUBSCRIBE · OPEN THE NEXT CASE", A(b, "Subscribe,"), CX, 760, PB, 50, GOLD, "type"), Stamp("CASE CLOSED", A(b, "next case.") + .8, CX, 900, 70, RED, -6)], bg="grid", trans="glitch", cam=(1.0, 1.06))

E.finalize(TL.TOTAL)
if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "timing"
    if cmd == "timing":
        json.dump({"TOTAL": TL.TOTAL, "ORDER": ORDER, "START": TL.START, "DUR": TL.DUR, "BT": TL.BT, "WORDS": TL.WORDS, "events": E.events()}, open(HERE + "/tm_longo.json", "w"))
        print("total", round(TL.TOTAL, 1), "s", len(E.SC), "cenas | âncoras não achadas:", TL.missing, "| aproximadas:", TL.fallback)
    elif cmd == "still":
        for t in map(float, sys.argv[2:]): E.frame(t).save(f"/tmp/n_{t:.1f}.jpg", quality=88)
    elif cmd == "render":
        render(E, HERE + "/frames_longo", fps=24, procs=int(os.environ.get("PROCS", "4")))
