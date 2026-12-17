# Case #001 · Kodak · vídeo longo (1920x1080)
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../motor"))
from bae import *

HERE = os.path.dirname(os.path.abspath(__file__))
BL = json.load(open(HERE + "/blocks.json")); TITLES = json.load(open(HERE + "/titles.json"))
ORDER = ["h0", "c1", "c2", "c3", "c4", "c5", "c6", "c7", "c8", "end"]
GAPS = {"c1": 4.2, **{c: 2.6 for c in ORDER[2:]}}
TL = Timeline(BL, HERE + "/audio", ORDER, gaps=GAPS, tail=6.0); A = TL.A
TICK = [("EK", "BANKRUPT 2012", False), ("FILM", "FADING", False), ("DIGITAL", "RISING", True), ("IG", "$1.0B SALE", True), ("FUJI", "PIVOTED", True), ("PRINTS", "FADING", False)]
E = Engine(ticker=TICK); add = E.add
CX, CY = 960, 520
def H(n): return f"CASE #001 · KODAK · CHAPTER {n}"
def chapter(b, n):
    t = TL.START[b] - GAPS[b] + .1
    add(t, [Text(f"CHAPTER {n}", t + .1, CX, 380, PB, 40, GOLD, "fade"), Text(TITLES[b], t + .3, CX, 500, DM, 120, PAPER, "slide_u"),
            Line([(560, 640), (1360, 640)], t + .5, d=.8, color=GREEN, w=5, dot=False)], bg="grid", cam=(1.0, 1.04), trans="glitch")

# ================= HOOK =================
b = "h0"
add(0, [Text("1975", .2, CX, 300, AB, 260, GOLD, "slam"), Text("ROCHESTER, NEW YORK", A(b, "Rochester,"), CX, 520, PB, 48, PAPER, "type"),
        Pic("building", A(b, "conference room") - .2, CX, 800, .6, "slide_u")], bg="grid", cam=(1.0, 1.1))
add(A(b, "carrying a box"), [Pic("camera75", A(b, "carrying a box") + .1, 700, 520, 1.1, "pop"), Text("~8 LB", A(b, "eight pounds"), 1400, 360, AB, 140, PAPER, "slam"),
        Counter(0, 23, "{} SEC", A(b, "twenty-three seconds"), 1400, 600, d=1.2, size=120, color=GOLD), Text("PER PHOTO", A(b, "twenty-three seconds") + .3, 1400, 720, PB, 40, GREY, "fade")],
    trans="whip", cam=(1.0, 1.08), header="THE PROTOTYPE")
add(A(b, "and it saved it"), [Pic("cassette", A(b, "and it saved it") - .1, 650, 520, 1.3, "slide_l"), Text("SAVED TO A\nCASSETTE TAPE", A(b, "cassette tape") - .4, 1350, 520, AB, 90, PAPER, "pop", align="center")],
    trans="cut", cam=(1.05, 1.0))
add(A(b, "It was the world's first"), [Text("THE WORLD'S FIRST", A(b, "It was the world's first"), CX, 380, AB, 110, PAPER, "slam"), Text("DIGITAL CAMERA", A(b, "digital camera.") - .2, CX, 540, AB, 150, GREEN, "slam"),
        Text("Built at Eastman Kodak by engineer Steve Sasson", A(b, "digital camera.") + .6, CX, 720, PM, 34, GREY, "fade")], trans="flash", cam=(1.0, 1.1))
add(A(b, "And the company that built it"), [Pic("building", A(b, "And the company") + .1, 620, 540, .9, "slide_u"),
        Text("#1", A(b, "the biggest photography"), 1350, 400, AB, 260, GOLD, "slam"), Text("PHOTOGRAPHY COMPANY\nON EARTH", A(b, "company on Earth.") - .5, 1350, 640, PB, 46, PAPER, "fade", align="center")],
    trans="whip", cam=(1.0, 1.06))
add(A(b, "The executives watched"), [Card("MEETING NOTES · 1975 · CONFIDENTIAL", "Demo: filmless camera.\n\nReaction:\n\"That's cute...\n but don't tell anyone\nabout it.\"", A(b, "The executives watched"), CX, 540, 1100, 600, cps=26, stampt=A(b, "don't tell anyone") + .2, stamp_txt="BURIED")],
    bg="grid", trans="cut", cam=(1.0, 1.08))
add(A(b, "Thirty-seven years later,"), [Timeline_(1970, 2015, A(b, "Thirty-seven years later,"), [(1975, "THE INVENTION", GREEN, A(b, "Thirty-seven years later,") + .3), (2012, "BANKRUPTCY", RED, A(b, "filed for bankruptcy.") - .3)], y=560),
        Text("37 YEARS", A(b, "Thirty-seven years later,") + .8, CX, 300, AB, 110, PAPER, "pop")], trans="whip", cam=(1.0, 1.05))
add(A(b, "The same year,"), [Pic("phone", A(b, "a photo app") - .2, 560, 540, 1.0, "slide_u"), Counter(0, 13, "{} EMPLOYEES", A(b, "thirteen employees"), 1320, 400, d=.8, size=110, color=PAPER),
        Counter(0, 1, "${} BILLION", A(b, "sold for one billion"), 1320, 620, d=.6, size=130, color=GREEN)], trans="cut", cam=(1.0, 1.08), header="SAME YEAR · 2012")
add(A(b, "This is the story"), [Text("KODAK", A(b, "This is the story"), CX, 330, AB, 240, PAPER, "slam"),
        Text("NOT A COMPANY THAT MISSED THE FUTURE", A(b, "Not a company"), CX, 560, PB, 46, GREY, "type", cps=40),
        Text("IT SAW IT FIRST", A(b, "saw it first,"), CX, 680, AB, 90, GREEN, "slam"), Stamp("TOO DANGEROUS TO LOVE", A(b, "too dangerous") , CX, 860, 70, RED, -4)], trans="flash", cam=(1.0, 1.1))
