from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math
F='/home/user/n2/fonts/'
INK=(16,19,26); INK2=(26,31,42); PAPER=(242,237,228); GREEN=(31,190,120); RED=(232,68,50); GOLD=(222,170,70)
S=4; N=800*S
def f(n,s): return ImageFont.truetype(F+n,s)
AB='ArchivoBlack-Regular.ttf'
def base():
    im=Image.new('RGB',(N,N),INK); d=ImageDraw.Draw(im)
    # subtle radial glow
    g=Image.new('L',(N,N),0); gd=ImageDraw.Draw(g); gd.ellipse([N*.15,N*.15,N*.85,N*.85],fill=60)
    g=g.filter(ImageFilter.GaussianBlur(N*.12))
    im=Image.composite(Image.new('RGB',(N,N),(34,40,56)),im,g)
    return im
def ekg(cx,cy,w,amp):
    xs=[0,.30,.36,.42,.48,.52,.58,.66,.72,1]; ys=[0,0,-.25,.18,0,0,-1,.75,0,0]
    return [(cx-w/2+x*w, cy+y*amp) for x,y in zip(xs,ys)]
def glowline(im,pts,col,width):
    gl=Image.new('RGB',im.size,(0,0,0)); gd=ImageDraw.Draw(gl); gd.line(pts,fill=col,width=int(width*2.2),joint='curve')
    gl=gl.filter(ImageFilter.GaussianBlur(width*1.4))
    im=Image.blend(im,Image.composite(gl,im,gl.convert('L')),0.0) if False else Image.fromarray(__import__('numpy').clip(__import__('numpy').asarray(im).astype(int)+__import__('numpy').asarray(gl).astype(int)*0.55,0,255).astype('uint8'))
    ImageDraw.Draw(im).line(pts,fill=col,width=int(width),joint='curve'); return im
def rnd(d,pts,col,width):
    for p in pts: d.ellipse([p[0]-width/2,p[1]-width/2,p[0]+width/2,p[1]+width/2],fill=col)
def save(im,name):
    im.resize((800,800),Image.LANCZOS).save(f'/mnt/project-files/nicho-2/identidade/{name}.png')
# 1 MONITOR
im=base(); d=ImageDraw.Draw(im)
x0,y0,x1,y1=N*.17,N*.25,N*.83,N*.68
d.rounded_rectangle([x0-40,y0-40,x1+40,y1+40],radius=N*.07,fill=GOLD)
d.rounded_rectangle([x0,y0,x1,y1],radius=N*.055,fill=(10,14,20))
for i in range(1,6): d.line([(x0,y0+(y1-y0)*i/6),(x1,y0+(y1-y0)*i/6)],fill=(24,40,36),width=6)
for i in range(1,8): d.line([(x0+(x1-x0)*i/8,y0),(x0+(x1-x0)*i/8,y1)],fill=(24,40,36),width=6)
pts=ekg(N*.5,(y0+y1)/2+N*.03,(x1-x0)*.9,N*.15)
im=glowline(im,pts[:9],GREEN,N*.022); d=ImageDraw.Draw(im); rnd(d,pts[:9],GREEN,N*.022)
im=glowline(im,pts[8:],RED,N*.022); d=ImageDraw.Draw(im); rnd(d,pts[8:],RED,N*.022)
d.rectangle([N*.44,y1+40,N*.56,N*.76],fill=GOLD); d.rounded_rectangle([N*.33,N*.75,N*.67,N*.79],radius=30,fill=GOLD)
save(im,'logo-v1-monitor')
# 2 TOE TAG with $
im=base(); d=ImageDraw.Draw(im)
tag=Image.new('RGBA',(N,N),(0,0,0,0)); td=ImageDraw.Draw(tag)
tx0,ty0,tx1,ty1=N*.24,N*.30,N*.80,N*.70
poly=[(tx0+N*.12,ty0),(tx1,ty0),(tx1,ty1),(tx0+N*.12,ty1),(tx0,(ty0+ty1)/2)]
td.polygon(poly,fill=PAPER)
hx,hy=tx0+N*.10,(ty0+ty1)/2; td.ellipse([hx-N*.03,hy-N*.03,hx+N*.03,hy+N*.03],fill=(0,0,0,0)); td.ellipse([hx-N*.03,hy-N*.03,hx+N*.03,hy+N*.03],outline=GOLD,width=24)
td.text((N*.56,N*.52),"$",font=f(AB,int(N*.24)),fill=INK,anchor='mm')
td.line([(N*.40,N*.645),(N*.74,N*.645)],fill=RED,width=int(N*.018))
td.text((N*.57,N*.345),"CASE CLOSED",font=f('IBMPlexMono-Bold.ttf',int(N*.032)),fill=RED,anchor='mm')
tag=tag.rotate(-14,resample=Image.BICUBIC,center=(N/2,N/2))
sh=Image.new('RGBA',(N,N),(0,0,0,0)); sh.paste((0,0,0,160),(0,0),tag.split()[3]); sh=sh.filter(ImageFilter.GaussianBlur(40))
im.paste(sh,(25,35),sh); im.paste(tag,(0,0),tag)
d=ImageDraw.Draw(im)
# string from hole
import math
a=math.radians(14); cx,cy=N/2,N/2
hx2=cx+(hx-cx)*math.cos(a)-(hy-cy)*math.sin(a); hy2=cy+(hx-cx)*math.sin(a)+(hy-cy)*math.cos(a)
d.line([(hx2,hy2),(N*.10,N*.20),(N*.06,N*.12)],fill=GOLD,width=18,joint='curve')
save(im,'logo-v2-etiqueta')
# 3 BRIEFCASE + EKG
im=base(); d=ImageDraw.Draw(im)
bx0,by0,bx1,by1=N*.18,N*.34,N*.82,N*.74
d.rounded_rectangle([N*.38,N*.24,N*.62,N*.36],radius=N*.04,outline=GOLD,width=int(N*.03))
d.rounded_rectangle([bx0,by0,bx1,by1],radius=N*.06,fill=GOLD)
pts=ekg(N*.5,N*.515,N*.86,N*.16)
pts[0]=(N*.07,pts[0][1]); pts[-1]=(N*.93,pts[-1][1])
d.line(pts,fill=INK,width=int(N*.05),joint='curve'); rnd(d,pts,INK,N*.05)
d.line(pts[:9],fill=GREEN,width=int(N*.026),joint='curve'); rnd(d,pts[:9],GREEN,N*.026)
d.line(pts[8:],fill=RED,width=int(N*.026)); rnd(d,pts[8:],RED,N*.026)
save(im,'logo-v3-maleta')
# preview as circles
pv=Image.new('RGB',(2500,900),(245,245,245)); pd=ImageDraw.Draw(pv)
for i,n in enumerate(['logo-v1-monitor','logo-v2-etiqueta','logo-v3-maleta']):
    L=Image.open(f'/mnt/project-files/nicho-2/identidade/{n}.png').resize((700,700),Image.LANCZOS)
    m=Image.new('L',(700,700),0); ImageDraw.Draw(m).ellipse([0,0,699,699],fill=255)
    pv.paste(L,(80+i*810,40),m)
    small=L.resize((88,88),Image.LANCZOS); ms=m.resize((88,88))
    pv.paste(small,(80+i*810+306,770),ms)
    pd.text((80+i*810,790),str(i+1),font=f(AB,60),fill=(40,40,40))
pv.save('/mnt/project-files/nicho-2/identidade/logos-comparar.jpg',quality=92)
