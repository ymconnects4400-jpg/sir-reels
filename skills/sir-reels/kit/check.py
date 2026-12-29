# Checks a finished reel. python check.py out/<reel>.mp4 <workdir> <clip start seconds>
import subprocess,sys,re,numpy as np
f,S,st=sys.argv[1],sys.argv[2],float(sys.argv[3])
r=lambda *a:subprocess.run(a,capture_output=True)
print(r('ffprobe','-v','error','-show_entries','stream=codec_name,width,height,duration','-of','compact',f).stdout.decode().strip())
e=r('ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-').stderr.decode(); print('loudness (want about -14 LUFS, peak below -1):',re.findall(r'I:\s+(\S+ LUFS)',e)[-1],re.findall(r'Peak:\s+(\S+ dBFS)',e)[-1])
v=np.frombuffer(r('ffmpeg','-loglevel','error','-i',f,'-vf','crop=1000:1000:40:900,scale=100:100','-f','rawvideo','-pix_fmt','gray','-').stdout,np.uint8).reshape(-1,100,100).astype(float)
d=np.abs(np.diff(v[:,:58],axis=0)).mean((1,2)); print('sudden picture jumps at (want none):',[round((i+1)/30,2) for i in range(2,len(d)-2) if d[i]>2.5*max(d[i-2],d[i-1],d[i+1],d[i+2])+2])
au=lambda p,*x:np.frombuffer(r('ffmpeg','-loglevel','error',*x,'-i',p,'-ac','1','-ar','8000','-f','s16le','-').stdout,np.int16).astype(float)
p,q=au(f),au(S+'/a48.wav','-ss',str(st)); n=min(len(p),len(q))//8000; w=3 if n>6 else 2
print('voice offset from recording in ms, one-take reels only (want about 0):',[(int(np.argmax(np.correlate(p[t*8000-800:(t+w)*8000+800],q[t*8000:(t+w)*8000],'valid')))-800)/8 for t in range(1,max(2,n-w),max(3,n//10))])
# Cut words and captions over the mouth, from the notes render-voice.mjs saved next to the reel
import json,os
J=json.load(open(f[:-4]+'.json')); a=au(S+'/a48.wav'); db=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1) if len(x) else 0
w=a[:len(a)//400*400].reshape(-1,400); lv=np.array([db(x) for x in w]); talk,quiet=np.percentile(lv,80),np.percentile(lv,5); bad=[]
for c in J['clips']:
    for name,x in (('start',c[0]),('end',c[1])):
        g=x-.05 if name=='start' else x; z=db(a[max(0,int(g*8000)):int((g+.05)*8000)])   # sound just outside the clip: a word running across the edge
        if z>quiet+.35*(talk-quiet): bad.append(f'{name} at {x:.2f}s')
print('WARNING: sir may be mid-word where a clip begins or ends (seconds in his recording): '+', '.join(bad) if bad else f'clip edges fall in silence: ok ({len(J["clips"])} clip)')
from common import *
L=[l for l in J['log'] if l.get('cap') and l.get('room')]; F=sorted({f"{S}/f/{l['room'][0]:05d}.jpg" for l in L}); mo={}
if APPLE:
    me=Path(__file__).resolve().parent/'mouth.swift'; T=HOME/'mouth'
    if not T.exists() or T.stat().st_mtime<me.stat().st_mtime: subprocess.run(['swiftc','-O',str(me),'-o',str(T)],capture_output=True)
    for q in range(0,len(F),100):
        for o in r(str(T),*F[q:q+100]).stdout.decode().splitlines():
            p=o.rsplit(' ',4)
            if len(p)==5 and not o.endswith(' none'): mo[os.path.basename(p[0])]=[int(v) for v in p[1:]]
else:
    import cv2
    det=cv2.FaceDetectorYN.create(model('yunet.onnx'),'',(540,960),.7)
    for p in F:
        im=cv2.imdecode(np.fromfile(p,np.uint8),1); _,fs=det.detect(cv2.resize(im,(540,960)))
        if fs is not None: x=max(fs,key=lambda z:z[2])*2; mo[os.path.basename(p)]=[int(min(x[10],x[12])),int(min(x[11],x[13])-.05*x[3]),int(abs(x[10]-x[12])),int(x[1]+x[3]-min(x[11],x[13])+.05*x[3])]
hit=[];seen=0
for l in L:
    n,ox,oy,rw,rh=l['room']; m=mo.get(f'{n:05d}.jpg')
    if not m: continue
    seen+=1; k=rw/1080; x,y,mw,mh=ox+m[0]*k,oy+m[1]*k,m[2]*k,m[3]*k; cx,cy,cw,ch=l['cap']
    if x<cx+cw and x+mw>cx and y<cy+ch and y+mh>cy: hit.append(round(l['t'],1))
print(f'WARNING: caption covers the mouth or chin at (reel seconds): {hit}' if hit else f'captions clear of the mouth: ok ({seen} of {len(L)} moments with a visible mouth)' if seen else 'mouth check did not run: no face found, look at the frames yourself')