# título do caso
t = TL.START["c1"] - GAPS["c1"] + .1
add(t, [Pic("film", t + .1, CX, 330, .7, "pop"), Text("BOARDROOM AUTOPSY", t + .3, CX, 600, AB, 110, PAPER, "slam"), Text("CASE #001 · KODAK", t + .9, CX, 740, PB, 54, GOLD, "type", cps=34),
        Stamp("CASE OPEN", t + 2.4, 1560, 880, 60, RED, -8)], bg="grid", trans="glitch", cam=(1.0, 1.06))

# ================= CHAPTER 1 =================
b = "c1"; chapter(b, 1) if False else None
add(A(b), [Text("To understand why Kodak hesitated,", A(b) + .1, CX, 420, DM, 72, PAPER, "fade"), Text("look at how good the business was.", A(b, "how insanely good") - .3, CX, 540, DM, 72, GOLD, "fade")],
    trans="cut", cam=(1.0, 1.06), header=H(1) + " · YOU PRESS THE BUTTON")
add(A(b, "In 1888,"), [Text("1888", A(b, "In 1888,"), 480, 300, AB, 200, GOLD, "slam"), Text("GEORGE EASTMAN\nbank clerk", A(b, "George Eastman"), 480, 540, PB, 46, PAPER, "fade", align="center"),
        Pic("box1888", A(b, "sold a camera") - .1, 1350, 480, 1.0, "slide_r"), Counter(0, 25, "${}", A(b, "twenty-five dollars."), 1350, 800, d=.8, size=110, color=GREEN)], trans="whip", cam=(1.0, 1.06))
add(A(b, "It came loaded"), [Dots(100, A(b, "It came loaded"), 160, 330, 20, r=11, step=34, color=PAPER, d=1.6), Text("100 PICTURES", A(b, "one hundred pictures."), 1350, 420, AB, 110, PAPER, "slam"),
        Text("film included", A(b, "one hundred pictures.") + .4, 1350, 540, PM, 40, GREY, "fade")], trans="cut", cam=(1.0, 1.05))
add(A(b, "When you were done,"), [Text("1 · MAIL THE CAMERA TO ROCHESTER", A(b, "you mailed the whole"), 260, 330, PB, 44, PAPER, "slide_l", anchor="lm"),
        Text("2 · KODAK DEVELOPS THE PHOTOS", A(b, "Kodak developed"), 260, 470, PB, 44, PAPER, "slide_l", anchor="lm"),
        Text("3 · RELOADS THE FILM", A(b, "reloaded the camera,"), 260, 610, PB, 44, PAPER, "slide_l", anchor="lm"),
        Text("4 · MAILS IT BACK TO YOU", A(b, "mailed it back"), 260, 750, PB, 44, GREEN, "slide_l", anchor="lm")], bg="grid", trans="whip", cam=(1.0, 1.04))
add(A(b, "The slogan was perfect:"), [Text("\u201cYou press the button,\nwe do the rest.\u201d", A(b, "You press the button,"), CX, 480, DM, 120, PAPER, "fade", align="center"),
        Text("KODAK SLOGAN · 1888", A(b, "we do the rest.") + .3, CX, 760, PB, 34, GOLD, "fade")], bg="black", trans="fade", cam=(1.0, 1.08))
add(A(b, "Eastman had figured out"), [Pic("camera75", A(b, "The camera was not") - .1, 540, 480, .7, "pop"), Stamp("NOT THE PRODUCT", A(b, "not the product.") , 540, 760, 60, RED, -6),
        Pic("film", A(b, "The film was.") - .1, 1380, 480, .85, "pop"), Text("THE PRODUCT", A(b, "The film was.") + .2, 1380, 760, AB, 70, GREEN, "slam")],
    trans="cut", cam=(1.0, 1.06), header="THE BUSINESS MODEL")
add(A(b, "Every birthday,"), [Text("BIRTHDAY", A(b, "Every birthday,"), 420, 360, AB, 70, PAPER, "pop"), Text("WEDDING", A(b, "every wedding,"), 960, 360, AB, 70, PAPER, "pop"), Text("VACATION", A(b, "every vacation"), 1500, 360, AB, 70, PAPER, "pop"),
        Text("= ANOTHER ROLL", A(b, "another roll,"), CX, 560, AB, 110, GOLD, "slam"), Text("another envelope · another trip to the lab", A(b, "another envelope,"), CX, 720, PM, 40, GREY, "type")], trans="whip", cam=(1.0, 1.06))
add(A(b, "And every single one"), [Line([(200, 820), (500, 720), (760, 640), (1000, 520), (1260, 450), (1500, 340), (1720, 260)], A(b, "And every single one"), d=3.2, color=GREEN, w=12),
        Text("EVERY CLICK = $ TO ROCHESTER", A(b, "sent a little bit"), CX, 180, AB, 70, PAPER, "pop")], trans="cut", cam=(1.0, 1.05))
add(A(b, "In 1900,"), [Text("1900", A(b, "In 1900,"), 480, 280, AB, 180, GOLD, "slam"), Pic("brownie", A(b, "the Brownie,"), 480, 650, 1.1, "pop"),
        Counter(0, 1, "${}", A(b, "cost one dollar."), 1380, 420, d=.5, size=260, color=GREEN), Text("ONE DOLLAR.", A(b, "One dollar.", 1) + .1, 1380, 660, AB, 80, PAPER, "slam")],
    trans="whip", cam=(1.0, 1.07), header="THE BROWNIE")
add(A(b, "Kodak barely cared"), [Text("THE CAMERA", A(b, "the camera was just"), 520, 380, AB, 80, GREY, "pop"), Text("= THE DOOR", A(b, "the door."), 520, 500, AB, 80, PAPER, "slam"),
        Pic("booth", A(b, "The film was the toll booth,") - .1, 1350, 470, 1.0, "slide_r"), Text("FILM = THE TOLL BOOTH", A(b, "toll booth,") , 1350, 760, AB, 60, GOLD, "slam"),
        Text("AND KODAK OWNED THE ROAD", A(b, "owned the road."), CX, 900, PB, 44, GREEN, "type", cps=40)], trans="cut", cam=(1.0, 1.06))

