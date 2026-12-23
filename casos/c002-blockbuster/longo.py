# Case #002 · Blockbuster · vídeo longo (1920x1080)
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../motor"))
from bae import *

HERE = os.path.dirname(os.path.abspath(__file__))
BL = json.load(open(HERE + "/blocks.json")); TITLES = json.load(open(HERE + "/titles.json"))
ORDER = ["h0", "c1", "c2", "c3", "c4", "c5", "c6", "c7", "end"]
GAPS = {"c1": 4.2, **{c: 2.6 for c in ORDER[2:]}}
TL = Timeline(BL, HERE + "/audio", ORDER, gaps=GAPS, tail=6.0); A = TL.A
TICK = [("BBI", "BANKRUPT 2010", False), ("NFLX", "STREAMING", True), ("LATE FEES", "$800M", False), ("REDBOX", "$1/NIGHT", True), ("DVD", "FADING", False), ("STORES", "9,000 → 1", False)]
E = Engine(case="CASE #002 · BLOCKBUSTER", ticker=TICK); add = E.add
CX = 960
def H(n): return f"CASE #002 · BLOCKBUSTER · CHAPTER {n}"
def chapter(b, n):
    t = TL.START[b] - GAPS[b] + .1
    add(t, [Text(f"CHAPTER {n}", t + .1, CX, 380, PB, 40, GOLD, "fade"), Text(TITLES[b], t + .3, CX, 500, DM, 120, PAPER, "slide_u"),
            Line([(560, 640), (1360, 640)], t + .5, d=.8, color=RED, w=5, dot=False)], bg="grid", cam=(1.0, 1.04), trans="glitch")

# ================= HOOK =================
b = "h0"
add(0, [Text("DALLAS, TEXAS", .2, CX, 300, PB, 54, GOLD, "type"), Text("2000", A(b, "The year 2000."), CX, 470, AB, 240, PAPER, "slam"),
        Text("two men fly in from California", A(b, "Two men fly in"), CX, 680, DM, 64, GREY, "fade")], bg="grid", cam=(1.0, 1.1))
add(A(b, "They run a tiny company"), [Pic("envelope", A(b, "rents DVDs by mail."), 560, 480, 1.0, "slide_l"), Text("LOSING MONEY", A(b, "It is losing money."), 1350, 380, AB, 90, RED, "slam"),
        Text("LOTS OF IT.", A(b, "Lots of it."), 1350, 520, AB, 70, PAPER, "pop")], trans="whip", cam=(1.0, 1.06), header="THE TINY COMPANY")
add(A(b, "So they make an offer:"), [Text("THE OFFER", A(b, "So they make an offer:"), CX, 250, PB, 50, GOLD, "type"), Text("\u201cBUY US.\u201d", A(b, "buy us."), CX, 420, AB, 150, PAPER, "slam"),
        Counter(0, 50, "${} MILLION", A(b, "Fifty million dollars,"), CX, 650, d=1.0, size=140, color=GREEN), Text("+ we run your online business", A(b, "we will run your online"), CX, 820, PM, 44, GREY, "type")], trans="cut", cam=(1.0, 1.08))
add(A(b, "The CEO across the table"), [Pic("store", A(b, "thousands of stores"), 560, 520, 1.0, "slide_u"), Text("THOUSANDS OF STORES", A(b, "thousands of stores"), 1350, 400, AB, 64, PAPER, "pop"),
        Text("BILLIONS IN SALES", A(b, "billions of dollars in sales."), 1350, 520, AB, 64, GOLD, "pop")], trans="whip", cam=(1.0, 1.05), header="THE GIANT")
add(A(b, "According to one"), [Text("\u201c...struggling\nnot to laugh.\u201d", A(b, "struggling not to laugh."), CX, 480, DM, 120, PAPER, "fade", align="center"),
        Text("MARC RANDOLPH · NETFLIX CO-FOUNDER", A(b, "Marc Randolph,"), CX, 770, PB, 36, GOLD, "type")], bg="black", trans="fade", cam=(1.0, 1.1))
add(A(b, "The answer was no."), [Stamp("REJECTED", A(b, "The answer was no."), CX, 500, 160, RED, -8)], bg="grid", trans="cut", cam=(1.0, 1.08))
add(A(b, "The tiny company was Netflix."), [Text("THE TINY COMPANY:", A(b, "The tiny company was Netflix."), 520, 330, PB, 44, GREY, "fade"), Text("NETFLIX", A(b, "was Netflix.") - .2, 520, 470, AB, 140, RED, "slam"),
        Text("10 YEARS LATER:", A(b, "Ten years later,"), 1400, 330, PB, 44, GREY, "fade"), Text("BANKRUPT", A(b, "the giant was bankrupt."), 1400, 470, AB, 120, PAPER, "slam")], trans="whip", cam=(1.0, 1.05))
