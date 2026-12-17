import sys
from PIL import Image
from rembg import remove, new_session
s=new_session("isnet-general-use")
for src,dst in zip(sys.argv[1::2],sys.argv[2::2]):
    im=Image.open(src).convert("RGB"); im.thumbnail((1600,1600))
    o=remove(im,session=s); bb=o.getbbox(); o=o.crop(bb); o.save(dst); print(dst,o.size,flush=True)
