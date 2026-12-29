# Steadies sir's edge for dark scenes. python steady.py <workdir> <first frame> <last frame>   (frame = seconds x 30)
import sys,os,shutil,numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageFilter
S=sys.argv[1]; R=range(int(sys.argv[2]),int(sys.argv[3])); os.makedirs(S+'/m0',exist_ok=True)
for i in R:
    if not os.path.exists(f'{S}/m0/{i:05d}.png'): shutil.copy(f'{S}/m/{i:05d}.png',f'{S}/m0/{i:05d}.png')
def a(i): return i,np.asarray(Image.open(f'{S}/m0/{i:05d}.png').getchannel('A'),dtype=np.float32)
with ThreadPoolExecutor(8) as ex: A=dict(ex.map(a,R))
B={}
def go(i):
    k=[(np.exp(-d*d/8),A[i+d]) for d in range(-4,5) if i+d in A]; x=sum(w*v for w,v in k)/sum(w for w,_ in k)
    m=Image.fromarray(x.astype('uint8')).filter(ImageFilter.MinFilter(7)).filter(ImageFilter.GaussianBlur(2.2)); B[i]=np.asarray(m,dtype=np.float32)
    o=Image.open(f'{S}/f/{i:05d}.jpg').convert('RGB'); o.putalpha(m); o.save(f'{S}/m/{i:05d}.png',compress_level=1)
with ThreadPoolExecutor(8) as ex: list(ex.map(go,R))
j=lambda D:np.mean([((np.minimum(abs(D[i]-D[i-1]),abs(D[i]-D[i+1]))*(np.sign(D[i]-D[i-1])==np.sign(D[i]-D[i+1])))[:1400]>25).sum() for i in list(R)[8:-8]])
print(f'back-and-forth edge pixels per frame: before {j(A):.0f}, after {j(B):.0f}')