add(A(b, "And the strangest part"), [Text("THE STRANGEST PART:", A(b, "And the strangest part"), CX, 300, PB, 50, GOLD, "type"), Text("BLOCKBUSTER STARTED WINNING", A(b, "actually started winning,"), CX, 480, AB, 90, GREEN, "slam"),
        Text("...THEN DECIDED TO STOP", A(b, "decided to stop."), CX, 640, AB, 90, RED, "slam")], bg="grid", trans="flash", cam=(1.0, 1.1))
t = TL.START["c1"] - GAPS["c1"] + .1
add(t, [Pic("dvd", t + .1, CX, 320, .7, "pop"), Text("BOARDROOM AUTOPSY", t + .3, CX, 600, AB, 110, PAPER, "slam"), Text("CASE #002 · BLOCKBUSTER", t + .9, CX, 740, PB, 54, GOLD, "type", cps=34),
        Stamp("CASE OPEN", t + 2.4, 1560, 880, 60, RED, -8)], bg="grid", trans="glitch", cam=(1.0, 1.06))

# ================= CHAPTER 1 =================
b = "c1"
add(A(b), [Text("FRIDAY NIGHT", A(b) + .1, CX, 400, AB, 160, GOLD, "slam"), Text("you had to remember what it felt like", A(b, "what Friday night"), CX, 580, DM, 60, PAPER, "fade")], bg="black", trans="cut", cam=(1.0, 1.08), header=H(1) + " · FRIDAY NIGHT")
add(A(b, "You drove to a store."), [Pic("store", A(b, "You drove to a store."), 560, 520, 1.1, "slide_u"), Text("› walk the aisles", A(b, "walked the aisles"), 1180, 330, PB, 44, PAPER, "slide_r", anchor="lm"),
        Text("› fight over new releases", A(b, "fought over the new releases,"), 1180, 440, PB, 44, PAPER, "slide_r", anchor="lm"), Text("› popcorn at the register", A(b, "popcorn and candy"), 1180, 550, PB, 44, PAPER, "slide_r", anchor="lm"),
        Text("› bring it back in 1-2 days", A(b, "had to come back"), 1180, 660, PB, 44, RED, "slide_r", anchor="lm")], trans="whip", cam=(1.0, 1.05))
add(A(b, "The first Blockbuster opened"), [Timeline_(1980, 2015, A(b, "The first Blockbuster opened"), [(1985, "FIRST STORE · DALLAS", GOLD, A(b, "in Dallas in 1985.")), (1987, "HUIZENGA BUYS IN", PAPER, A(b, "In 1987,")),
        (1994, "VIACOM BUYS IT", GREEN, A(b, "In 1994,")), (2004, "PEAK", GREEN, A(b, "By 2004,"))], y=560), Text("~1 NEW STORE PER DAY", A(b, "roughly one new store every day."), CX, 260, AB, 80, PAPER, "slam")],
    trans="cut", cam=(1.0, 1.04), header="THE RISE")
add(A(b, "In 1994,"), [Text("VIACOM", A(b, "the media giant Viacom"), 520, 360, AB, 120, PAPER, "slam"), Counter(0, 8, "~${}B", A(b, "eight billion dollars."), 520, 560, d=.8, size=130, color=GREEN),
        Text("Hollywood's second fortune\nafter the theaters", A(b, "a second fortune"), 1400, 450, DM, 60, GOLD, "fade", align="center")], trans="whip", cam=(1.0, 1.05), header="1994")
add(A(b, "In the late nineties,"), [Text("REVENUE SHARING WITH STUDIOS", A(b, "revenue sharing deals"), CX, 230, AB, 64, PAPER, "pop"), Text("less per tape up front", A(b, "paying less for each tape"), 560, 380, PM, 40, GREY, "type"),
        Text("+ a cut of every rental", A(b, "a cut of every rental."), 1360, 380, PM, 40, GREY, "type"), Dots(60, A(b, "dozens of copies"), 600, 520, 15, r=14, step=48, color=PAPER, d=1.4),
        Text("THE HITS WERE ACTUALLY THERE", A(b, "the hits would actually be there."), CX, 900, AB, 60, GREEN, "slam")], trans="cut", cam=(1.0, 1.04))
