import sys, os, glob
from PIL import Image, ImageDraw
d=sys.argv[1]; out=sys.argv[2]; per=int(sys.argv[3]) if len(sys.argv)>3 else 20
fs=sorted(glob.glob(d+"/c_*.jpg"), key=lambda f: float(f.split("c_")[1][:-4]))
th=(480,270) if "vert" not in out else (216,384); C=4 if "vert" not in out else 6
for k in range(0,len(fs),per):
    ch=fs[k:k+per]; rows=(len(ch)+C-1)//C
    sh=Image.new("RGB",(C*th[0],rows*(th[1]+20)),"white"); dr=ImageDraw.Draw(sh)
    for i,f in enumerate(ch):
        im=Image.open(f); im.thumbnail(th); x=(i%C)*th[0]; y=(i//C)*(th[1]+20); sh.paste(im,(x,y)); dr.text((x+4,y+th[1]+3),os.path.basename(f),fill="black")
    sh.save(f"{out}_{k//per}.jpg",quality=80)