# ================= CHAPTER 2 =================
b = "c2"; chapter(b, 2)
add(A(b), [Line([(160, 800), (420, 740), (700, 640), (980, 560), (1260, 470), (1540, 380), (1760, 300)], A(b) + .2, d=4.0, color=GREEN, w=12),
        Text("70 YEARS OF GROWTH", A(b, "seventy years,"), CX, 200, AB, 90, PAPER, "slam"), Text("1900 → 1970s", A(b, "the machine just worked.") , CX, 320, PB, 40, GOLD, "fade")], trans="cut", cam=(1.0, 1.06), header=H(2) + " · THE TOLL BOOTH")
add(A(b, "By the mid-1970s,"), [Bars([("FILM SOLD IN THE U.S.", 90, GOLD, "~90%"), ("CAMERAS SOLD IN THE U.S.", 85, GREEN, "~85%")], A(b, "Kodak sold about") - .2, x0=300, y0=420, w=1100, h=110, gap=260, vmax=100, dt=.9, lsize=40),
        Text("KODAK MARKET SHARE · 1976", A(b, "By the mid-1970s,"), 300, 260, PB, 40, PAPER, "type", anchor="lm")], trans="whip", cam=(1.0, 1.05))
add(A(b, "\"A Kodak moment\""), [Text("\u201cA KODAK\nMOMENT\u201d", A(b, "\"A Kodak moment\""), CX, 470, AB, 170, GOLD, "slam", align="center"),
        Text("the brand became a phrase", A(b, "everyday phrase.") , CX, 790, PM, 40, GREY, "fade")], bg="black", trans="flash", cam=(1.0, 1.1))
add(A(b, "The company grew"), [Text("LATE 1980s · PEAK", A(b, "At its peak,"), 300, 230, PB, 40, GOLD, "type", anchor="lm"),
        Counter(0, 145000, "{}", A(b, "one hundred and forty-five"), 300, 400, d=1.8, size=180, color=PAPER, anchor="lm"), Text("EMPLOYEES WORLDWIDE", A(b, "employed around") + .2, 300, 560, AB, 60, GREY, "fade", anchor="lm"),
        Dots(600, A(b, "employed around"), 1150, 300, 30, r=6, step=20, color=GREEN, d=2.5)], trans="whip", cam=(1.0, 1.05), header="A SMALL COUNTRY")
add(A(b, "Rochester was a company town,"), [Pic("building", A(b, "Rochester was a company town,"), 560, 520, .9, "slide_u"), Text("ROCHESTER, NY", A(b, "Rochester was") + .2, 1350, 360, AB, 90, PAPER, "slam"),
        Text("parks · theaters · schools", A(b, "with parks,"), 1350, 500, PM, 44, GOLD, "type"), Text("built with Eastman money", A(b, "built with Eastman money.") , 1350, 600, PM, 40, GREY, "fade")], trans="cut", cam=(1.0, 1.07))
add(A(b, "And the margins"), [Pic("film", A(b, "Film was cheap chemistry") - .2, 560, 500, .9, "pop"), Text("CHEAP CHEMISTRY", A(b, "cheap chemistry"), 1360, 330, AB, 70, PAPER, "pop"),
        Text("SOLD OVER AND OVER", A(b, "sold over and over"), 1360, 450, AB, 70, GOLD, "pop"), Text("FOR A LIFETIME", A(b, "entire lives."), 1360, 570, AB, 70, GREEN, "slam")], trans="whip", cam=(1.0, 1.06), header="THE MARGINS")
add(A(b, "Paper, chemicals,"), [Text("PAPER", A(b, "Paper, chemicals,"), 380, 480, AB, 80, PAPER, "pop"), Text("+", A(b, "chemicals,") - .1, 660, 480, AB, 80, GOLD, "pop"),
        Text("CHEMICALS", A(b, "chemicals,"), 960, 480, AB, 80, PAPER, "pop"), Text("+", A(b, "processing:") - .1, 1260, 480, AB, 80, GOLD, "pop"), Text("PROCESSING", A(b, "processing:"), 1560, 480, AB, 80, PAPER, "pop"),
        Text("$ AT EVERY STEP AFTER THE CLICK", A(b, "every step after"), CX, 700, AB, 70, GREEN, "slam")], trans="cut", cam=(1.0, 1.05))
add(A(b, "Now hold on"), [Pic("booth", A(b, "Now hold on") + .1, CX, 380, 1.0, "pop"), Text("THE ONE QUESTION:", A(b, "every new idea gets judged"), CX, 680, PB, 44, GREY, "type"),
        Text("DOES IT PROTECT THE TOLL BOOTH?", A(b, "does it protect"), CX, 800, AB, 80, GOLD, "slam")], bg="grid", trans="flash", cam=(1.0, 1.1))

# ================= CHAPTER 3 =================
b = "c3"; chapter(b, 3)
add(A(b), [Text("STEVE SASSON", A(b, "Steve Sasson,") - .1, CX, 360, AB, 140, PAPER, "slam"), Text("Kodak engineer · age 24", A(b, "the young engineer"), CX, 520, PM, 44, GOLD, "type"),
        Pic("camera75", A(b, "eight-pound box.") - .3, CX, 790, .6, "slide_u")], trans="cut", cam=(1.0, 1.06), header=H(3) + " · THE TOASTER")
add(A(b, "His camera was a hack."), [Pic("camera75", A(b, "His camera was a hack."), 620, 520, 1.2, "pop"), Stamp("A HACK", A(b, "was a hack.") + .1, 620, 230, 70, GOLD, 6),
        Text("› Super 8 movie lens", A(b, "Super 8"), 1240, 330, PB, 40, PAPER, "slide_r", anchor="lm"), Text("› new light sensor", A(b, "light sensor,"), 1240, 430, PB, 40, PAPER, "slide_r", anchor="lm"),
        Text("› pile of circuit boards", A(b, "circuit boards,"), 1240, 530, PB, 40, PAPER, "slide_r", anchor="lm"), Text("› cassette recorder", A(b, "cassette recorder."), 1240, 630, PB, 40, PAPER, "slide_r", anchor="lm")],
    trans="whip", cam=(1.0, 1.05))
