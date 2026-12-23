import json,re
import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BT=dict(json.load(open(R+"/roteiro/blocks.json")))
FOCO=dict(sd1=[.42,.42],sd2=[.55,.5],sd10=[.5,.35],sd11=[.42,.4],katz=[.62,.4],son=[.5,.55],bo12=[.5,.4],bo14=[.45,.4],bo6=[.62,.45],bo8=[.5,.2],bo2=[.4,.3],ms1=[.3,.75],ms3=[.55,.45],court=[.7,.75],piz=[.5,.5],wb=[.5,.5],lem=[.5,.4],toy=[.45,.35],db=[.5,.5],dev=[.5,.6],gptart=[.62,.4],vid=[.5,.5],dt=[.5,.5],aws=[.5,.4],sig=[.55,.45])
RET={"wsj","logo19","logo","jv","sd10"}
def N(v,rot,pre="",suf="",**k): return dict(modelo="numero",dados=dict(valor=v,prefixo=pre,sufixo=suf,rotulo=rot,**k))
def T(o,t): return dict(modelo="titulo",dados=dict(olho=o,titulo=t),som="impacto")
def I(t,r=None): return dict(modelo="impacto",dados=dict(texto=t,**({"rotulo":r} if r else {})))
def Q(t,f,d,lit=False): return dict(modelo="citacao",dados=dict(texto=t,fonte=f,destaque=d,**({"literal":True} if lit else {})))
def C(a,b): return dict(modelo="comparacao",dados=dict(a=a,b=b))
def L(t,*it): return dict(modelo="lista",dados=dict(titulo=t,itens=[dict(texto=x,em=e) if e else dict(texto=x) for x,e in it]))
def TM(*it): return dict(modelo="tempo",dados=dict(itens=[dict(ano=a,texto=t,em=e) if e else dict(ano=a,texto=t) for a,t,e in it]))
def BR(t,f,*it): return dict(modelo="barras",dados=dict(titulo=t,itens=[dict(rotulo=r,valor=v,cor=c,**({"em":e} if e else {})) for r,v,c,e in it],prefixo="$",sufixo="M",fonte=f))
def F(im,lg=None,**k): return dict(imgs=im.split(","),legenda=lg,**k)
def W(a,bg,**k): a=dict(a);a["fundo"]=bg;a.update(k);return a
S={}
S["h0"]=[("",F("dev",gancho="700 engineers *pretending* to be AI?")),("That was the joke",F("bo6,bo12",["Builder.ai","Web Summit, Lisbon, 2022"])),
("But according to people",I("Not *true*?","according to former engineers")),("So what really killed",F("bo14,bo6")),("This was a London",F("pad,ms3",["London","Builder.ai's home city"])),
("It had raised",W(N(450,"raised from investors","$","M",em="four hundred"),"bo9")),("and it had a digital",F("bo2,bo8")),("Then, in May 2025",W(I("May 2025: *insolvent*"),"bo12",som="impacto")),
("and a story spread",F("code,bo15")),("Natasha, people said",F("dev,blr",["Illustration","A software studio in India"])),("News sites in many",F("code,bo11")),("But former engineers",F("bo10,bo5")),
("There was code that",W(I("Code that *wrote code*","The Pragmatic Engineer, 2025"),"code")),("and there was a small",F("bo13,bo15")),("So if that story",F("bo6,bo12")),("a company that had been",W(N(1,"press reports of its value","$","B+"),"doh1")),
("The reporting points",F("blo,brk")),("A sales forecast",W(L("On the record",("$220M forecast",None),("$50M loan","A loan of fifty"),("$37M taken","about thirty-seven")),"sig")),("that the lenders took",F("sig,tlv")),
("So we're going to",L("Three things",("Documented","What has been documented"),("Alleged","what has been alleged"),("Wrong","what turned out"))),("When something comes",F("blo,wsj")),("When somebody denies",F("court,rcj"))]
S["c1"]=[("",T("Chapter 1","The promise")),("If you've ever",F("fone,bo3")),("Unless you can",F("code,fone")),("Builder.ai said it",F("bo14,bo2")),("One former employee",F("bo8,bo12")),("as easy as ordering",F("piz",["Rest of World, 2025","\"As easy as ordering a pizza\""])),
("You described what",F("bo15,bo9")),("Natasha, the assistant",F("bo14,bo10")),("The idea underneath",F("leg")),("Many apps share",L("Shared pieces",("Login","like a login"),("Payments","a payment page"),("Chat","a chat window"))),("So instead of writing",F("leg,code")),
("Back in 2018",F("logo19,leg")),("It broke a project",F("leg")),("and then programmers",F("dev,code",["Illustration","A software studio in India"])),("According to former",C(dict(rotulo="Natasha",valor="80%",nota="first part of a project",em="first eighty"),dict(rotulo="Engineers",valor="20%",nota="finish it",em="and human engineers"))),
("Look carefully",F("bo5,bo10")),("The humans are",F("bo13,bo7")),("But the name on",F("bo12,logo")),("and the face of",F("bo14,bo2")),("For a customer",F("fone,bo3")),("For the business",F("pad,bo6")),("Software can be",F("srv2,srv1")),("An hour of",F("dev,code")),
("So a company where",C(dict(rotulo="Mostly machines",valor="Low cost",nota="per extra customer"),dict(rotulo="Mostly people",valor="High cost",nota="per extra customer",em="and a company where people"))),("have very different",F("bo9,bo11")),("That is the first",F("bo6,bo12")),("How much of",I("How much was a *machine?*")),("People started asking",F("wsj,code")),("The second question",F("blo,brk"))]
S["c2"]=[("",T("Chapter 2","The chief wizard")),("Sachin Dev Duggal",F("sd1",["Sachin Dev Duggal","Web Summit, Lisbon, 2021"])),("and he called himself",W(I("Chief *Wizard*","title used in press releases"),"sd1")),("That's the title",F("sd2")),("Most of what's",F("sd11,sd1",["2011","As CEO of Nivio"])),("They say he was",F("sd10")),
("They say that at",F("db",["Frankfurt","Deutsche Bank headquarters"])),("And they say he",F("imp",["London","Imperial College"])),("Nivio's idea",F("srv1,srv2")),("The World Economic",F("dav",["Davos","World Economic Forum"])),("After that came",TM(("2004","Nivio",None),("Later","Shoto, photo sharing","called Shoto"),("2018","Engineer.ai","And then came"))),
("He built it with",F("sd11,sd2")),("and in June 2018",F("logo19")),("That November",W(N(29.5,"November 2018","$","M",casas=1,em="twenty-nine and"),"sd2")),("One of the investors",F("son",["Masayoshi Son","Founder of SoftBank"])),("Business Insider reported",F("mesa,logo19")),("Coverage of the round",L("Customers named in 2018",("BBC","the BBC"),("Virgin","Virgin and"),("SF Giants","the San Francisco"))),
("The company also",W(N(24,"gross revenue claimed, 2018","$","M+",em="twenty-four"),"bo9")),("Keep that word",I("*Revenue*","what a company says it sold")),("It's the total",F("inv")),("It isn't profit",L("Revenue is not",("Profit",None),("Cash in the bank","it isn't cash"))),("It's a number",F("inv,sig")),("In 2018, though",F("bo6")),("They were about",F("bo14,bo12"))]
S["c3"]=[("",T("Chapter 3","The first warning")),("Robert Holdheim had",F("logo19,sig")),("In February 2019",W(I("February 2019: *a lawsuit*","Los Angeles"),"sig")),("He said he'd been",F("sig,rcj")),("He claimed that Duggal",F("sd1,sd2")),("a product was eighty",W(N(80,"finished, he says investors were told","","%",em="eighty percent"),"code")),("when the work had",F("code")),("And he described",Q("Smoke and mirrors","Robert Holdheim's lawsuit, 2019","mirrors",True)),
("The company denied",W(I("The company *denied it*"),"bo12")),("It said that it",F("bo14,bo6")),("The case was later",F("court,rcj")),("The second warning",F("wsj",["August 2019","The Wall Street Journal"])),("In August 2019",F("wsj")),("Engineer.ai was one",F("logo19")),("The Journal said",F("inv,sig")),("including current",F("dev",["Illustration","A software studio in India"])),
("It reported that",W(Q("Human engineers did most of the coding work, not AI.","Wall Street Journal, 2019 (summary)","Human engineers"),"code")),("and that human engineers",F("blr,dev",["Bangalore","Indian tech hub (illustration)"])),("Duggal rejected",F("sd1")),("He said that the company",F("sd2,sd1")),("The term they had",Q("Human-assisted AI","The company's own term, 2019","Human-assisted",True)),("And the company said",F("bo12,sig")),
("So by the summer",TM(("Feb 2019","A lawsuit","A former executive"),("Aug 2019","A newspaper report","And one of"))),("in the United States",F("wsj")),("Then the company",TM(("Before","Engineer.ai",None),("After","Builder.ai","to Builder.ai"))),("and it kept",F("bo12,bo6")),("We don't know",F("pad,doh1")),("What we do know",F("sig,inv")),("And they kept",F("doh1"))]
S["c4"]=[("",T("Chapter 4","The money")),("Builder.ai announced a round",W(N(100,"March 2022","$","M",em="one hundred"),"bo6")),("It was led by",F("bo9,bo14")),("The International Finance",F("wb,wb2",["Washington, DC","World Bank Group"])),("So did WndrCo",F("katz",["Jeffrey Katzenberg","Collision conference, 2022"])),("That brought the total",W(N(195,"raised so far","$","M",em="one hundred and ninety"),"wb")),
("Eight months later",F("gpt",["November 2022","ChatGPT is released"])),("and suddenly",F("gptart",["Tel Aviv, 2023","ChatGPT street art"])),("In May 2023",F("ms1",["May 2023","Microsoft, Redmond"])),("and it bought",F("ms3")),("The amount was",W(I("Amount: *not disclosed*"),"ms2")),("The plan was",F("ms2,ms1")),("so that customers",F("fone,bo2")),
("In the announcement",W(Q("An entirely new category that empowers everyone to be a developer.","Microsoft announcement, May 2023 (summary)","everyone"),"ms3")),("one that empowers",F("ms3,ms2")),("Thirteen days later",F("doh1",["Doha, Qatar","Home of the sovereign fund"])),("It was more than",W(N(250,"May 2023","$","M+",em="two hundred"),"doh1")),("and it was led",F("doh2")),("The total was now",W(BR("Total raised","Company announcements",("2018",29.5,"green",None),("2022",195,"gold",None),("2023",450,"red","four hundred and fifty")),"doh2")),
("The company didn't",F("bo12")),("Press reports have",C(dict(rotulo="Low estimate",valor="$1B",nota="press reports",em="between one"),dict(rotulo="High estimate",valor="$1.5B",nota="press reports",em="one and a half"))),("In November 2023",F("ey",["November 2023","EY UK award"])),("In January 2024",F("dav",["January 2024","Davos (file photo, 2007)"])),
("So look at that",L("The names",("Microsoft","Microsoft, Qatar"),("Qatar",None),("World Bank Group","the World Bank"),("SoftBank","SoftBank and"),("EY",None))),("If you were a",F("fone,bo3")),("And according to later",F("blo,brk")),("the company's own figure",W(N(180,"reported 2023 sales","$","M",em="one hundred and eighty"),"inv")),("Compare that with",W(BR("Claimed sales","Company claims, press reports",("2018",24,"green",None),("2023",180,"gold",None)),"inv")),("On paper",F("inv,bo6")),("That figure of",W(I("$180 million *would not hold*"),"sig",som="impacto"))]
S["c5"]=[("",T("Chapter 5","Inside Natasha")),("What did Natasha",F("bo14,bo10")),("There are two",C(dict(rotulo="Account 1",valor="Staff",nota="Rest of World, 2025"),dict(rotulo="Account 2",valor="Engineers",nota="The Pragmatic Engineer, 2025"))),("The first comes",F("code,bo13")),("They said that",Q("AI was used for relatively basic tasks.","Former employees, Rest of World (summary)","basic tasks")),("The vast majority",F("dev,blr",["Illustration","A software studio in India"])),("They also described",F("fone")),
("Projects took longer",L("What customers met",("Long projects",None),("Clients left","Some potential customers"))),("when they heard",F("bo12")),("Others canceled",L("What customers did",("Canceled",None),("Refused to pay","or refused"))),("because of delays",F("inv,code")),("And a former finance",F("inv,sig")),("Here is why",F("bo6")),("Let's use a",I("A *made-up* example","our own numbers")),("Say an app",N(20,"price of our example app","$",",000",em="twenty thousand")),
("If software does",C(dict(rotulo="For people",valor="$5,000",nota="our example",em="maybe five"),dict(rotulo="Left over",valor="$15,000",nota="our example",em="and fifteen"))),("is left for everything",F("srv2")),("Now say that",F("dev,code",["Illustration","A software studio in India"])),("Those same twenty",C(dict(rotulo="For people",valor="$20,000",nota="our example"),dict(rotulo="Left over",valor="$0",nota="our example",em="could be gone"))),("Again, those are",I("*Not* Builder.ai's numbers")),("They only show",F("inv,code")),
("The second account",F("code,bo5")),("For now, notice",F("bo15,bo14")),("Neither one says",L("Both accounts agree",("There was technology",None),("It didn't do it all","And neither one"))),("The company was also",F("bo6",["Lisbon, November 2022","Web Summit"])),("one of the biggest",F("bo11,bo4")),("Many of the photos",F("bo9,bo7")),("On one wall",F("bo8,bo2")),("On another wall",F("bo6")),("Behind that booth",F("bo14,bo12")),("There were salaries",L("Normal bills",("Salaries",None),("Contractors","contractors and"),("Cloud computing","cloud computing"))),("And a business like",F("srv1,inv")),("Customers who pay",F("fone,sig"))]
S["c6"]=[("",T("Chapter 6","The mirror")),("In May 2025, Bloomberg",F("blo",["New York","Bloomberg headquarters"])),("VerSe owns",F("fone")),("Citing documents",F("inv,blo")),("the two companies routinely",Q("Routinely billed one another for roughly the same amounts.","Bloomberg, May 2025 (summary)","the same amounts")),("In some cases, according",F("inv,sig")),("Other outlets that",W(N(60,"billed, according to reports","$","M",em="sixty million"),"inv")),("There's a name",I("*Round-tripping*","when it's done on purpose")),
("Imagine that you",F("lem",["An example","Two lemonade stands"])),("You buy a hundred",W(N(100,"you to your neighbor","$",em="hundred"),"lem")),("Your neighbor buys",W(N(100,"your neighbor to you","$",em="hundred"),"lem")),("At the end of the day",F("lem")),("But on paper",W(C(dict(rotulo="In your pocket",valor="$0",nota="nothing new"),dict(rotulo="On paper",valor="$100",nota="in sales, each",em="has sold")),"lem")),("That's the accusation",F("blo,inv")),("VerSe denies it",W(I("VerSe *denies it*"),"code",som="impacto")),("Its co-founder",Q("Absolutely baseless and false.","Umang Bedi, co-founder of VerSe","baseless",True)),
("He said that VerSe",W(N(80,"VerSe says it bought in services","$","M",em="eighty million"),"mesa")),("and that Builder.ai",C(dict(rotulo="VerSe paid",valor="$80M",nota="for services, it says"),dict(rotulo="Builder.ai paid",valor="$53M",nota="for advertising, it says",em="fifty-three"))),("dollars for advertising",F("inv")),("He said that he",F("inv,sig")),("We haven't found",F("rcj,court")),("there's a serious report",L("Where it stands",("A report",None),("A denial","and there's a clear"))),("But VerSe was not",F("bo12,inv")),("The company's sales were",F("sig,inv")),("particularly in the Middle",F("dub",["Dubai","Illustration: Middle East"])),
("Some of the reported",L("What press reports described",("Sales never collected",None),("Unknown end customers","In some cases, the reports"))),("it was impossible",F("dub,inv")),("That's the difference",F("bo14,inv")),("You can argue",F("gptart,code")),("A sale is easier",F("inv")),("There should be a customer",L("Testing a sale",("A customer",None),("A product","there should be a product"),("A payment","and at some point")))]
S["c7"]=[("",T("Chapter 7","The loan")),("It's a lender",F("sig")),("An investor buys",C(dict(rotulo="Investor",valor="Owner",nota="can lose it all"),dict(rotulo="Secured lender",valor="Contract",nota="can take money back",em="A secured lender"))),("It lends money",F("sig")),("In October 2024",W(N(50,"loan, October 2024","$","M",em="fifty million"),"sig")),("The group was led",F("tlv",["Israel","Home of Viola Credit"])),("According to Bloomberg, the lenders",F("blo")),("It said that sales",W(N(220,"sales forecast for 2024","$","M",em="two hundred"),"inv",som="impacto")),("Think about the calendar",F("inv")),("In October, three",N(75,"of 2024 was already over","","%",em="three quarters")),
("Then came the changes",F("bo12")),("On February twenty-seventh",F("sd1",["February 27, 2025","Duggal resigns as CEO"])),("He kept his seat",L("What he kept",("Board seat",None),("\"Chief wizard\"","and he kept the title"))),("The new chief",F("jv")),("a firm from Singapore",F("sin",["Singapore","Home of Jungle Ventures"])),("By March",W(N(270,"people let go by March 2025","~",em="two hundred"),"bo9")),("On the last day",F("blo",["March 31, 2025","Bloomberg reports an audit"])),("to examine whether",F("inv,sig")),("And then the numbers",I("The numbers *changed*")),
("According to Bloomberg, actual",W(BR("2024 sales","Bloomberg, May 2025",("Forecast",220,"green",None),("Actual",50,"red","about fifty")),"inv",som="impacto")),("The Financial Times reported a",F("brk",["London","Financial Times headquarters"])),("Either way",W(I("About *a quarter* of the forecast"),"inv")),("The Financial Times also",F("brk")),("It went from",W(BR("2023 sales","Financial Times report",("Before",180,"green",None),("After",45,"red","forty-five")),"inv")),("That's three out",W(N(75,"of 2023 sales gone from the books","","%",cor="red"),"inv")),
("It's important to",F("court,sig")),("It shows that",F("inv,sig")),("It doesn't show",I("Not proof that *anybody lied*")),("Forecasts can be",F("inv")),("Duggal's lawyers",F("rcj,court")),("They say that neither",W(Q("Neither he nor Builder.ai misrepresented its financial data.","Duggal's lawyers (summary)","Neither"),"rcj")),("But the loan",F("sig"))]
S["c8"]=[("",T("Chapter 8","Five million dollars")),("they declared that",W(I("Loan in *default*"),"sig",som="impacto")),("And then they",F("sig,tlv")),("According to Bloomberg, about",W(N(37,"taken from the accounts","$","M",cor="red",em="thirty-seven"),"sig")),("Ratia talked about",F("blo")),("He said that the company",W(BR("The cash","Ratia, to Bloomberg",("Taken",37,"red",None),("Left",5,"gold","about five")),"bo12")),("and that even",F("bo12")),("A memo to investors",Q("Unexpected and irreversible action","Memo to investors, via Sifted, May 2025","irreversible",True)),("From the lenders' side",F("sig")),("From the company's side",F("bo12,bo6")),
("On May twentieth",W(I("May 20, *2025*","The money had run out"),"bo14",som="impacto")),("The same day",F("bo6,bo12")),("It had been working",L("Where it worked",("United Kingdom",None),("United States","the United States"),("India","India, Singapore"),("Singapore",None),("UAE","the United Arab"))),("Ratia said that he",F("bo14,bo9")),("because the company",F("bo12")),("Reports put the",W(N(1000,"jobs, according to reports","~",em="close to"),"bo9")),("In Britain",F("rcj",["London","Royal Courts of Justice"])),("about two hundred former",W(N(200,"UK staff without redundancy pay","~"),"pad")),("who still couldn't",F("pad")),("That's the money",F("inv")),("The reason was",F("sig,inv")),("The company had filed",F("wil,rcj")),("and without a case",F("rcj,sig")),
("Then there were",F("inv")),("Several outlets",F("aws",["Oregon","Amazon data centers"])),("for cloud computing, to",L("Reported cloud bills",("Amazon",None),("Microsoft","and to Microsoft"))),("So Microsoft, which",F("ms3,ms1")),("In June, the American",F("wil",["Wilmington, Delaware","Where US filings are made"])),("Under Chapter 11",C(dict(rotulo="Chapter 11",valor="Survive",nota="reorganize the company"),dict(rotulo="Chapter 7",valor="Sell it all",nota="pay the creditors",em="Under Chapter 7"))),("sells what's left",F("bo14,bo12")),("The filing listed",W(C(dict(rotulo="Assets",valor="$10M",nota="at most, per the filing"),dict(rotulo="Debts",valor="$100M",nota="at most, per the filing",em="and up to")),"wil")),("This was a company",W(N(450,"raised from investors","$","M",em="four hundred"),"bo6"))]
S["c9"]=[("",T("Chapter 9","The seven hundred")),("At the end of May",F("dev,code",["Illustration","A software studio in India"])),("It was short",L("The joke was",("Short",None),("Funny","it was funny"),("Easy to share","and it was easy"))),("News sites around",F("fone,code")),("But Gergely Orosz",F("code")),("He had repeated",F("fone")),("Then he spoke",F("bo10,code")),("The title was",Q("Builder.ai did not fake AI with 700 engineers","The Pragmatic Engineer, June 2025","did not",True)),("According to those",W(I("A real *code generator*"),"code",som="impacto")),("It worked on top",F("srv2,gpt")),
("The team that built",W(N(15,"people on the team, most in the UK","~",em="about fifteen"),"code")),("and most of them",F("pad",["London","Illustration"])),("So where does",W(N(700,"where did it come from?"),"dev")),("He didn't find",F("bo15,bo14")),("What he described",F("blr,dev",["Bangalore","Indian tech hub (illustration)"])),("Depending on the",C(dict(rotulo="At times",valor="500",nota="outside engineers"),dict(rotulo="At times",valor="1,000",nota="outside engineers",em="a thousand"))),("That may be",F("blr")),("They weren't pretending",F("dev")),
("Now, there are",F("court")),("In January 2025",F("dt",["January 2025","The Presto case (illustration)"])),("which sold a voice",F("dt")),("The agency said",W(Q("The vast majority of orders required human help.","SEC order, January 2025 (summary)","human help"),"dt")),("taken with Presto's",F("dt")),("Presto didn't",W(I("*No* admission, no denial"),"dt")),("And in April 2025",F("court",["New York","Federal courthouse"])),("They claim that",W(N(0,"real automation, prosecutors claim","","%",de=100,em="effectively zero"),"fone")),("and that contract",F("fone,code")),("When we checked",W(I("Presumed *innocent*","Trial pending when we checked"),"court")),
("So the idea",F("code,dev")),("They describe a",L("A mixture",("Some technology","Some real"),("Many people","many real"),("\"AI\" in the name","and a name"))),("That criticism had",F("wsj")),("and the company kept",N(6,"years, almost, after the first report","~",em="almost six")),("What came right",F("bo6")),("It was a change",W(I("A change in *the numbers*"),"inv"))]
S["c10"]=[("",T("Chapter 10","Who is still asking")),("Before the company",F("court",["Manhattan","Federal prosecutors ask for records"])),("According to Bloomberg",L("What they asked for",("Accounting policies","its accounting"),("Customer list","a list of"))),("The company's general",F("inv,sig")),("In October 2025",F("brk,court")),("had been called",F("court")),("The subpoena mentioned",L("The subpoena",("Wire fraud","wire fraud"),("Securities fraud","securities fraud"))),("and it asked",F("inv,sig")),("A person familiar",W(I("*Not* a suspect or target","a source told Bloomberg"),"blo")),("A subpoena is",C(dict(rotulo="Subpoena",valor="Asks",nota="for information"),dict(rotulo="Charge",valor="Accuses",nota="of a crime",em="It isn't a charge"))),
("We looked for",F("court")),("and as of December",W(I("US charges: *none found*","as of December 2026"),"court",som="impacto")),("We also haven't",F("court,sig")),("There's a separate",F("vid",["India","A Videocon radio"])),("the Enforcement Directorate",F("vid,sig")),("It's part of",F("vid")),("The agency alleges",W(Q("A key beneficiary","Enforcement Directorate, April 2026: an allegation","beneficiary"),"vid")),("and the case involves",F("sd11",["Nivio","The earlier startup"])),("That is an accusation",W(I("An accusation, *not proven*"),"sig")),("and it isn't about",F("bo12")),
("In Britain, the local",F("rcj",["September 2025","UK company put into liquidation"])),("So the legal part",F("rcj,court")),("and what we've told",F("bo6")),("is what was public",F("bo14"))]
S["end"]=[("",T("The verdict","What really killed Builder.ai?")),("Let's go through",F("bo12,inv")),("The robot. The",W(I("Suspect 1: *the robot*"),"bo14",som="impacto")),("and former employees",F("dev,code",["Illustration","A software studio in India"])),("Both of those",F("bo10,bo14")),("The company lived",F("wsj,bo6")),("The seven hundred engineers",W(I("Suspect 2: *the 700*"),"dev",som="impacto")),("who checked that",F("code,bo5")),("The lenders. They",W(I("Suspect 3: *the lenders*"),"sig",som="impacto")),("and the company announced",F("bo12")),("But they acted",F("sig")),("And the loan was",F("inv,sig")),
("That's why our",W(I("Our verdict: *the gap*"),"inv",som="impacto")),("It's the distance",W(BR("2024 sales","Bloomberg, May 2025",("Forecast",220,"green",None),("Actual",50,"red","about fifty")),"inv")),("Why that gap",F("court,sig")),("and it's the part",F("court")),("But the order",F("bo6")),("First the numbers",TM(("1","Numbers change",None),("2","Default","then came"),("3","Money leaves","then the money"),("4","Company closes","and then the"))),("For years, the public",F("bo14,gptart")),("Is it real",I("Is it *real?*")),("In the end",F("bo12,inv")),("How much did",W(I("How much did you *really sell?*"),"inv",som="impacto")),("And you don't need",F("inv,bo13")),
("Next Saturday",F("toy",["Next Saturday","Case #009"])),("When Toys R Us",F("toy2,toy")),("But the company was also",W(N(5,"of debt, around the 2017 filing","$","B",em="five billion"),"toy2")),("and a big part",F("toy2")),("That's case number",F("toy")),("Subscribe",F("toy2"))]
CAM=["aproxima","direita","sobe","esquerda","afasta"];QU=["geral","medio","close"]
TR=["corte","corte","corte","dissolver","corte","corte","deslizar","corte","corte","zoom"]
err=[]
def uniq(b,ws,i):
    t=BT[b]
    for n in range(3,14):
        p=" ".join(ws[i:i+n])
        if t.count(p)==1: return p
    raise SystemExit(("dup",b,p))
