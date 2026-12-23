# Shorts de 25/12/2026 sobre o Case #001 Kodak (estilo novo, motor/doc.py): s1 Who Killed It?, s2 What Would You Do?, s3 Then vs Now
# uso: python3 shorts.py s1 check|still t..|render|mix faixas..|tm|credits
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + "/../../../motor")
from doc import *
NAME = sys.argv.pop(1)
BL = json.load(open(HERE + "/blocks.json"))
TL = Timeline(BL, HERE + "/audio", [NAME], start=0.6, tail=2.5)
def A(txt, nth=1, off=0.0): return TL.A(NAME, txt, nth, off)
D = Doc(HERE, TL, NAME, vertical=True)
P = lambda z0=1.0, z1=1.14, px=0, py=0, c=(.5, .5): dict(z=(z0, z1), pan=(px, py), c=c)
if NAME == "s1":
    D.shots = [
     (0, "photo", "towernight", P(1.0, 1.15, 0, -.4), None),
     (A("filed for bankruptcy"), "card", card_number("JAN 2012", "Kodak files for bankruptcy"), dict(boom=True), None),
     (A("So who killed it?"), "photo", "tower25", P(1.0, 1.15, 0, .3), ("Rochester, New York", "Kodak's headquarters")),
     (A("Suspect number one"), "title", ("SUSPECT #1", "The digital camera"), None, None),
     (A("But here is the twist"), "photo", "sasson", P(1.0, 1.12), None),
     (A("In 1975"), "photo", "sasson", P(1.0, 1.12, 0, -.3), ("1975", "Steve Sasson's prototype, as drawn")),
     (A("engineer named"), "card", card_number("1975", "the first digital camera"), None, None),
     (A("Steve Sasson"), "photo", "sasson", P(1.4, 1.5, -.3, 0, (.4, .55)), None),
     (A("It weighed"), "card", card_number("8 lb", "the first digital camera"), None, None),
     (A("took twenty-three"), "card", card_number("23 s", "to save one photo"), None, None),
     (A("recorded it onto"), "photo", "sasson", P(1.4, 1.5, .3, 0, (.6, .6)), None),
     (A("Suspect number two"), "title", ("SUSPECT #2", "The smartphone"), None, None),
     (A("By the late 2000s"), "photo", "iphone07", P(1.0, 1.15, .3, 0), ("2007", "the first iPhone goes on show")),
     (A("nobody needed to print"), "photo", "iphones", P(1.0, 1.12, -.3, 0), None),
     (A("Guilty?"), "photo", "iphones", P(1.6, 1.75, 0, 0, (.3, .5)), None),
     (A("but Kodak was already"), "photo", "tower", P(1.6, 1.75, 0, .3, (.5, .35)), None),
     (A("Suspect number three"), "title", ("SUSPECT #3", "Kodak's own success"), None, None),
     (A("In the mid-seventies"), "card", card_number("90%", "of US film sales, mid-1970s"), None, None),
     (A("Every roll meant"), "photo", "films", P(1.0, 1.15, .3, 0), None),
     (A("and the margins"), "photo", "portra", P(1.2, 1.35, -.3, 0), None),
     (A("In 1981"), "card", card_quote("Digital will replace film. Kodak has about ten years to prepare.", "Kodak internal report, 1981 (summary)", quotes=False), None, None),
     (A("and that Kodak had"), "card", card_number("10 years", "to get ready"), None, None),
     (A("The company used"), "photo", "tower", P(1.0, 1.14, 0, -.4), None),
     (A("The verdict?"), "photo", "towertop", P(1.0, 1.15, 0, .3), None),
     (A("But the weapon"), "photo", "films", P(1.8, 1.95, 0, 0, (.4, .5)), None),
     (A("nobody inside"), "photo", "portra", P(1.6, 1.75, .3, 0, (.4, .5)), None),
     (A("The full case"), "photo", "towernight", P(1.15, 1.0), None),
    ]