add(A(b, "By 2004, Blockbuster had"), [Counter(0, 9000, "~{}", A(b, "about nine thousand stores"), 520, 400, d=1.6, size=170, color=PAPER), Text("STORES WORLDWIDE", A(b, "about nine thousand stores") + .4, 520, 560, PB, 44, GREY, "fade"),
        Counter(0, 6, "~${}B", A(b, "six billion dollars"), 1400, 400, d=1.2, size=170, color=GREEN), Text("YEARLY REVENUE", A(b, "six billion dollars") + .4, 1400, 560, PB, 44, GREY, "fade"),
        Text("NOT A VIDEO STORE. A HABIT.", A(b, "It was a habit."), CX, 780, AB, 70, GOLD, "slam")], trans="whip", cam=(1.0, 1.05), header="2004 · THE PEAK")
add(A(b, "And habits,"), [Text("Habits feel permanent.", A(b, "feel permanent."), CX, 420, DM, 96, PAPER, "fade"), Text("RIGHT UP UNTIL THEY ARE NOT.", A(b, "Right up until"), CX, 600, AB, 80, RED, "slam")], bg="black", trans="flash", cam=(1.0, 1.1))

# ================= CHAPTER 2 =================
b = "c2"; chapter(b, 2)
add(A(b), [Text("A HIDDEN ENGINE", A(b, "a hidden engine"), CX, 360, AB, 110, PAPER, "slam"), Text("...and customers hated it.", A(b, "customers hated it."), CX, 540, DM, 70, GREY, "fade")], trans="cut", cam=(1.0, 1.06), header=H(2) + " · THE FEE")
add(A(b, "Late fees."), [Pic("clock", A(b, "Late fees."), 540, 500, 1.1, "pop"), Text("LATE FEES", A(b, "Late fees."), 1350, 330, AB, 120, RED, "slam"),
        Text("1 day late → you paid", A(b, "a day late,"), 1350, 500, PM, 44, PAPER, "type"), Text("1 week late → you paid a lot", A(b, "Forget it for a week,"), 1350, 600, PM, 44, PAPER, "type")], trans="whip", cam=(1.0, 1.05))
add(A(b, "In the year 2000,"), [Text("YEAR 2000 · LATE FEES COLLECTED", A(b, "In the year 2000,"), CX, 240, PB, 44, GOLD, "type"), Counter(0, 800, "~${}M", A(b, "eight hundred million"), CX, 460, d=1.6, size=220, color=RED),
        Text("from punishing its own customers", A(b, "punishing its own customers."), CX, 700, DM, 64, PAPER, "fade")], trans="cut", cam=(1.0, 1.06))
add(A(b, "Think about what that means."), [Text("ANNOYED", A(b, "feeling annoyed,"), 480, 380, AB, 80, GREY, "pop"), Text("GUILTY", A(b, "guilty,"), 960, 380, AB, 80, GREY, "pop"), Text("ROBBED", A(b, "a little bit robbed."), 1440, 380, AB, 80, RED, "pop"),
        Text("NOT LOVE. FRICTION.", A(b, "built on friction."), CX, 620, AB, 110, PAPER, "slam")], trans="whip", cam=(1.0, 1.05))
add(A(b, "And friction is an open door"), [Text("FRICTION = AN OPEN DOOR", A(b, "And friction is an open door"), CX, 480, AB, 100, GOLD, "slam")], bg="black", trans="flash", cam=(1.0, 1.1))
add(A(b, "Which brings us"), [Text("REED HASTINGS", A(b, "Reed Hastings"), 520, 380, AB, 90, PAPER, "slide_l"), Text("software engineer", A(b, "Reed Hastings") + .3, 520, 480, PM, 40, GREY, "fade"),
        Text("MARC RANDOLPH", A(b, "Marc Randolph."), 1400, 380, AB, 90, PAPER, "slide_r"), Text("marketer", A(b, "Marc Randolph.") + .3, 1400, 480, PM, 40, GREY, "fade"),
        Text("1997", A(b, "In 1997,"), CX, 650, AB, 120, GOLD, "slam"), Pic("envelope", A(b, "mailed DVDs"), CX, 880, .55, "slide_u")], trans="cut", cam=(1.0, 1.04), header="NETFLIX · 1997")
add(A(b, "The legend says"), [Text("THE LEGEND:", A(b, "The legend says"), 520, 330, PB, 44, GOLD, "type"), Text("a $40 late fee", A(b, "forty-dollar late fee."), 520, 470, AB, 80, RED, "pop"),
        Text("more marketing than memory", A(b, "more marketing than memory."), 1400, 400, DM, 60, GREY, "fade"), Text("\u201cNO LATE FEES. EVER.\u201d", A(b, "no late fees, ever."), CX, 720, AB, 100, GREEN, "slam")], trans="whip", cam=(1.0, 1.05))

