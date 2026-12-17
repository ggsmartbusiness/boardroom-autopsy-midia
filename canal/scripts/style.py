import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/home/user/n2/fonts/'
INK=(16,19,26); PAPER=(242,237,228); GREEN=(31,157,107); RED=(224,65,47); GOLD=(217,164,65); GREY=(120,126,138)
def f(n,s): return ImageFont.truetype(F+n,s)
AB='ArchivoBlack-Regular.ttf'; DM='DMSerifDisplay-Regular.ttf'; PM='IBMPlexMono-Medium.ttf'; PB='IBMPlexMono-Bold.ttf'
random.seed(3)
def grid(d,w,h,col=(28,33,44),step=60):
    for x in range(0,w,step): d.line([(x,0),(x,h)],fill=col,width=1)
    for y in range(0,h,step): d.line([(0,y),(w,y)],fill=col,width=1)
def grain(im,amt=10):
    n=Image.effect_noise(im.size,amt).convert('L')
    return Image.blend(im,Image.merge('RGB',(n,n,n)),0.06)
def pulse(s):
    # EKG-like stock line: rises, spikes, then flatlines
    return [(0,40),(22,40),(30,28),(38,52),(46,40),(56,40),(64,8),(72,70),(80,40),(150,40)]
def logo(d,x,y,s=1.0,col=PAPER):
    pts=[(x+int(px*s),y+int(py*s)) for px,py in pulse(s)]
    d.line(pts[:9],fill=GREEN,width=max(3,int(6*s)),joint='curve'); d.line(pts[8:],fill=RED,width=max(3,int(6*s)))
    tx=x+int(160*s)
    d.text((tx,y-int(6*s)),"BOARDROOM",font=f(AB,int(32*s)),fill=col)
    d.text((tx,y+int(30*s)),"AUTOPSY",font=f(AB,int(32*s)),fill=RED)
def stamp(text,size,col,angle):
    fn=f(AB,size); b=fn.getbbox(text); w=b[2]+60; h=b[3]+50
    im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rectangle([6,6,w-6,h-6],outline=col+(255,),width=8)
    d.text((30,18),text,font=fn,fill=col+(255,))
    m=Image.effect_noise((w,h),90).point(lambda v:255 if v>95 else 0)
    a=im.split()[3]; im.putalpha(Image.composite(a,Image.new('L',(w,h),0),m))
    return im.rotate(angle,expand=True,resample=Image.BICUBIC)
def ticker(d,w,y,h=56):
    d.rectangle([0,y,w,y+h],fill=(8,10,14)); x=20
    items=[("EK","-",RED),("FILM","-",RED),("DIGITAL","+",GREEN),("IG","+",GREEN),("FUJI","+",GREEN),("EK","-",RED)]
    vals=["-37.4%","-12.1%","+218%","+1.0B","+6.3%","-62.0%"]
    for (n,sg,c),v in zip(items*2,vals*2):
        d.text((x,y+12),n,font=f(PB,26),fill=PAPER); x+=f(PB,26).getlength(n)+12
        ty=y+h//2
        if sg=='+': d.polygon([(x,ty+9),(x+18,ty+9),(x+9,ty-9)],fill=c)
        else: d.polygon([(x,ty-9),(x+18,ty-9),(x+9,ty+9)],fill=c)
        x+=28; d.text((x,y+12),v,font=f(PM,26),fill=c); x+=f(PM,26).getlength(v)+50
# Frame 1: chart scene 16:9
W,H=1920,1080
im=Image.new('RGB',(W,H),INK); d=ImageDraw.Draw(im); grid(d,W,H)
d.text((120,90),"CASE #001 · KODAK · CHAPTER 6",font=f(PB,30),fill=GOLD)
d.text((120,130),"January 2012",font=f(DM,96),fill=PAPER)
# chart
x0,y0,x1,y1=160,330,1500,900
for i in range(6):
    yy=y0+i*(y1-y0)/5; d.line([(x0,yy),(x1,yy)],fill=(40,46,60),width=2)
years=list(range(1990,2013)); vals=[13,13.5,14,15,15.5,15.9,16,15.4,13.4,14,13.9,13.2,12.8,13.3,13.5,14.3,13.3,10.3,9.4,7.6,7.2,6,4.5]
mx=17
pts=[(x0+(x1-x0)*i/(len(years)-1), y1-(y1-y0)*v/mx) for i,v in enumerate(vals)]
pk=6
d.line(pts[:pk+1],fill=GREEN,width=10,joint='curve'); d.line(pts[pk:],fill=RED,width=10,joint='curve')
for yv in [0,4,8,12,16]:
    d.text((x0-90,y1-(y1-y0)*yv/mx-16),f"${yv}B",font=f(PM,26),fill=GREY)
for yr in [1990,1996,2001,2007,2012]:
    i=years.index(yr); d.text((pts[i][0]-36,y1+20),str(yr),font=f(PM,26),fill=GREY)
px,py=pts[pk]; d.ellipse([px-16,py-16,px+16,py+16],fill=GOLD)
d.text((px-40,py-80),"PEAK",font=f(PB,30),fill=GOLD)
d.text((1560,360),"KODAK",font=f(PB,30),fill=GREY)
d.text((1560,400),"REVENUE",font=f(PB,30),fill=GREY)
d.text((1560,470),"-72%",font=f(AB,120),fill=RED)
st=stamp("BANKRUPT",110,RED,-12); im.paste(st,(1080,560),st)
d=ImageDraw.Draw(im); ticker(d,W,H-56)
logo(d,W-470,50,0.9)
d.text((x0,y1+70),"ILLUSTRATIVE DATA FOR STYLE TEST",font=f(PM,20),fill=(70,76,90))
grain(im).save('/mnt/project-files/nicho-2/identidade/estilo-cena-grafico.jpg',quality=92)
# Frame 2: thumbnail
im=Image.new('RGB',(W,H),INK); d=ImageDraw.Draw(im); grid(d,W,H,step=80)
# fake camera box
d.rounded_rectangle([1260,240,1820,700],radius=30,fill=(52,56,66),outline=(90,96,110),width=6)
d.ellipse([1410,340,1670,600],fill=(20,22,28),outline=GOLD,width=14)
d.ellipse([1485,415,1595,525],fill=(40,60,90))
d.rectangle([1300,280,1400,325],fill=GOLD)
d.text((90,180),"THEY",font=f(AB,190),fill=PAPER)
d.text((90,390),"INVENTED",font=f(AB,170),fill=GOLD)
d.text((90,600),"IT FIRST",font=f(AB,190),fill=PAPER)
st=stamp("1975",120,RED,10); im.paste(st,(1420,660),st)
d=ImageDraw.Draw(im); logo(d,90,930,0.9)
grain(im).save('/mnt/project-files/nicho-2/identidade/estilo-capa.jpg',quality=92)
# logo profile
L=Image.new('RGB',(800,800),INK); d=ImageDraw.Draw(L); grid(d,800,800,step=50)
k=4.4; ox,oy=70,190
pts=[(ox+int(px*k),oy+int(py*k)) for px,py in pulse(1)]
d.line(pts[:9],fill=GREEN,width=22,joint='curve'); d.line(pts[8:],fill=RED,width=22)
d.ellipse([pts[-1][0]-20,pts[-1][1]-20,pts[-1][0]+20,pts[-1][1]+20],fill=RED)
d.text((400,610),"BOARDROOM",font=f(AB,92),fill=PAPER,anchor='mm')
d.text((400,710),"AUTOPSY",font=f(AB,92),fill=RED,anchor='mm')
L.save('/mnt/project-files/nicho-2/identidade/logo-perfil.png')