elif NAME == "s2":
    D.shots = [
     (0, "photo", "tower", P(1.0, 1.15, 0, -.4), ("1981", "Rochester, New York")),
     (A("You sell most"), "photo", "films", P(1.0, 1.14, .3, 0), None),
     (A("and every photo"), "photo", "instamatic", P(1.0, 1.15, -.3, 0), None),
     (A("once for the roll"), "photo", "portra", P(1.0, 1.15, -.3, 0), None),
     (A("and again for the prints"), "photo", "pocket73", P(1.0, 1.12, 0, -.2), None),
     (A("Then a report"), "photo", "towertop", P(1.0, 1.15, 0, .3), None),
     (A("Your own market"), "title", ("THE 1981 REPORT", "Vince Barabba"), None, None),
     (A("His conclusion"), "card", card_quote("Digital will replace film. You have about ten years to prepare.", "Kodak market research, 1981 (summary)", quotes=False), None, None),
     (A("but you have about"), "card", card_number("10 years", "to prepare"), None, None),
     (A("Option one"), "title", ("OPTION 1", "All in on digital"), None, None),
     (A("Option two"), "title", ("OPTION 2", "Keep milking film"), None, None),
     (A("use digital only"), "photo", "films", P(1.6, 1.75, 0, 0, (.5, .5)), None),
     (A("Before you answer"), "photo", "sasson", P(1.0, 1.12), ("1975", "Kodak's first digital camera")),
     (A("Your engineers built"), "photo", "sasson", P(1.4, 1.5, .3, 0, (.4, .6)), None),
     (A("so you already own"), "photo", "sasson", P(1.7, 1.85, 0, 0, (.5, .45)), None),
     (A("So, what would you do?"), "card", card_number("?", "what would you do?"), dict(boom=True), None),
     (A("Here's what really"), "photo", "towertop", P(1.0, 1.15, 0, .3), None),
     (A("It spent heavily"), "photo", "tower25", P(1.15, 1.0), None),
     (A("In 1996"), "photo", "advantix", P(1.0, 1.15, .3, 0), ("1996", "Advantix: film with digital features")),
     (A("a film system"), "photo", "aps", P(1.0, 1.15, -.3, 0), None),
     (A("at a cost"), "card", card_number("$500M", "spent on Advantix"), None, None),
     (A("Digital cameras took off"), "photo", "easyshare", P(1.0, 1.15, -.3, 0), None),
     (A("By 2005"), "card", card_number("#1", "US digital camera seller, 2005"), None, None),
     (A("but the profits"), "photo", "easyshare", P(1.7, 1.85, 0, 0, (.45, .4)), None),
     (A("In 2012"), "card", card_number("2012", "bankruptcy"), dict(boom=True), None),
     (A("The full case"), "photo", "towernight", P(1.15, 1.0), None),
    ]
else:
    D.shots = [
     (0, "title", ("KODAK", "Then vs Now"), None, None),
     (A("Then, in 1988"), "photo", "eastman", P(1.0, 1.12, 0, -.3), ("George Eastman", "Kodak's founder")),
     (A("Kodak employs"), "card", card_number("145,000", "employees in 1988"), None, None),
     (A("In the mid-seventies"), "photo", "instamatic", P(1.0, 1.15, .3, 0), None),
     (A("ninety percent"), "card", card_number("90%", "of US film sales"), None, None),
     (A("and eighty-five percent"), "card", card_number("85%", "of US camera sales"), None, None),
     (A("In 1997"), "card", card_number("$30B", "market value, 1997"), None, None),
     (A("was worth"), "photo", "tower", P(1.0, 1.14, 0, -.3), None),
     (A("Its yellow boxes"), "photo", "films", P(1.0, 1.15, .3, 0), None),
     (A("and a Kodak moment"), "photo", "pocket73", P(1.0, 1.12, 0, -.2), ("July 1973", "a Kodak moment")),
     (A("Now, the story"), "title", ("NOW", "A much smaller Kodak"), None, None),
     (A("In January 2012"), "photo", "tower", P(1.15, 1.0), ("January 2012", "Chapter 11")),
     (A("It sold about"), "card", card_number("$525M", "for about 1,100 patents"), None, None),
     (A("and came out"), "photo", "tower25", P(1.0, 1.14, 0, .3), ("2013", "out of bankruptcy")),
     (A("as a much smaller"), "photo", "tower25", P(1.6, 1.75, 0, 0, (.5, .3)), None),
     (A("In 2020"), "card", card_number("$765M", "government loan, 2020"), None, None),
     (A("made the stock"), "photo", "towertop", P(1.0, 1.15, 0, .3), None),
     (A("until the loan"), "photo", "tower", P(1.6, 1.75, 0, .3, (.5, .35)), None),
     (A("In 2025"), "card", card_number("2025", "\"substantial doubt\""), dict(boom=True), None),
     (A("warned investors"), "photo", "towernight", P(1.6, 1.75, 0, 0, (.5, .4)), None),
     (A("with about five hundred"), "card", card_number("$500M", "debt coming due"), None, None),
     (A("Then it pulled"), "card", card_number("$1B+", "taken from an overfunded pension"), None, None),
     (A("and cut its loan"), "card", card_number("$200M", "loan left after the payoff"), None, None),
     (A("Kodak is still alive"), "photo", "portra", P(1.0, 1.15, -.3, 0), None),
     (A("It still makes film"), "photo", "films", P(1.6, 1.75, 0, 0, (.5, .5)), None),
     (A("It just doesn't"), "photo", "towernight", P(1.15, 1.0), None),
     (A("The full case"), "photo", "tower25", P(1.1, 1.0), None),
    ]
D.main()
