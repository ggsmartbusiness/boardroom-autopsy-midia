exec(open('style.py').read().split('# Frame 1')[0])
W,H=2560,1440
im=Image.new('RGB',(W,H),INK); d=ImageDraw.Draw(im); grid(d,W,H,step=64)
# long EKG across banner, flatlines on right
base=735; pts=[(0,base),(1050,base),(1090,base-30),(1130,base+25),(1170,base),(1230,base),(1265,base-55),(1305,base+45),(1340,base),(1400,base)]
d.line(pts,fill=GREEN,width=10,joint='curve'); d.line([(1400,base),(W,base)],fill=RED,width=10)
d.text((W//2,620),"BOARDROOM AUTOPSY",font=f(AB,120),fill=PAPER,anchor='mm')
d.text((W//2,840),"HOW GIANT COMPANIES DIED, AND WHAT KILLED THEM",font=f(PB,40),fill=GOLD,anchor='mm')
d.text((W//2,905),"NEW CASE EVERY WEEK",font=f(PM,32),fill=RED,anchor='mm')
grain(im).save('/mnt/project-files/nicho-2/identidade/banner-youtube.jpg',quality=92)