add(A(b, "The image was"), [Dots(400, A(b, "one hundred by one hundred"), 260, 300, 20, r=9, step=24, color=GREY, d=1.2), Text("100 × 100", A(b, "one hundred by one hundred"), 1350, 330, AB, 140, PAPER, "slam"),
        Counter(0, 10000, "{} PIXELS", A(b, "ten thousand pixels,"), 1350, 500, d=1.0, size=80, color=GOLD), Text("0.01 MEGAPIXELS", A(b, "point zero one"), 1350, 640, AB, 80, RED, "slam")], trans="cut", cam=(1.0, 1.06), header="RESOLUTION")
add(A(b, "To see the picture,"), [Pic("cassette", A(b, "play the tape"), 520, 520, 1.0, "slide_l"), Line([(780, 520), (1080, 520)], A(b, "special reader") - .2, d=.5, color=GOLD, w=8),
        Pic("tv", A(b, "television.") - .4, 1380, 500, 1.0, "slide_r")], trans="whip", cam=(1.0, 1.05))
add(A(b, "It was ugly,"), [Text("UGLY.", A(b, "It was ugly,"), 520, 340, AB, 130, GREY, "slam"), Text("SLOW.", A(b, "slow and absurd."), 960, 480, AB, 130, GREY, "slam"),
        Text("ABSURD.", A(b, "absurd.") , 1400, 620, AB, 130, GREY, "slam"), Text("ALSO OBVIOUSLY THE FUTURE.", A(b, "It was also obviously"), CX, 860, AB, 80, GREEN, "slam")], bg="grid", trans="cut", cam=(1.0, 1.08))
add(A(b, "Sasson later said"), [Text("THE EXECUTIVES' QUESTIONS", A(b, "Sasson later said"), CX, 200, PB, 44, GOLD, "type"),
        Text("Who wants to see photos on a TV?", A(b, "When would anyone"), CX, 360, DM, 64, PAPER, "slide_u"), Text("How would people store them?", A(b, "How would people store"), CX, 480, DM, 64, PAPER, "slide_u"),
        Text("If pictures don't need film...", A(b, "if pictures don't need film,"), CX, 660, DM, 80, PAPER, "slide_u"), Text("WHAT HAPPENS TO US?", A(b, "what happens to us?"), CX, 820, AB, 110, RED, "slam")],
    trans="whip", cam=(1.0, 1.06))
add(A(b, "Kodak did not throw"), [Pic("patent", A(b, "It patented it."), 560, 520, .9, "slide_u"), Text("PATENTED", A(b, "It patented it."), 1350, 420, AB, 110, PAPER, "slam"),
        Text("KEPT RESEARCHING", A(b, "It kept researching."), 1350, 580, AB, 80, GOLD, "slam")], trans="cut", cam=(1.0, 1.06))
add(A(b, "In 1981,"), [Card("INTERNAL REPORT · 1981 · DIGITAL PHOTOGRAPHY", "Finding: digital CAN replace film.\n\nTime to prepare:\n~10 YEARS.", A(b, "In 1981,"), CX, 520, 1180, 560, cps=26, stampt=A(b, "about ten years") + .3, stamp_txt="WARNING")],
    trans="whip", cam=(1.0, 1.08))
add(A(b, "Ten years of warning."), [Counter(0, 10, "{}", A(b, "Ten years of warning."), CX, 400, d=.8, size=300, color=GOLD), Text("YEARS OF WARNING", A(b, "Ten years of warning.") + .4, CX, 640, AB, 90, PAPER, "slam"),
        Text("a gift almost no company ever gets", A(b, "That is a gift"), CX, 800, PM, 44, GREY, "type")], bg="grid", trans="flash", cam=(1.0, 1.1))

# ================= CHAPTER 4 =================
b = "c4"; chapter(b, 4)
add(A(b), [Text("WHAT DID KODAK DO\nWITH ITS TEN YEARS?", A(b) + .1, CX, 500, AB, 110, PAPER, "slam", align="center")], bg="black", trans="cut", cam=(1.0, 1.1), header=H(4) + " · TEN YEARS OF WARNING")
add(A(b, "It tried to use digital"), [Text("DIGITAL", A(b, "use digital"), 520, 420, AB, 120, GREEN, "pop"), Text("→ TO HELP →", A(b, "to help film,"), CX, 420, PB, 44, GREY, "fade"),
        Text("FILM", A(b, "to help film,") + .2, 1400, 420, AB, 120, GOLD, "pop"), Stamp("INSTEAD OF REPLACING IT", A(b, "instead of replacing it."), CX, 660, 60, RED, -4)], trans="whip", cam=(1.0, 1.05))
add(A(b, "It built digital tools"), [Text("PRINTING", A(b, "for printing,"), 480, 380, AB, 80, PAPER, "pop"), Text("SCANNING", A(b, "scanning,"), 960, 380, AB, 80, PAPER, "pop"), Text("EDITING", A(b, "and editing"), 1440, 380, AB, 80, PAPER, "pop"),
        Text("...all ending up on paper", A(b, "still ended up on paper."), CX, 620, DM, 80, GOLD, "fade")], trans="cut", cam=(1.0, 1.05))
add(A(b, "It spent heavily"), [Text("ADVANTIX · 1996", A(b, "called Advantix,"), CX, 250, AB, 110, GOLD, "slam"), Pic("film", A(b, "a new film format") , 560, 600, .8, "slide_l"),
        Counter(0, 500, "~${}M", A(b, "half a billion dollars."), 1360, 560, d=1.2, size=150, color=RED), Text("REPORTED COST", A(b, "at a reported cost") + .2, 1360, 720, PB, 40, GREY, "fade")], trans="whip", cam=(1.0, 1.06), header="A NEW FILM. IN 1996.")
add(A(b, "A new kind of film,"), [Line([(200, 330), (700, 300), (1000, 320), (1260, 470), (1500, 700), (1720, 860)], A(b, "A new kind of film,"), d=2.4, color=GOLD, w=12, turn=2),
        Text("A NEW KIND OF FILM...", A(b, "A new kind of film,"), 220, 200, AB, 64, PAPER, "pop", anchor="lm"), Text("...AS THE WORLD STOPPED\nNEEDING FILM", A(b, "about to stop needing film."), 1700, 560, AB, 64, RED, "slam", anchor="rm", align="right")],
    trans="cut", cam=(1.0, 1.05))