# ================= CHAPTER 3 =================
b = "c3"; chapter(b, 3)
add(A(b), [Line([(200, 300), (500, 280), (750, 330), (1000, 600), (1300, 820), (1700, 880)], A(b, "The dot-com bubble"), d=2.2, color=GREEN, w=12, turn=2),
        Text("DOT-COM CRASH", A(b, "had just burst."), 1300, 300, AB, 100, RED, "slam"), Text("Netflix was burning cash", A(b, "Netflix was burning cash."), 1300, 450, PM, 44, PAPER, "type")], trans="cut", cam=(1.0, 1.05), header=H(3) + " · THE MEETING")
add(A(b, "So Hastings and Randolph"), [Text("DALLAS · BLOCKBUSTER HQ", A(b, "a meeting in Dallas"), CX, 260, PB, 50, GOLD, "type"), Text("JOHN ANTIOCO", A(b, "John Antioco."), CX, 440, AB, 140, PAPER, "slam"),
        Text("Blockbuster CEO", A(b, "John Antioco.") + .4, CX, 590, PM, 46, GREY, "fade")], trans="whip", cam=(1.0, 1.06))
add(A(b, "The offer was simple."), [Card("TERM SHEET · 2000", "Buyer: Blockbuster\nTarget: Netflix\nPrice: $50,000,000\n\nNetflix = online arm\nStores promote Netflix", A(b, "The offer was simple."), CX, 520, 1000, 640, cps=28)],
    trans="cut", cam=(1.0, 1.05))
add(A(b, "Online plus physical."), [Pic("envelope", A(b, "Online plus physical."), 560, 500, .9, "slide_l"), Text("+", A(b, "Clicks plus bricks."), CX, 500, AB, 140, GOLD, "pop"), Pic("store", A(b, "Clicks plus bricks.") + .2, 1360, 500, .8, "slide_r"),
        Text("CLICKS + BRICKS", A(b, "Clicks plus bricks."), CX, 860, AB, 80, PAPER, "slam")], trans="whip", cam=(1.0, 1.05))
add(A(b, "From Blockbuster's side,"), [Text("WHY NO MADE SENSE (THEN)", A(b, "From Blockbuster's side,"), CX, 220, PB, 44, GOLD, "type"),
        Text("› Netflix was tiny", A(b, "Netflix was tiny."), 360, 360, AB, 60, PAPER, "slide_l", anchor="lm"), Text("› it was losing money", A(b, "It was losing money."), 360, 470, AB, 60, PAPER, "slide_l", anchor="lm"),
        Text("› DVD by mail = a niche", A(b, "DVD by mail was a niche"), 360, 580, AB, 60, PAPER, "slide_l", anchor="lm"), Text("› dot-coms were collapsing", A(b, "collapsing one after another."), 360, 690, AB, 60, PAPER, "slide_l", anchor="lm")],
    trans="cut", cam=(1.0, 1.04))
add(A(b, "Blockbuster said no."), [Stamp("NO", A(b, "Blockbuster said no."), CX, 420, 220, RED, -6), Text("a very quiet flight home", A(b, "the flight home was very quiet."), CX, 760, DM, 70, GREY, "fade")], bg="black", trans="flash", cam=(1.0, 1.1))
add(A(b, "Two founders,"), [Text("THEY KEPT GOING ALONE", A(b, "keep going alone."), CX, 480, AB, 100, PAPER, "slam"), Text("told they were a joke", A(b, "they were a joke."), CX, 640, PM, 48, GREY, "type")], trans="cut", cam=(1.0, 1.06))
add(A(b, "Over the next three years,"), [Counter(0, 1000000, "{}", A(b, "one million subscribers."), 520, 400, d=1.4, size=120, color=RED), Text("NETFLIX SUBSCRIBERS (~2003)", A(b, "one million subscribers.") + .4, 520, 520, PB, 38, GREY, "fade"),
        Counter(0, 500, "~${}M", A(b, "five hundred million dollars,"), 1400, 400, d=1.2, size=140, color=GREEN), Text("NETFLIX REVENUE · 2004", A(b, "five hundred million dollars,") + .4, 1400, 520, PB, 38, GREY, "fade"),
        Text("10× THE PRICE BLOCKBUSTER REFUSED", A(b, "ten times the price"), CX, 760, AB, 70, GOLD, "slam")], trans="whip", cam=(1.0, 1.05))

