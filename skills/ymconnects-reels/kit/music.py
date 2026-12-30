# Original launch track, made from maths on this computer (no samples, no copyright).  python music.py <out.wav> <plan.json>
# plan: {"dur":77.6,"bpm":104,"calm":17.47,"stop":14.7,"logo":41.7,"drop":45.16,"end":74.01}   times in reel seconds
import sys,json,wave,numpy as np
P=json.load(open(sys.argv[2])); SR=48000; N=int(P['dur']*SR); rng=np.random.default_rng(4); beat=60/P['bpm']; bar=4*beat
dry=np.zeros((N,2)); wet=np.zeros((N,2)); hz=lambda m:440*2**((m-69)/12)
def put(t,x,g=1,pan=0,rv=.3):
    s=int(t*SR); 
    if s>=N or s<0: return
    x=x[:N-s]; l,r=np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4); y=np.stack([x*l,x*r],1)*g; dry[s:s+len(x)]+=y; wet[s:s+len(x)]+=y*rv
T=lambda d:np.arange(int(d*SR))/SR
def felt(m,d=2.6,v=1):                      # soft felt piano
    t=T(d); f=hz(m); x=sum(a*np.sin(2*np.pi*f*k*(1+.0004*k*k)*t)*np.exp(-t*(1.5+.9*k)) for k,a in ((1,1),(2,.42*v),(3,.2*v),(4,.09*v),(5,.05*v)))
    n=rng.standard_normal(len(t))*np.exp(-t*160)*.03; return (x+n)*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.25)*v
def pad(m,d,bright=.4):
    t=T(d); f=hz(m); x=0
    for c in (-.07,0,.06): 
        ph=2*np.pi*hz(m+c)*t; x=x+np.sin(ph)+bright*.5*np.sin(2*ph+1)+bright*.25*np.sin(3*ph+2)
    return x/3*np.minimum(1,t/.7)*np.minimum(1,(d-t)/.8)*(1+.12*np.sin(2*np.pi*.23*t))
def pluck(m,v=1): t=T(.7); f=hz(m); return v*(np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)*np.exp(-t*9)+.12*np.sin(6*np.pi*f*t)*np.exp(-t*16))*np.exp(-t*7)*np.minimum(1,t/.004)
def bass(m,d): t=T(d); f=hz(m); return np.tanh(1.5*(np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t)))*np.minimum(1,t/.012)*np.minimum(1,(d-t)/.06)*np.exp(-t*.9)
def kick(): t=T(.38); return np.sin(2*np.pi*(46*t+5.2*(1-np.exp(-t*32))))*np.exp(-t*9)
def snap(): t=T(.22); n=rng.standard_normal(len(t)); n=n-np.convolve(n,np.ones(24)/24,'same'); return n*(np.exp(-t*34)+.5*np.exp(-np.abs(t-.012)*220))*.5
def shk(v): t=T(.07); n=np.diff(rng.standard_normal(len(t)+1)); return n*np.exp(-t*70)*np.minimum(1,t/.006)*v
def riser(d): t=T(d); n=rng.standard_normal(len(t)); a=np.cumsum(n-np.convolve(n,np.ones(60)/60,'same'))*0; k=(t/d)**2.4; return (n-np.convolve(n,np.ones(10)/10,'same'))*k*.35+np.sin(2*np.pi*(180*t+130*t*t/d))*k*.16
def boom(): t=T(2.2); return np.sin(2*np.pi*(38*t+4*(1-np.exp(-t*18))))*np.exp(-t*2.3)+.16*rng.standard_normal(len(t))*np.exp(-t*26)
CH=[([50,57,62,64,69],38),([47,54,62,66,69],35),([43,55,59,66,69],31),([45,57,62,64,71],33)]   # Dadd9  Bm7  Gmaj9  Asus
# 1. questions: a low breath and a muted clock, one step tighter with every question
t=T(P['stop']); d=sum(np.sin(2*np.pi*hz(m)*t+m) for m in (38,45,53))/3*(.25+.75*t/P['stop'])*np.minimum(1,t/1.2)*np.minimum(1,(P['stop']-t)/.12); put(0,d,.085)
k=0; x=.0
while x<P['stop']-.3: put(x,pluck(74 if k%4 else 77,.6),.035+.03*x/P['stop'],.35*(-1)**k,.5); k+=1; x+=beat
put(P['stop']+.02,boom(),.30,0,.5)
# 2. calm: felt piano and a warm pad, counted back from the drop so everything lands on the grid
nb=int(round((P['drop']-P['calm'])/bar)); put(P['calm']-1.1,pad(62,2.6),.035)
for b in range(nb):
    s=P['drop']-(nb-b)*bar; c,r=CH[b%4]; gap=P['logo']-.28
    if s>=gap: break
    L=min(bar+.7,gap-s)
    for m in c[1:]: put(s,pad(m,L,.25),.026,.3*np.sin(m))
    for i,(o,q) in enumerate(((0,1),(1.5,3),(2,2),(3,4))):
        if s+o*beat<gap-.1: put(s+o*beat,felt(c[q]+(12 if q>2 and b>3 else 0),2.4,.8 if i else 1),.13,.25*(-1)**i,.55)
    put(s,felt(r+12,2.8,.7),.15,0,.3)
    if b>=nb//2:
        for j in range(8):
            if s+j*beat/2<gap-.1: put(s+j*beat/2,pluck(c[[1,2,3,4][j%4]]+12,.7),.030,.6*(-1)**j,.7)