add(A(b, "It also fought"), [Text("KODAK", A(b, "Kodak had entered"), 480, 360, AB, 130, PAPER, "slide_l"), Text("VS", A(b, "and Polaroid sued.") - .3, CX, 360, AB, 90, GOLD, "slam"),
        Text("POLAROID", A(b, "Polaroid's territory,"), 1440, 360, AB, 130, PAPER, "slide_r"), Text("INSTANT PHOTOGRAPHY · PATENT WAR", A(b, "Polaroid sued.") , CX, 560, PB, 40, GREY, "type")], trans="whip", cam=(1.0, 1.06), header="THE WRONG WAR")
add(A(b, "In 1985,"), [Card("U.S. DISTRICT COURT", "POLAROID WINS:\nKODAK INFRINGED\nPATENTS", A(b, "In 1985,"), 700, 500, 900, 520, rot=-3, kind="news", typed=False),
        Text("1986 · KODAK EXITS\nINSTANT CAMERAS", A(b, "leave the instant camera") - .2, 1500, 360, AB, 56, PAPER, "pop", align="center"),
        Counter(0, 925, "${}M", A(b, "in 1991"), 1500, 620, d=1.4, size=130, color=RED), Text("PAID TO POLAROID · 1991", A(b, "nine hundred and twenty-five") + .4, 1500, 760, PB, 34, GREY, "fade")], trans="cut", cam=(1.0, 1.05))
add(A(b, "Meanwhile, on paper,"), [Text("MID-1990s · ON PAPER", A(b, "Meanwhile, on paper,"), 300, 230, PB, 40, GOLD, "type", anchor="lm"),
        Counter(0, 16, "~${}B", A(b, "sixteen billion"), 300, 420, d=1.2, size=170, color=GREEN, anchor="lm"), Text("REVENUE / YEAR", A(b, "sixteen billion") + .4, 300, 560, PB, 40, GREY, "fade", anchor="lm"),
        Counter(0, 30, "~${}B", A(b, "peaked at around thirty"), 1100, 420, d=1.2, size=170, color=GREEN, anchor="lm"), Text("MARKET VALUE (PEAK)", A(b, "peaked at around thirty") + .4, 1100, 560, PB, 40, GREY, "fade", anchor="lm"),
        Text("Hard to convince a board the house is on fire.", A(b, "When the numbers are that good,"), CX, 800, DM, 60, PAPER, "fade")], trans="whip", cam=(1.0, 1.05))

# ================= CHAPTER 5 =================
b = "c5"; chapter(b, 5)
add(A(b), [Text("THE TWIST:", A(b) + .1, CX, 360, PB, 50, GOLD, "type"), Text("KODAK DIDN'T IGNORE\nDIGITAL CAMERAS", A(b, "Kodak didn't ignore"), CX, 540, AB, 100, PAPER, "slam", align="center"),
        Text("FOR A WHILE, IT WAS WINNING", A(b, "it was winning."), CX, 780, AB, 70, GREEN, "slam")], trans="cut", cam=(1.0, 1.08), header=H(5) + " · WINNING THE WRONG WAR")
add(A(b, "In the mid-2000s,"), [Bars([("KODAK", 100, GREEN, "#1"), ("RIVAL A", 92, GREY, ""), ("RIVAL B", 80, GREY, ""), ("RIVAL C", 64, GREY, "")], A(b, "top sellers") - .3, x0=300, y0=330, w=1000, h=80, gap=150, vmax=100, dt=.35),
        Text("U.S. DIGITAL CAMERA SALES · 2005 (illustrative ranking)", A(b, "In the mid-2000s,"), 300, 220, PB, 34, PAPER, "type", anchor="lm")], trans="whip", cam=(1.0, 1.04))
add(A(b, "Its EasyShare cameras"), [Text("EASYSHARE", A(b, "EasyShare"), CX, 280, AB, 140, PAPER, "slam"), Text("camera + dock → computer → PRINTER", A(b, "a little dock"), CX, 450, PB, 46, GOLD, "type"),
        Text("THE CAMERA STILL WANTED YOU TO PRINT", A(b, "still wanted you to print."), CX, 680, AB, 70, RED, "slam")], trans="cut", cam=(1.0, 1.06))
add(A(b, "But digital cameras were"), [Text("FILM", A(b, "With film,"), 520, 260, AB, 100, GOLD, "pop"), Text("$ PER PHOTO", A(b, "every photo made Kodak money."), 520, 380, PB, 46, PAPER, "fade"),
        Dots(120, A(b, "every photo made Kodak money."), 300, 460, 12, r=10, step=38, color=GREEN, d=2.0),
        Text("DIGITAL", A(b, "With a digital camera,"), 1400, 260, AB, 100, GREEN, "pop"), Text("$ ONCE, AT THE REGISTER", A(b, "made money once,"), 1400, 380, PB, 46, PAPER, "fade"),
        Dots(1, A(b, "at the register,"), 1400, 520, 1, r=22, step=40, color=GREEN, d=.1), Text("10,000 PHOTOS: FREE", A(b, "ten thousand photos for free."), 1400, 680, AB, 60, RED, "slam"),
        Stamp("TOLL BOOTH: GONE", A(b, "The toll booth was gone."), CX, 870, 70, RED, -5)], trans="whip", cam=(1.0, 1.04), header="THE MATH")
add(A(b, "And the camera market"), [Text("PRICE WAR", A(b, "brutal competitors"), CX, 300, AB, 150, RED, "slam"), Text("JAPAN · KOREA", A(b, "from Japan and Korea,"), CX, 470, PB, 54, PAPER, "type"),
        Line([(300, 600), (600, 650), (900, 720), (1200, 800), (1500, 860), (1700, 900)], A(b, "fighting on price"), d=1.8, color=RED, w=10)], trans="cut", cam=(1.0, 1.06))