# ================= CHAPTER 4 =================
b = "c4"; chapter(b, 4)
add(A(b), [Text("THE PART EVERYBODY LEAVES OUT", A(b, "Here is the part"), CX, 380, AB, 80, PAPER, "slam"), Text("Antioco understood the threat.", A(b, "Antioco eventually understood"), CX, 560, DM, 70, GOLD, "fade"),
        Text("AND HE FOUGHT BACK.", A(b, "he fought back hard."), CX, 720, AB, 90, GREEN, "slam")], trans="cut", cam=(1.0, 1.08), header=H(4) + " · THE COMEBACK")
add(A(b, "In 2004, Blockbuster launched"), [Text("2004", A(b, "In 2004,"), 480, 300, AB, 180, GOLD, "slam"), Text("BLOCKBUSTER ONLINE", A(b, "Blockbuster Online."), 480, 480, AB, 60, PAPER, "pop"),
        Pic("envelope", A(b, "Blockbuster Online.") + .2, 480, 740, .7, "slide_u"), Counter(0, 1000000, "{}+", A(b, "more than a million subscribers"), 1380, 450, d=1.4, size=110, color=GREEN),
        Text("SUBSCRIBERS IN < 1 YEAR", A(b, "in less than a year."), 1380, 580, PB, 40, GREY, "fade")], trans="whip", cam=(1.0, 1.05))
add(A(b, "Then, in 2005,"), [Pic("clock", A(b, "Then, in 2005,"), 560, 500, 1.0, "pop"), Stamp("LATE FEES: KILLED", A(b, "He killed late fees."), 1350, 400, 80, GREEN, -6),
        Text("cost: hundreds of millions", A(b, "hundreds of millions of dollars"), 1350, 640, PM, 44, RED, "type")], trans="cut", cam=(1.0, 1.06), header="2005")
add(A(b, "And in 2006,"), [Text("TOTAL ACCESS · 2006", A(b, "It was called Total Access."), CX, 230, AB, 100, GOLD, "slam"),
        Pic("envelope", A(b, "Rent online,"), 360, 560, .6, "pop"), Text("→", A(b, "get the DVD by mail,"), 700, 560, AB, 100, GREY, "pop"), Pic("store", A(b, "return it at any Blockbuster store"), 1060, 560, .55, "pop"),
        Text("→", A(b, "walk out with a new movie"), 1400, 560, AB, 100, GREY, "pop"), Pic("dvd", A(b, "walk out with a new movie"), 1660, 560, .55, "pop"),
        Text("NETFLIX HAD NO STORES.", A(b, "Netflix had no stores."), CX, 860, AB, 70, RED, "slam")], trans="whip", cam=(1.0, 1.04), header="THE WEAPON")
add(A(b, "It worked."), [Bars([("BLOCKBUSTER ONLINE · END OF 2006", 2, GREEN, "~2M subs"), ("NETFLIX · ONE QUARTER OF 2007", 1, RED, "-55,000 subs")], A(b, "It worked.") + .2, x0=300, y0=360, w=900, h=100, gap=260, vmax=2.2, dt=1.6, lsize=36),
        Text("FOR A MOMENT, THE GIANT WAS WINNING", A(b, "For a moment,"), CX, 880, AB, 64, GREEN, "slam")], trans="cut", cam=(1.0, 1.04))

# ================= CHAPTER 5 =================
b = "c5"; chapter(b, 5)
add(A(b), [Text("BUT WINNING WAS EXPENSIVE.", A(b), CX, 300, AB, 90, PAPER, "slam"), Counter(0, 1, "~${}B DEBT", A(b, "around a billion dollars of debt."), CX, 500, d=.8, size=150, color=RED),
        Text("~$2 lost per in-store swap", A(b, "around two dollars a swap."), CX, 680, PM, 48, GREY, "type"), Text("a hole in the profits", A(b, "blown a hole"), CX, 790, PM, 48, GREY, "type")], trans="cut", cam=(1.0, 1.05), header=H(5) + " · THE BOARD")
add(A(b, "Wall Street did not see"), [Line([(200, 400), (500, 450), (800, 560), (1100, 640), (1400, 760), (1700, 860)], A(b, "Wall Street did not see"), d=2.0, color=RED, w=12),
        Text("WALL STREET SAW:", A(b, "Wall Street did not see"), 1300, 250, PB, 44, GREY, "fade"), Text("MONEY IT DID NOT HAVE", A(b, "spending money it did not have."), 1100, 360, AB, 64, RED, "slam")], trans="whip", cam=(1.0, 1.04))