put(P['logo']-1.5,riser(1.42),.16,0,.5)
# 3. logo
put(P['logo'],boom(),.50,0,.6)
for i,m in enumerate((50,57,62,66,69,74,78)): put(P['logo']+.05*i,felt(m,4,1),.13,(i-3)/5,.8); put(P['logo'],pad(m,P['drop']-P['logo']+.5,.5),.024,(i-3)/4,.6)
put(P['drop']-.62,riser(.6),.09)
# 4. website: pulse, bass, arpeggio; grows once at the halfway point; 5. last chord rings out
b=0
while P['drop']+b*bar<P['end']-.05:
    s=P['drop']+b*bar; c,r=CH[b%4]; full=b>=2; big=b>=8
    for m in c[1:]: 
        L=min(bar+.4,P['end']-s+.1); put(s,pad(m,L,.55 if big else .4),.024,.5*np.sin(m*3),.5); 
        if big: put(s,pad(m+12,L,.3),.012,.7*np.cos(m),.7)
    for q in range(4):
        x=s+q*beat
        if x>P['end']-.05: break
        put(x,kick(),.33 if full else .24,0,.05)
        if q%2 and full: put(x,snap(),.13,.05,.45)
        for h in (0,.5):
            if x+h*beat<P['end']-.05:
                if full: put(x+h*beat,shk(.5 if h else .28),.10,.3,.1)
                put(x+h*beat,bass(r+(12 if h and q==3 else 0),beat*.46),.15 if h or not q else .09,0,.04)
        for h in range(4):
            y=x+h*beat/4
            if (h%2==0 or full) and y<P['end']-.05: put(y,pluck(c[(q*4+h*3)%4+1]+(24 if big and h==2 else 12),.8),.036 if h%2==0 else .021,.65*(-1)**(q+h),.6)
    put(s,felt(c[4]+12,2.4,1),.09,-.2,.7); put(s+2.5*beat,felt(c[2]+12,2,1),.07,.25,.7) if s+2.5*beat<P['end'] else None
    b+=1
put(P['end'],boom(),.34,0,.6)
for i,m in enumerate((38,50,57,62,66,69,76,81)): put(P['end']+.035*i,felt(m,P['dur']-P['end']-.05*i,1),.13,(i-4)/6,.9); put(P['end'],pad(m,P['dur']-P['end'],.4),.018,(i-4)/5,.7)
# room: short stereo reverb
L=int(1.9*SR); e=np.exp(-np.arange(L)/SR*3.4); out=np.zeros_like(dry); n=1<<int(np.ceil(np.log2(N+L)))
for ch in (0,1):
    ir=rng.standard_normal(L); ir=np.convolve(ir,np.ones(9)/9,'same')*e; ir[:int(.012*SR)]=0; ir/=np.sqrt((ir**2).sum()); out[:,ch]=dry[:,ch]+.75*np.fft.irfft(np.fft.rfft(wet[:,ch],n)*np.fft.rfft(ir,n),n)[:N]
gate=np.ones(N); a,z=int((P['stop']+.9)*SR),int((P['calm']-1.1)*SR); gate[a:z]=np.linspace(1,.25,max(0,z-a)); out*=gate[:,None]
out[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR))[:,None]; out/=np.abs(out).max(); out=np.tanh(out*1.6)/np.tanh(1.6)*.86
with wave.open(sys.argv[1],'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes())
r=lambda a,b:round(20*np.log10(np.sqrt((out[int(a*SR):int(b*SR)]**2).mean())+1e-9),1); print('level by part (dB): questions',r(0,P['stop']),'calm',r(P['calm'],P['logo']-1.5),'before logo',r(P['logo']-.12,P['logo']-.02),'logo',r(P['logo'],P['logo']+1),'website',r(P['drop'],P['drop']+18),'late',r(P['drop']+19,P['end']),'end',r(P['end'],P['end']+2))
