# Splits sir's recording into frames, cutouts and masks. Run through:  python reel.py prepare <video> <workdir> [start] [length]
import json,os,subprocess,sys,time
from concurrent.futures import ThreadPoolExecutor
from common import *
V=Path(sys.argv[1]).resolve(); D=Path(sys.argv[2]); D.mkdir(parents=True,exist_ok=True); D=D.resolve(); K=Path(__file__).resolve().parent
cut=['-ss',sys.argv[3],'-t',sys.argv[4] if len(sys.argv)>4 else '9999'] if len(sys.argv)>3 else []
[(D/x).mkdir(exist_ok=True) for x in 'fms']; ff=['ffmpeg','-y','-loglevel','error']; go=lambda *a:subprocess.run([str(x) for x in a],check=True)
trc=subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=color_transfer','-of','csv=p=0',str(V)],capture_output=True,text=True).stdout.strip().strip(',')
src,vf=V,[]
if trc in('arib-std-b67','smpte2084'):        # phone HDR to normal colour
    if APPLE: src=D/'sdr.mov'; src.unlink(missing_ok=True); subprocess.run(['avconvert','--preset','Preset1920x1080','--source',str(V),'--output',str(src)],check=True,stdout=subprocess.DEVNULL)
    else: vf=['colorspace=ispace=bt2020ncl:iprimaries=bt2020:itrc=bt2020-10:irange=tv:space=bt709:primaries=bt709:trc=bt709:range=tv:format=yuv420p10','eq=gamma=.86:contrast=.95:brightness=-.03:saturation=1.05']
vf+=['scale=1080:1920:force_original_aspect_ratio=increase:out_color_matrix=bt601:out_range=pc','crop=1080:1920','format=yuvj420p']
go(*ff,*cut,'-i',src,'-vf',','.join(vf),'-r','30','-q:v','3','-start_number','0',D/'f/%05d.jpg')
go(*ff,*cut,'-i',V,'-vn','-ac','1','-ar','48000',D/'a48.wav'); go(*ff,'-i',D/'a48.wav','-ar','16000',D/'a.wav')
todo=[p for p in sorted((D/'f').glob('*.jpg')) if not (D/'m'/(p.stem+'.png')).exists()]; t=time.time()
if APPLE:
    exe=HOME/'matte'; sw=K/'matte.swift'
    if not exe.exists() or exe.stat().st_mtime<sw.stat().st_mtime: subprocess.run(['swiftc','-O',str(sw),'-o',str(exe)],check=True,stderr=subprocess.DEVNULL)
    with ThreadPoolExecutor(3) as ex: list(ex.map(lambda i:go(exe,D/'m',*todo[i:i+150]),range(0,len(todo),150)))
elif todo:
    import numpy as np,onnxruntime as ort
    from PIL import Image,ImageFilter
    n=max(1,(os.cpu_count() or 4)//4); o=ort.SessionOptions(); o.intra_op_num_threads=max(1,(os.cpu_count() or 4)//n-1); o.log_severity_level=3; S=ort.InferenceSession(model('modnet.onnx'),o,providers=['CPUExecutionProvider']); inp=S.get_inputs()[0].name; done=[0]
    def one(p):
        im=Image.open(p).convert('RGB'); x=(np.asarray(im.resize((512,896),Image.BILINEAR),np.float32)/127.5-1).transpose(2,0,1)[None]
        a=Image.fromarray((S.run(None,{inp:x})[0][0,0]*255).clip(0,255).astype('uint8')).resize(im.size,Image.BICUBIC); im.putalpha(a); q=D/'m'/(p.stem+'.png'); im.save(q.with_suffix('.tmp'),'PNG',compress_level=1); q.with_suffix('.tmp').replace(q)
        done[0]+=1
        if done[0]%150==0: print(f'cut out {done[0]} of {len(todo)} frames, {time.time()-t:.0f}s',flush=True)
    with ThreadPoolExecutor(n) as ex: list(ex.map(one,todo))
subprocess.run([sys.executable,str(K/'soft.py'),str(D)],check=True)
print('frames %d cutouts %d masks %d  (all three must match)'%tuple(len(list((D/x).glob('*.*g'))) for x in 'fms'),f'cutouts took {time.time()-t:.0f}s')