add(A(b, "And one investor"), [Text("CARL ICAHN", A(b, "Carl Icahn,"), 520, 380, AB, 120, PAPER, "slam"), Text("activist investor", A(b, "the famous activist investor,"), 520, 520, PM, 44, GREY, "fade"),
        Counter(0, 10, "~{}%", A(b, "nearly ten percent"), 1400, 380, d=.8, size=150, color=GOLD), Text("+ BOARD SEATS", A(b, "seats on the board."), 1400, 540, AB, 60, PAPER, "pop"),
        Text("fought over strategy... and pay", A(b, "He fought with Antioco"), CX, 780, DM, 60, PAPER, "fade")], trans="cut", cam=(1.0, 1.05), header="THE ACTIVIST")
add(A(b, "In 2007, Antioco left."), [Text("2007", A(b, "In 2007, Antioco left."), CX, 360, AB, 200, GOLD, "slam"), Stamp("CEO OUT", A(b, "Antioco left.") + .3, CX, 620, 110, RED, -8)], bg="black", trans="flash", cam=(1.0, 1.1))
add(A(b, "His replacement"), [Text("JIM KEYES", A(b, "Jim Keyes,"), 520, 380, AB, 120, PAPER, "slam"), Text("ex-CEO of 7-Eleven", A(b, "7-Eleven"), 520, 520, PM, 44, GREY, "fade"),
        Text("STOP FUNDING ONLINE", A(b, "stop pouring money"), 1400, 380, AB, 64, RED, "slam"), Text("FOCUS ON THE STORES", A(b, "focus on the stores."), 1400, 500, AB, 64, GOLD, "slam")], trans="whip", cam=(1.0, 1.05), header="THE NEW CEO")
add(A(b, "It was the Kodak trap"), [Text("THE KODAK TRAP", A(b, "It was the Kodak trap"), CX, 380, AB, 130, PAPER, "slam"), Text("PROTECT THE TOLL BOOTH.", A(b, "Protect the toll booth."), CX, 580, AB, 90, RED, "slam"),
        Text("see Case #001", A(b, "Protect the toll booth.") + .5, CX, 720, PM, 40, GREY, "fade")], bg="grid", trans="glitch", cam=(1.0, 1.08))

# ================= CHAPTER 6 =================
b = "c6"; chapter(b, 6)
add(A(b), [Pic("store", A(b) + .2, CX, 520, 1.0, "pop"), Text("ATTACKED FROM TWO SIDES", A(b, "attacked from two sides"), CX, 200, AB, 80, RED, "slam")], trans="cut", cam=(1.0, 1.06), header=H(6) + " · THE RED BOX AND THE STREAM")
add(A(b, "From below came"), [Pic("kiosk", A(b, "a red kiosk."), 520, 540, 1.0, "slide_u"), Text("FROM BELOW", A(b, "From below came"), 1350, 300, PB, 50, GOLD, "type"),
        Counter(0, 1, "${} / NIGHT", A(b, "around one dollar a night."), 1350, 450, d=.5, size=110, color=GREEN), Text("no store · no staff · no rent", A(b, "No store, no staff, no rent."), 1350, 600, PM, 44, PAPER, "type")], trans="whip", cam=(1.0, 1.05), header="REDBOX")
add(A(b, "Redbox did not need"), [Text("It only needed you to\nwalk past it while buying milk.", A(b, "It only needed you"), CX, 330, DM, 72, PAPER, "fade", align="center"),
        Dots(300, A(b, "tens of thousands"), 360, 560, 30, r=10, step=40, color=RED, d=2.0), Text("TENS OF THOUSANDS OF KIOSKS", A(b, "tens of thousands"), CX, 1000 - 40, AB, 56, RED, "pop")], trans="cut", cam=(1.0, 1.04))
add(A(b, "From above came"), [Pic("play", A(b, "From above came"), 560, 520, 1.0, "pop"), Text("FROM ABOVE", A(b, "From above came"), 1350, 300, PB, 50, GOLD, "type"),
        Text("2007 · STREAMING", A(b, "Netflix launched streaming."), 1350, 450, AB, 80, RED, "slam"), Text("no disc at all", A(b, "the disc itself."), 1350, 600, PM, 48, PAPER, "type")], trans="whip", cam=(1.0, 1.05), header="STREAMING")
