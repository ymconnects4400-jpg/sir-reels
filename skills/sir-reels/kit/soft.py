# Soft steady room masks. python soft.py <workdir>
import sys,os
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image,ImageFilter
S=sys.argv[1]; os.makedirs(S+'/s',exist_ok=True)
ids=sorted(int(f[:5]) for f in os.listdir(S+'/m'))
def load(i): return i,np.asarray(Image.open(f'{S}/m/{i:05d}.png').getchannel('A').resize((270,480),Image.BOX),dtype=np.float32)
with ThreadPoolExecutor(10) as ex: A=dict(ex.map(load,ids))
def save(i):
    acc=0;w=0
    for d in range(-5,6):
        if i+d in A: k=np.exp(-d*d/12); acc=acc+k*A[i+d]; w+=k
    m=Image.fromarray(np.clip(acc/w*1.6,0,255).astype('uint8')).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(9))
    o=Image.new('RGBA',m.size,(0,0,0,0)); o.putalpha(m); o.save(f'{S}/s/{i:05d}.png',compress_level=1)
with ThreadPoolExecutor(10) as ex: list(ex.map(save,ids))
