# Lists empty (silent) gaps in the edited voice.  python ym.py gaps <workdir> [shortest gap in seconds]
import sys,wave,numpy as np
w=wave.open(sys.argv[1]+'/voice.wav'); sr=w.getframerate(); x=np.frombuffer(w.readframes(1<<30),np.int16).reshape(-1,w.getnchannels())[:,0].astype(float); mn=float(sys.argv[2]) if len(sys.argv)>2 else .3
h=int(.02*sr); d=20*np.log10(np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1))+1); run=None; W=600; n=0
for i in range(len(d)+1):
    if i<len(d): s=d[max(0,i-W):i+W]; q,t=np.percentile(s,5),np.percentile(s,85); quiet=d[i]<q+.33*(t-q)
    else: quiet=False
    if quiet: run=i if run is None else run
    elif run is not None:
        if (i-run)*.02>=mn: n+=1; print(f'{run*.02:.2f} to {i*.02:.2f}   {(i-run)*.02:.2f} s')
        run=None
print(n,'gaps. Keep about 0.2 s of each, keep planned pauses (logo, reaction), and cut to a closer or wider shot where a visible gap is removed.')