add(A(b, "Think about the position"), [Text("STORE", A(b, "A store needs rent,"), 360, 300, AB, 70, PAPER, "pop"), Bars([("rent · staff · power · inventory", 100, RED, "$$$")], A(b, "A store needs rent,") + .2, x0=600, y0=260, w=900, h=70, vmax=100),
        Text("KIOSK", A(b, "A kiosk needs"), 360, 520, AB, 70, PAPER, "pop"), Bars([("almost nothing", 20, GOLD, "$")], A(b, "A kiosk needs") + .2, x0=600, y0=480, w=900, h=70, vmax=100),
        Text("STREAM", A(b, "And a stream needs"), 360, 740, AB, 70, PAPER, "pop"), Bars([("no physical copy", 4, GREEN, "~0")], A(b, "And a stream needs") + .2, x0=600, y0=700, w=900, h=70, vmax=100)],
    trans="cut", cam=(1.0, 1.03), header="COST TO SERVE ONE RENTAL")
add(A(b, "Blockbuster's stores were now"), [Text("TOO EXPENSIVE FOR THE LOW END", A(b, "too expensive for the low end"), CX, 330, AB, 70, RED, "slam"), Text("TOO SLOW FOR THE HIGH END", A(b, "too slow for the high end."), CX, 470, AB, 70, RED, "slam"),
        Text("the $1B of debt did not go away", A(b, "did not go away."), CX, 640, PM, 46, GREY, "type")], trans="whip", cam=(1.0, 1.05))
years = list(range(2000, 2011)); stores = [7.7, 7.8, 8.5, 8.9, 9.1, 9.0, 8.0, 7.8, 7.4, 6.5, 4.5]
add(A(b, "On September 23, 2010,"), [Chart(years, stores, A(b, "Store after store closed.") - 1.5, box=(260, 300, 1460, 860), d=2.5, vmax=10, ysteps=2, vfmt="{:.0f}K", peak=4, xticks=[2000, 2004, 2010], note="BLOCKBUSTER STORES, THOUSANDS · ILLUSTRATIVE TREND, PEAK ~9,000 (2004)"),
        Text("SEPTEMBER 23, 2010", A(b, "On September 23, 2010,"), 260, 200, DM, 80, PAPER, "type", anchor="lm", cps=20), Stamp("BANKRUPT", A(b, "filed for bankruptcy."), 1450, 700, 110, RED, -12)],
    trans="cut", cam=(1.0, 1.05), header="THE END")

# ================= CHAPTER 7 =================
b = "c7"; chapter(b, 7)
add(A(b), [Text("2011 · AUCTION", A(b), CX, 280, PB, 50, GOLD, "type"), Text("DISH", A(b, "the satellite TV company Dish"), CX, 430, AB, 140, PAPER, "slam"),
        Counter(0, 320, "~${}M", A(b, "three hundred and twenty million"), CX, 630, d=1.2, size=130, color=RED), Text("for what was left", A(b, "for around three hundred"), CX, 780, PM, 44, GREY, "fade")], trans="cut", cam=(1.0, 1.05), header=H(7) + " · THE LAST STORE")
add(A(b, "Almost."), [Text("ALMOST.", A(b, "Almost."), CX, 300, AB, 140, GOLD, "slam"), Pic("store", A(b, "In Bend, Oregon,"), CX, 640, .9, "slide_u"), Text("BEND, OREGON", A(b, "In Bend, Oregon,"), CX, 920, PB, 50, PAPER, "type")],
    bg="black", trans="flash", cam=(1.0, 1.08))
add(A(b, "It became a tourist"), [Text("A MUSEUM OF\nFRIDAY NIGHTS", A(b, "a museum of Friday nights."), CX, 470, AB, 110, PAPER, "slam", align="center"), Text("people travel from other countries for a photo", A(b, "People travel"), CX, 720, PM, 40, GREY, "type")], trans="cut", cam=(1.0, 1.06))
add(A(b, "Meanwhile, the company"), [Text("REFUSED FOR $50M", A(b, "refused to buy for fifty million"), 520, 360, AB, 70, GREY, "pop"), Text("NETFLIX", A(b, "became one of the biggest"), 520, 500, AB, 140, RED, "slam"),
        Dots(400, A(b, "hundreds of millions of subscribers"), 1060, 280, 25, r=7, step=28, color=RED, d=2.0), Text("HUNDREDS OF MILLIONS OF SUBSCRIBERS", A(b, "hundreds of millions of subscribers") + .5, CX, 880, AB, 50, PAPER, "pop")], trans="whip", cam=(1.0, 1.04))