ALT=dict(inv=["inv","calc","mesa","moeda"],sig=["sig","mao","cofre","casa"],court=["court","court","wil"],dev=["dev","tecl"],code=["code","leg","tecl"],pad=["pad","city"],blo=["blo","blo","mesa"],bo12=["bo12","bo14","bo6"],bo6=["bo6","bo12"],bo14=["bo14","bo6"],fone=["fone","fone","tecl"],bo3=["fone","bo3"])
alt={}
def sec(b,a,z): ws=BT[b].split();return len(" ".join(ws[a:z]))/len(BT[b])*len(ws)/2.8
def esc(im):
    if im not in ALT: return im
    alt[im]=alt.get(im,-1)+1;return ALT[im][alt[im]%len(ALT[im])]
def ems(o):
    if isinstance(o,dict): return ([o["em"]] if o.get("em") else [])+[e for v in o.values() for e in ems(v)]
    return [e for v in o for e in ems(v)] if isinstance(o,list) else []
for b in BT:
    t=BT[b];novo=[];X=S[b];at=[0 if ph=="" else (len(t[:t.index(ph)].split()) if t.count(ph)==1 else None) for ph,_ in X]
    for q,(ph,sp) in enumerate(X):
        a=at[q];z=at[q+1] if q+1<len(X) else len(t.split())
        if "modelo" not in sp or a is None or z is None or sec(b,a,z)<=5.7: novo.append((ph,sp));continue
        ws=t.split();rv=[]
        for e in ems(sp["dados"]):
            i=t.find(e,len(" ".join(ws[:a])));rv.append(len(t[:i].split()))
        rv_=rv;last=max(rv+[a]);first=min(rv+[z]);fim=max(last+4,a+8)
        rest=F(",".join(dict.fromkeys(i for i in [sp.get("fundo")]+["inv","sig"] if i)))
        if rv and sec(b,a,fim)<=5.7 and z-fim>=3:
            c=min((abs(x-min(fim+3,a+14)),x) for x in range(fim,min(a+18,z-3)+1) if sec(b,a,x)<=5.8 and (ws[x-1][-1] in ".,?!" or x==fim))[1]
            novo+=[(ph,sp),(uniq(b,ws,c),rest)]
        else:
            x=min(x for x in range(a+3,z) if sec(b,x,z)<=5.8)
            if first<x: err.append((b,ph,"nao dividiu",z-a,[r-a for r in rv]));novo.append((ph,sp));continue
            novo+=[(ph,rest),(uniq(b,ws,x),sp)]
    S[b]=novo
