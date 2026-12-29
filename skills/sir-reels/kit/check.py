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