add(A(b, "Netflix later shut down"), [Pic("envelope", A(b, "Netflix later shut down"), 560, 500, .9, "pop"), Stamp("SHUT DOWN", A(b, "Netflix later shut down") + .3, 560, 500, 70, RED, -10),
        Text("It moved on to the next thing\nbefore the old thing died.", A(b, "It had moved on"), 1350, 480, DM, 56, PAPER, "fade", align="center")], trans="cut", cam=(1.0, 1.05))

# ================= ENDING =================
b = "end"; chapter(b, 8)
add(A(b), [Text("WHAT REALLY KILLED BLOCKBUSTER?", A(b, "So what really killed"), CX, 420, AB, 80, PAPER, "slam")], bg="black", trans="cut", cam=(1.0, 1.08), header="CASE #002 · BLOCKBUSTER · THE LESSON")
add(A(b, "Not the laugh"), [Text("NOT THE LAUGH (2000)", A(b, "Not the laugh"), 520, 360, AB, 64, GREY, "pop"), Text("survivable", A(b, "a survivable one."), 520, 470, PM, 44, GREEN, "type"),
        Text("A SECOND CHANCE", A(b, "Blockbuster had a second chance,"), 1400, 360, AB, 64, PAPER, "pop"), Text("Total Access was working", A(b, "Total Access was working."), 1400, 470, PM, 44, GREEN, "type")], trans="whip", cam=(1.0, 1.05))
add(A(b, "What killed Blockbuster"), [Text("THE STORES", A(b, "The stores were the past,"), 520, 380, AB, 100, GOLD, "pop"), Text("= THE PAST", A(b, "The stores were the past,") + .4, 520, 500, AB, 70, GREY, "pop"),
        Text("ONLINE", A(b, "the online service was the future,"), 1400, 380, AB, 100, GREEN, "pop"), Text("= THE FUTURE", A(b, "the online service was the future,") + .4, 1400, 500, AB, 70, GREY, "pop"),
        Stamp("CHOSE THE PAST", A(b, "the board chose the past,"), CX, 740, 80, RED, -5)], trans="cut", cam=(1.0, 1.04))
add(A(b, "Disruption rarely kills you"), [Text("Disruption rarely kills you\nin one meeting.", A(b, "Disruption rarely kills you"), CX, 380, DM, 80, PAPER, "fade", align="center"),
        Text("IT KILLS YOU IN THE MEETING\nAFTER YOU ALMOST SURVIVED.", A(b, "It kills you in the meeting"), CX, 660, AB, 76, RED, "slam", align="center")], bg="grid", trans="flash", cam=(1.0, 1.1))
add(A(b, "And Blockbuster was not"), [Text("NEXT CASE", A(b, "That case is next."), CX, 250, PB, 50, GOLD, "type"), Text("CASE #003", A(b, "There was a phone company"), CX, 400, AB, 150, PAPER, "slam"),
        Text("half of all mobile phones on Earth", A(b, "half of all the mobile phones"), CX, 580, DM, 64, PAPER, "fade"), Text("then California walked in", A(b, "a computer company from California"), CX, 720, PM, 48, GREY, "type")], trans="whip", cam=(1.0, 1.05))
add(A(b, "This is Boardroom Autopsy."), [Text("BOARDROOM AUTOPSY", A(b, "This is Boardroom Autopsy."), CX, 440, AB, 130, PAPER, "slam"), Line([(560, 600), (800, 600), (840, 560), (880, 650), (920, 600), (1360, 600)], A(b, "This is Boardroom Autopsy."), d=1.0, color=GREEN, w=8, dot=False),
        Text("SUBSCRIBE · OPEN THE NEXT CASE", A(b, "Subscribe,"), CX, 760, PB, 50, GOLD, "type"), Stamp("CASE CLOSED", A(b, "next case.") + .8, CX, 900, 70, RED, -6)], bg="grid", trans="glitch", cam=(1.0, 1.06))

E.finalize(TL.TOTAL)
if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "timing"
    if cmd == "timing":
        json.dump({"TOTAL": TL.TOTAL, "ORDER": ORDER, "START": TL.START, "DUR": TL.DUR, "BT": TL.BT, "WORDS": TL.WORDS, "events": E.events()}, open(HERE + "/tm_longo.json", "w"))
        print("total", round(TL.TOTAL, 1), "s", len(E.SC), "cenas | âncoras não achadas:", TL.missing, "| aproximadas:", TL.fallback)
    elif cmd == "still":
        for t in map(float, sys.argv[2:]): E.frame(t).save(f"/tmp/b_{t:.1f}.jpg", quality=88)
    elif cmd == "render":
        render(E, HERE + "/frames_longo", fps=24, procs=4)