add(A(b, "Then the real killer"), [Text("THE REAL KILLER", A(b, "Then the real killer"), CX, 400, AB, 140, PAPER, "slam"), Text("wasn't a camera at all.", A(b, "it wasn't a camera at all."), CX, 580, DM, 80, GOLD, "fade")],
    bg="black", trans="flash", cam=(1.0, 1.12))
add(A(b, "In 2007,"), [Text("2007", A(b, "In 2007,"), 480, 300, AB, 200, GREEN, "slam"), Pic("phone", A(b, "the smartphone"), 480, 700, .7, "slide_u"),
        Text("PRINTED  →  SENT", A(b, "Pictures stopped being things"), 1350, 380, AB, 80, PAPER, "pop"), Text("\u201cHow do I develop this?\u201d", A(b, "how do I develop this?"), 1350, 560, DM, 58, GREY, "fade"),
        Text("\u201cHow many people saw this?\u201d", A(b, "how many people saw this?"), 1350, 680, DM, 58, GREEN, "fade")], trans="whip", cam=(1.0, 1.05), header="THE SMARTPHONE")
add(A(b, "Kodak actually owned"), [Text("OFOTO", A(b, "called Ofoto,"), 560, 380, AB, 150, PAPER, "slam"), Text("photo sharing site · bought 2001", A(b, "bought back in 2001."), 560, 540, PM, 40, GOLD, "type"),
        Text("COULD HAVE BEEN:", A(b, "It could have been"), 1400, 320, PB, 40, GREY, "fade"), Text("A SOCIAL NETWORK\nFOR PICTURES", A(b, "a social network"), 1400, 450, AB, 64, GREEN, "pop", align="center"),
        Text("WAS USED FOR:", A(b, "Instead, Kodak used it"), 1400, 640, PB, 40, GREY, "fade"), Text("ORDERING PRINTS", A(b, "to order prints."), 1400, 740, AB, 64, RED, "slam")], trans="cut", cam=(1.0, 1.05))

# ================= CHAPTER 6 =================
b = "c6"; chapter(b, 6)
years = list(range(1995, 2012)); rev = [15.0, 16.0, 14.5, 13.4, 14.1, 14.0, 13.2, 12.8, 13.3, 13.5, 14.3, 13.3, 10.3, 9.4, 7.6, 7.2, 6.0]
add(A(b), [Chart(years, rev, A(b), box=(260, 300, 1460, 860), d=4.5, vmax=18, ysteps=3, vfmt="${:.0f}B", peak=1, xticks=[1995, 2000, 2005, 2011], note="KODAK REVENUE, APPROX. (ANNUAL REPORTS)"),
        Text("JANUARY 19, 2012", A(b, "On January 19, 2012,"), 260, 200, DM, 80, PAPER, "type", anchor="lm", cps=20), Stamp("BANKRUPT", A(b, "filed for bankruptcy protection."), 1450, 700, 110, RED, -12)],
    trans="cut", cam=(1.0, 1.05), header=H(6) + " · JANUARY 2012")
add(A(b, "To raise cash,"), [Pic("patent", A(b, "it sold off more than"), 520, 520, .9, "slide_u"), Counter(0, 1100, "{}+ PATENTS", A(b, "more than a thousand"), 1350, 330, d=1.2, size=90, color=PAPER),
        Text("some descended from the toaster camera", A(b, "some of them descended"), 1350, 460, PM, 36, GREY, "type"), Counter(0, 525, "~${}M", A(b, "five hundred and twenty-five"), 1350, 640, d=1.2, size=140, color=RED)], trans="whip", cam=(1.0, 1.05))
add(A(b, "Its photo sharing site"), [Text("KODAK GALLERY (EX-OFOTO)", A(b, "Its photo sharing site"), CX, 330, AB, 80, PAPER, "pop"), Text("SOLD FOR < $25M", A(b, "under twenty-five million."), CX, 520, AB, 120, RED, "slam")], trans="cut", cam=(1.0, 1.06))
add(A(b, "And in April"), [Text("APRIL 2012", A(b, "And in April"), CX, 200, PB, 50, GOLD, "type"), Pic("phone", A(b, "Facebook bought Instagram,") - .2, 520, 560, .9, "slide_u"),
        Text("INSTAGRAM", A(b, "Facebook bought Instagram,"), 1350, 400, AB, 120, PAPER, "slam"), Counter(0, 1, "${} BILLION", A(b, "for one billion dollars."), 1350, 580, d=.6, size=110, color=GREEN)], trans="whip", cam=(1.0, 1.05))
add(A(b, "Instagram had thirteen"), [Text("KODAK · PEAK", A(b, "Instagram had thirteen"), 480, 220, PB, 40, GREY, "fade"), Dots(900, A(b, "Instagram had thirteen"), 200, 300, 30, r=6, step=17, color=GREY, d=1.4),
        Text("145,000", A(b, "Instagram had thirteen") + .6, 480, 880, AB, 80, GREY, "pop"), Text("INSTAGRAM", A(b, "thirteen employees.") - .2, 1450, 220, PB, 40, GREEN, "fade"),
        Dots(13, A(b, "thirteen employees."), 1290, 420, 5, r=24, step=80, color=GREEN, d=1.0), Text("13", A(b, "thirteen employees.") + .5, 1450, 880, AB, 120, GREEN, "slam")], trans="cut", cam=(1.0, 1.04), header="EMPLOYEES")
add(A(b, "Thirteen people,"), [Text("13 PEOPLE", A(b, "Thirteen people,"), CX, 380, AB, 160, GREEN, "slam"), Text("building on the idea Kodak held in its hands", A(b, "building on the exact idea"), CX, 580, DM, 64, PAPER, "fade"),
        Text("SINCE 1975", A(b, "since 1975."), CX, 740, AB, 110, GOLD, "slam")], bg="black", trans="flash", cam=(1.0, 1.1))

