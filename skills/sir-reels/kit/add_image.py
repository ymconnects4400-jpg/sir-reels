# Adds a ChatGPT picture to this project as images/<name>.png. Run through:  python reel.py add-image <file> <name>
import re,subprocess,sys
from common import *
f,n=sys.argv[1:3]; re.fullmatch(r'[\w-]+',n,re.A) or sys.exit('name: letters, numbers and - only'); Path('images').mkdir(exist_ok=True); o=f'images/{n}.png'
if APPLE:
    e=HOME/'cutout'; s=Path(__file__).resolve().parent/'cutout.swift'
    if not e.exists() or e.stat().st_mtime<s.stat().st_mtime: subprocess.run(['swiftc','-O',str(s),'-o',str(e)],check=True,stderr=subprocess.DEVNULL)
    if subprocess.run([str(e),f,o]).returncode==0: sys.exit()
    print('trying the plain-background method')
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageOps
im=ImageOps.exif_transpose(Image.open(f)).convert('RGBA'); im.thumbnail((1200,1200)); a=np.array(im); h,w=a.shape[:2]; cor=[(0,0),(w-1,0),(0,h-1),(w-1,h-1)]; how='kept its transparent background'
if sum(a[y,x,3]<20 for x,y in cor)<3:
    c=np.array([a[y,x,:3] for x,y in cor],int)
    if np.ptp(c,axis=0).max()>28: sys.exit('background is not plain: ask ChatGPT for a transparent or plain white background')
    b=tuple(int(v) for v in c.mean(0)); q=Image.new('RGB',(w+2,h+2),b); q.paste(im.convert('RGB'),(1,1)); ImageDraw.floodfill(q,(0,0),(255,0,254),thresh=36)     # from the outside in, so white inside the object stays
    m=(np.asarray(q)[1:-1,1:-1]==(255,0,254)).all(2)
    keep=Image.fromarray(np.where(m,0,255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1)); im.putalpha(keep); how='background removed'
box=im.getchannel('A').point(lambda v:255*(v>12)).getbbox()
if not box or (how=='background removed' and (np.asarray(im.getchannel('A'))>128).mean()>.97): sys.exit('no clear object found: ask for one object on a transparent background')
im.crop(box).save(o); print(f'saved {o} {box[2]-box[0]}x{box[3]-box[1]}, {how}')