kc=0
out=[];kc=kq=kt=0;uso={}
for b in BT:
    t=BT[b];ws=t.split();pos=[]
    for ph,sp in S[b]:
        if ph=="": pos.append(0);continue
        if t.count(ph)!=1: err.append((b,ph,t.count(ph)));pos.append(None);continue
        pos.append(len(t[:t.index(ph)].split()))
    if None in pos: continue
    for q,(ph,sp) in enumerate(S[b]):
        a=pos[q];z=pos[q+1] if q+1<len(pos) else len(ws)
        if z<=a: err.append((b,ph,"ordem"));continue
        em="inicio" if not out else None if a==0 else (ph or uniq(b,ws,a))
        if "modelo" in sp:
            c=dict(tipo="anima",modelo=sp["modelo"],dados=json.loads(json.dumps(sp["dados"])));c.update({k:v for k,v in sp.items() if k in("fundo","som")})
            c["transicao"]="cortina" if sp["modelo"]=="titulo" else ["zoom","deslizar","corte","corte","flash"][kt%5];kt+=1
            if em: c["em"]=em
            c["bloco"]=b;out.append(c)
            if sec(b,a,z)>6: err.append((b,ph,f"anima longa {z-a} palavras"))
            continue
        n=z-a;k=max(1,round(sec(b,a,z)/2.9),int(sec(b,a,z)/3.9)+1);cuts=[a]
        for j in range(1,k):
            alvo=a+round(n*j/k);best=alvo
            for d in (0,-1,1,-2,2):
                if 3<=alvo+d-cuts[-1] and z-(alvo+d)>=3 and ws[alvo+d-1][-1] in ".,?!" and sec(b,cuts[-1],alvo+d)<=4.2 and sec(b,alvo+d,a+round(n*(j+1)/k))<=4.2: best=alvo+d;break
            cuts.append(best)
        for j,x in enumerate(cuts):
            im=sp["imgs"][j%len(sp["imgs"])]
            im=im if (j==0 and sp.get("gancho")) or (j==0 and sp.get("legenda")) else esc(im);u=uso.get(im,0);uso[im]=u+1
            c=dict(tipo="retrato" if im in RET else "foto",imagem=im,bloco=b)
            e=em if j==0 else uniq(b,ws,x)
            if e: c["em"]=e
            if c["tipo"]=="foto":
                c.update(quadro=QU[u%3],camera=CAM[kc%5],transicao=TR[kc%10],cor=True)
                if im in FOCO: c["foco"]=FOCO[im]
            else: c["transicao"]="corte" if u%2 else "dissolver"
            kc+=1
            if j==0 and sp.get("legenda") and not sp.get("gancho"): c["legenda"]=sp["legenda"]
            if sp.get("gancho"): c["gancho"]=sp["gancho"]
            out.append(c)
for e in err: print(e)
sb=dict(titulo="What Really Killed Builder.ai?",tipo="longo",quadro="Longo semanal",trilha=["investigations","covert-affair","immersed","rising-tide-faster"],viradas=[dict(bloco="c3",em="Duggal rejected"),dict(bloco="c6",em="VerSe denies it"),dict(bloco="c7",em="And then the numbers"),dict(bloco="c8",em="On May twentieth"),dict(bloco="end",em="That's why our")],pausas={b:.35 for b in list(BT)[1:]},fecho=1.2,cenas=out)
json.dump(sb,open(R+"/storyboard/storyboard.json","w"),indent=1,ensure_ascii=False)
print(len(out),"cenas",sorted(uso.items(),key=lambda x:-x[1])[:12])