# ================= CHAPTER 7 =================
b = "c7"; chapter(b, 7)
add(A(b), [Text("IT WAS NOT INEVITABLE", A(b, "it was not inevitable."), CX, 480, AB, 130, PAPER, "slam")], bg="grid", trans="cut", cam=(1.0, 1.1), header=H(7) + " · THE COMPANY THAT DIDN'T DIE")
add(A(b, "Kodak's great rival"), [Text("KODAK", A(b, "Kodak's great rival"), 520, 300, AB, 120, RED, "slide_l"), Text("FUJIFILM", A(b, "was Fujifilm,"), 1400, 300, AB, 120, GREEN, "slide_r"),
        Text("SAME CLIFF · SAME TIME", A(b, "the same cliff"), CX, 500, PB, 50, PAPER, "type"), Line([(300, 640), (700, 660), (900, 760), (1100, 900)], A(b, "Its film business was collapsing"), d=1.2, color=RED, w=10)],
    trans="whip", cam=(1.0, 1.05))
add(A(b, "But Fujifilm asked"), [Text("KODAK ASKED:", A(b, "But Fujifilm asked") , 520, 330, PB, 44, GREY, "fade"), Text("\u201cHow do we\nprotect film?\u201d", A(b, "how do we protect film?"), 520, 500, DM, 80, RED, "pop", align="center"),
        Text("FUJIFILM ASKED:", A(b, "but \"what are we"), 1400, 330, PB, 44, GREY, "fade"), Text("\u201cWhat are we\nactually good at?\u201d", A(b, "actually good at?"), 1400, 500, DM, 80, GREEN, "pop", align="center")], trans="cut", cam=(1.0, 1.05), header="A DIFFERENT QUESTION")
add(A(b, "The answer was chemistry."), [Text("CHEMISTRY", A(b, "The answer was chemistry."), CX, 300, AB, 160, GOLD, "slam"), Pic("flask", A(b, "Decades of knowledge"), CX, 640, .9, "pop"),
        Text("thin layers · light · collagen", A(b, "about thin layers,"), CX, 900, PM, 44, PAPER, "type")], trans="whip", cam=(1.0, 1.06))
add(A(b, "So Fujifilm moved"), [Text("MEDICAL IMAGING", A(b, "medical imaging,"), 260, 300, AB, 70, PAPER, "slide_l", anchor="lm"), Text("FLAT-SCREEN MATERIALS", A(b, "flat screens,"), 260, 430, AB, 70, PAPER, "slide_l", anchor="lm"),
        Text("PHARMACEUTICALS", A(b, "into pharmaceuticals,"), 260, 560, AB, 70, PAPER, "slide_l", anchor="lm"), Text("...SKIN CARE", A(b, "skin care."), 260, 690, AB, 90, GREEN, "slam", anchor="lm"),
        Line([(1200, 820), (1400, 760), (1550, 640), (1700, 520), (1800, 400)], A(b, "still a large, profitable") - .5, d=1.4, color=GREEN, w=12)], trans="cut", cam=(1.0, 1.04), header="FUJIFILM'S PIVOT")
add(A(b, "Same technology."), [Text("SAME TECHNOLOGY.", A(b, "Same technology."), CX, 330, AB, 100, PAPER, "slam"), Text("SAME DISRUPTION.", A(b, "Same disruption."), CX, 480, AB, 100, PAPER, "slam"),
        Text("DIFFERENT QUESTION.", A(b, "Different question."), CX, 680, AB, 120, GOLD, "slam")], bg="black", trans="flash", cam=(1.0, 1.1))
add(A(b, "Kodak, for its part,"), [Text("2013", A(b, "came out of bankruptcy"), 480, 360, AB, 200, GOLD, "slam"), Text("OUT OF BANKRUPTCY", A(b, "came out of bankruptcy") + .3, 480, 560, PB, 44, PAPER, "fade"),
        Text("commercial printing\n& materials", A(b, "commercial printing"), 1380, 360, DM, 70, PAPER, "fade", align="center"), Pic("film", A(b, "It still makes film,"), 1380, 700, .6, "pop"),
        Text("a shadow of the giant", A(b, "a shadow of the giant"), CX, 920, PM, 44, GREY, "type")], trans="whip", cam=(1.0, 1.05))

# ================= CHAPTER 8 =================
b = "c8"; chapter(b, 8)
add(A(b), [Text("SUMMER 2020", A(b, "In the summer of 2020,"), CX, 300, AB, 150, GOLD, "slam"), Text("the middle of the pandemic", A(b, "in the middle of the pandemic,"), CX, 460, PM, 46, PAPER, "type"),
        Counter(0, 765, "~${}M LOAN", A(b, "seven hundred and sixty-five"), CX, 640, d=1.2, size=120, color=GREEN), Text("from the U.S. government · to make drug ingredients", A(b, "ingredients for medicines."), CX, 780, PM, 36, GREY, "fade")],
    trans="cut", cam=(1.0, 1.05), header=H(8) + " · THE GHOST STOCK")
