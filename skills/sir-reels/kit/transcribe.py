# Words with times.  Run through:  python reel.py transcribe <workdir>.  Works in short pieces cut at pauses: fast on a Mac's graphics chip, and it never gets stuck.
import json,os,sys,time,wave,numpy as np
from faster_whisper import WhisperModel
HOME=os.environ.get('REEL_HOME',os.path.expanduser('~/.sir-reels'))
MODEL=os.environ.get('REEL_MODEL') or (HOME+'/large-v3' if os.path.exists(HOME+'/large-v3') else 'large-v3')   # downloads once (about 3 GB)
with wave.open(sys.argv[1]) as w: audio=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768     # a.wav is 16 kHz mono; read here because some PyAV versions break Whisper's own reader
def load(cpu=False):
    if sys.platform=='darwin' and not cpu and os.environ.get('REEL_DEVICE')!='cpu':
        try: return WhisperModel(MODEL,device='mps',compute_type='float16')
        except Exception: print('graphics chip not available, using the processor (slower)',flush=True)
    return WhisperModel(MODEL,device='cpu',compute_type='int8',cpu_threads=min(10,os.cpu_count() or 4))
def pieces(a,sr=16000,lo=5,hi=12):          # cut at the quietest 0.2 s between 5 and 12 seconds; longer pieces can lose sentences
    h=sr//50; lv=np.array([np.sqrt((a[i:i+h]**2).mean()) for i in range(0,max(1,len(a)-h),h)]); s=0; out=[]
    while (len(a)-s)/sr>hi:
        i,j=(s+lo*sr)//h,(s+hi*sr)//h; k=i+int(np.argmin(np.convolve(lv[i:j],np.ones(10)/10,'same'))); out.append((s,k*h)); s=k*h
    return out+[(s,len(a))]
m=load(); P=pieces(audio); out=[]; t=time.time()
def hear(a,b):
    s,_=m.transcribe(audio[a:b],language='hi',word_timestamps=True,beam_size=1,temperature=0,max_new_tokens=200,condition_on_previous_text=False,initial_prompt='CA, GST, Income Tax, ITC, FMCG, notice, return, input tax credit, students, articleship, YM Connects.'); return list(s)
def add(seg,o):
    for s in seg:
        print(f'{s.start+o:.2f}-{s.end+o:.2f} {s.text}',flush=True)
        out.append(dict(s=s.start+o,e=s.end+o,t=s.text,w=[(round(w.start+o,2),round(w.end+o,2),w.word,round(w.probability,2)) for w in s.words or []]))
for i,(a,b) in enumerate(P):
    try: seg=hear(a,b)
    except Exception as e:
        if i or os.environ.get('REEL_DEVICE')=='cpu': raise
        print('graphics chip failed, using the processor (slower)',flush=True); m=load(True); seg=hear(a,b)
    add(seg,a/16000)
# Listen again wherever there is a voice but no words were written
h=320; lv=np.array([np.sqrt((audio[i:i+h]**2).mean()) for i in range(0,max(1,len(audio)-h),h)]); q,l=np.percentile(lv,10),np.percentile(lv,80)
def missed():
    c=np.zeros(len(lv),bool)
    for s in out:
        for w in s['w']: c[int(w[0]*50):int(min(w[1],w[0]+1.2)*50)+1]=True
    b=[]; run=None
    for i in range(len(lv)+1):
        if i<len(lv) and not c[i]: run=i if run is None else run
        elif run is not None:
            if i-run>=60 and (lv[run:i]>q+.3*(l-q)).sum()>=35: b.append((run/50,i/50))
            run=None
    return b
for a,b in missed():
    print(f'listening again: {a:.1f} to {b:.1f}',flush=True)
    for x,y in pieces(audio[int(a*16000):int(b*16000)],hi=8): add(hear(int(a*16000)+x,int(a*16000)+y),a+x/16000)
out.sort(key=lambda s:s['s']); L=missed()
if L: print('WARNING: a voice but no words at '+', '.join(f'{a:.1f} to {b:.1f}' for a,b in L)+'. Ask the user what is said there.')
json.dump(out,open(sys.argv[2],'w',encoding='utf-8'),ensure_ascii=False); print(f'{len(P)} pieces in {time.time()-t:.0f}s')
