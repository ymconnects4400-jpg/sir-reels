# Joins the chosen parts of one or more recordings into reel order.  python ym.py cut <plan.json> <workdir>
# plan.json: {"look":"eq=contrast=1.05:saturation=1.08:gamma=1.02","clips":[{"video":"../raw files/a.mov","from":0.4,"to":2.47}, ...]}   video paths are relative to plan.json
# Makes f/00000.jpg... (30 a second), voice.wav (every clip at the same loudness, quiet clips cleaned) and a48.wav.
import json,re,shutil,subprocess,sys
from pathlib import Path
F=Path(sys.argv[1]).resolve(); P=json.loads(F.read_text(encoding='utf-8')); W=Path(sys.argv[2]); W.mkdir(parents=True,exist_ok=True); W=W.resolve(); T=W/'tmp'; T.mkdir(exist_ok=True); D=W/'f'
if D.exists(): shutil.rmtree(D)
D.mkdir(); go=lambda *a:subprocess.run([str(x) for x in a],check=True,capture_output=True,text=True); ff=['ffmpeg','-y','-v','error']; sdr={}; n=0; au=[]
def normal(v):       # phone HDR to normal colour, once per video
    if v in sdr: return sdr[v]
    if not v.exists(): sys.exit(f'video not found: {v}')
    t=go('ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=color_transfer','-of','csv=p=0',v).stdout.strip().strip(','); r=(v,'')
    if t in('arib-std-b67','smpte2084'):
        if sys.platform=='darwin':
            o=T/f'{len(sdr)}.mov'; o.unlink(missing_ok=True); go('avconvert','--preset','Preset1920x1080','--source',v,'--output',o); r=(o,'')
        else: r=(v,'colorspace=ispace=bt2020ncl:iprimaries=bt2020:itrc=bt2020-10:irange=tv:space=bt709:primaries=bt709:trc=bt709:range=tv:format=yuv420p10,eq=gamma=.86:contrast=.95:brightness=-.03:saturation=1.05,')
    sdr[v]=r; return r
def loud(f):
    m=re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-i',str(f),'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr); return float(m[-1]) if m else -70
for i,c in enumerate(P['clips']):
    v=(F.parent/c['video']).resolve(); src,fix=normal(v); a=round(c['from']*30)/30; k=round(c['to']*30)-round(c['from']*30); look=P.get('look','null')
    go(*ff,'-ss',f'{a:.5f}','-i',src,'-vf',f'fps=30,{fix}{look},scale=1080:1920:force_original_aspect_ratio=increase:out_color_matrix=bt601:out_range=pc,crop=1080:1920,format=yuvj420p','-frames:v',k,'-q:v','2','-start_number',n,D/'%05d.jpg')
    d=k/30; o=T/f'{i}.wav'; go(*ff,'-ss',f'{a:.5f}','-t',f'{d:.5f}','-i',v,'-vn','-ac','1','-ar','48000','-af',f'afade=t=in:d=0.02,afade=t=out:st={d-.03:.3f}:d=0.03,apad=whole_dur={d:.5f}',o); L=loud(o); x=o
    if L<-24 and L>-60:            # a far or soft voice: clean, then lift
        x=T/f'{i}c.wav'; go(*ff,'-i',o,'-af','highpass=f=110,afftdn=nr=16:nf=-48,equalizer=f=3000:t=q:w=1:g=3,acompressor=threshold=-34dB:ratio=3:attack=6:release=140',x)
    y=T/f'{i}v.wav'; g=0
    for _ in range(3):
        go(*ff,'-i',x,'-af',f'volume={g:.2f}dB,alimiter=limit=0.75:level=0',y); z=loud(y)
        if z<-60: break
        g+=-18.4-z
    print(f"clip {i+1}: reel {n/30:.2f} to {(n+k)/30:.2f}, voice was {L:.1f} LUFS, now {loud(y):.1f}"); n+=k; au.append((o,y))
have=len(list(D.glob('*.jpg')))
if have!=n: sys.exit(f'WARNING: expected {n} frames, got {have}. A clip end is probably past the end of its video.')
for name,j in (('a48',0),('voice',1)):
    l=T/'l.txt'; l.write_text(''.join(f"file '{p[j].as_posix()}'\n" for p in au)); go(*ff,'-f','concat','-safe','0','-i',l,'-c:a','pcm_s16le',W/f'{name}.wav')
go(*ff,'-i',W/'voice.wav','-ar','16000',W/'a.wav'); print(f'{n} frames, {n/30:.2f} s')