add(A(b, "A camera company,"), [Pic("camera75", A(b, "A camera company,"), 560, 500, .9, "slide_l"), Text("→", A(b, "making drugs.") - .3, CX, 500, AB, 120, GOLD, "pop"), Pic("pill", A(b, "making drugs."), 1360, 500, 1.0, "slide_r")], trans="whip", cam=(1.0, 1.06))
add(A(b, "The market went wild."), [Chart([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [2.5, 2.6, 2.6, 2.7, 7.9, 14.5, 33.2, 27, 21, 15, 9], A(b, "The market went wild."), box=(260, 300, 1460, 860), d=2.6, vmax=40, ysteps=4, vfmt="${:.0f}", peak=6, xticks=[], note="KODK CLOSING PRICE, JULY-AUGUST 2020 (APPROX.)"),
        Counter(2.62, 33.20, "${}", A(b, "multiplied many times"), 1690, 420, d=1.6, size=90, color=GREEN, dec=2), Text("IN DAYS", A(b, "multiplied many times") + .6, 1690, 540, PB, 40, GREY, "fade")],
    trans="cut", cam=(1.0, 1.04), header="KODK · 2020")
add(A(b, "Millions of people"), [Pic("phone", A(b, "Millions of people"), 560, 520, .9, "slide_u"), Text("TRADING KODAK", A(b, "trading it on their phones,"), 1350, 400, AB, 90, PAPER, "slam"),
        Text("on apps built on the idea\nKodak kept in a drawer", A(b, "using apps built"), 1350, 600, DM, 60, GOLD, "fade", align="center")], trans="whip", cam=(1.0, 1.05))
add(A(b, "Then the questions started."), [Card("QUESTIONS", "Who bought shares right\nbefore the announcement?\n\nWere stock options handed\nout at the right moment?", A(b, "Then the questions started."), 760, 520, 1060, 560, cps=30),
        Stamp("LOAN ON HOLD", A(b, "the loan was put on hold,"), 1500, 380, 70, RED, -10), Text("▼ STOCK FELL BACK", A(b, "the stock fell back down."), 1500, 700, AB, 56, RED, "slam")], trans="cut", cam=(1.0, 1.05))
add(A(b, "It was a perfect"), [Text("THE NAME", A(b, "The name was still powerful"), 520, 380, AB, 120, GOLD, "pop"), Text("moved billions in days", A(b, "billions of dollars"), 520, 520, PM, 44, PAPER, "type"),
        Text("≠", A(b, "But a name is not a business."), CX, 400, AB, 160, RED, "slam"), Text("A BUSINESS", A(b, "is not a business."), 1400, 380, AB, 120, PAPER, "pop"),
        Text("Kodak had the brand everybody remembered,\nand nothing the market truly needed from it.", A(b, "Kodak had the brand"), CX, 800, DM, 56, GREY, "fade", align="center")], trans="whip", cam=(1.0, 1.05))

# ================= ENDING =================
b = "end"; chapter(b, 9)
add(A(b), [Text("DID KODAK MISS THE FUTURE?", A(b, "did Kodak miss"), CX, 330, AB, 90, PAPER, "slam"), Text("NO.", A(b, "No."), CX, 560, AB, 240, RED, "slam")], trans="cut", cam=(1.0, 1.08), header="CASE #001 · KODAK · THE LESSON")
add(A(b, "Kodak invented the future,"), [Text("INVENTED IT", A(b, "Kodak invented the future,"), 360, 300, AB, 70, GREEN, "pop", anchor="lm"), Text("PATENTED IT", A(b, "patented it,"), 360, 430, AB, 70, GREEN, "pop", anchor="lm"),
        Text("STUDIED IT", A(b, "studied it,"), 360, 560, AB, 70, GREEN, "pop", anchor="lm"), Text("EVEN SOLD IT", A(b, "even sold it"), 360, 690, AB, 70, GREEN, "pop", anchor="lm")], trans="whip", cam=(1.0, 1.05))
add(A(b, "What Kodak missed"), [Text("WHAT KODAK MISSED:", A(b, "What Kodak missed"), CX, 300, PB, 50, GREY, "type"), Text("THE FUTURE WOULD NOT PAY\nLIKE THE PAST", A(b, "the future would not pay"), CX, 520, AB, 100, GOLD, "slam", align="center")],
    bg="black", trans="flash", cam=(1.0, 1.1))
add(A(b, "Every time digital showed up,"), [Pic("booth", A(b, "Every time digital showed up,"), 560, 520, 1.0, "pop"), Text("DOES THIS PROTECT\nTHE TOLL BOOTH?", A(b, "does this protect"), 1350, 380, AB, 70, PAPER, "pop", align="center"),
        Text("NO.", A(b, "the honest answer was no."), 1350, 580, AB, 140, RED, "slam"), Text("...until there was no road left.", A(b, "no road left."), 1350, 780, DM, 56, GREY, "fade")], trans="cut", cam=(1.0, 1.05))
add(A(b, "That's the trap."), [Text("THE TRAP:", A(b, "That's the trap."), CX, 300, PB, 50, GOLD, "type"), Text("NOT STUPIDITY.", A(b, "Not stupidity."), CX, 470, AB, 120, GREY, "slam"),
        Text("SUCCESS.", A(b, "Success."), CX, 680, AB, 200, RED, "slam")], bg="grid", trans="flash", cam=(1.0, 1.12))
add(A(b, "And Kodak was not"), [Text("NEXT CASE", A(b, "That story is next."), CX, 250, PB, 50, GOLD, "type"), Text("CASE #002", A(b, "There was a video rental"), CX, 400, AB, 150, PAPER, "slam"),
        Text("A video rental giant", A(b, "video rental giant"), CX, 580, DM, 70, PAPER, "fade"), Counter(0, 50, "${}M", A(b, "fifty million dollars,"), CX, 740, d=1.0, size=110, color=GREEN),
        Stamp("LAUGHED OUT OF THE ROOM", A(b, "laughed it out"), CX, 900, 56, RED, -3)], trans="whip", cam=(1.0, 1.05))
add(A(b, "This is Boardroom Autopsy."), [Text("BOARDROOM AUTOPSY", A(b, "This is Boardroom Autopsy."), CX, 440, AB, 130, PAPER, "slam"), Line([(560, 600), (800, 600), (840, 560), (880, 650), (920, 600), (1360, 600)], A(b, "This is Boardroom Autopsy."), d=1.0, color=GREEN, w=8, dot=False),
        Text("SUBSCRIBE · OPEN THE NEXT CASE", A(b, "Subscribe,"), CX, 760, PB, 50, GOLD, "type"), Stamp("CASE CLOSED", A(b, "next case.") + .8, CX, 900, 70, RED, -6)], bg="grid", trans="glitch", cam=(1.0, 1.06))

E.finalize(TL.TOTAL)
if __name__ == "__main__":
    import sys as _s
    cmd = _s.argv[1] if len(_s.argv) > 1 else "timing"
    if cmd == "timing":
        json.dump({"TOTAL": TL.TOTAL, "ORDER": ORDER, "START": TL.START, "DUR": TL.DUR, "BT": TL.BT, "WORDS": TL.WORDS, "events": E.events()}, open(HERE + "/tm_longo.json", "w"))
        print("total", round(TL.TOTAL, 1), "s", len(E.SC), "cenas | âncoras não achadas:", TL.missing, "| aproximadas:", TL.fallback)
    elif cmd == "still":
        for t in map(float, _s.argv[2:]): E.frame(t).save(f"/tmp/still_{t:.1f}.jpg", quality=88)
    elif cmd == "render":
        render(E, HERE + "/frames_longo", fps=24, procs=4)
