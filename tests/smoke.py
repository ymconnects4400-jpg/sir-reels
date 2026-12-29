# Full test with a made-up video (a public-domain NASA portrait, no private footage).  python tests/smoke.py <empty folder>
import json,os,platform,subprocess,sys,shutil
from pathlib import Path
R=Path(__file__).resolve().parent.parent; T=Path(sys.argv[1]).resolve()/'my reel test'; T.mkdir(parents=True,exist_ok=True)   # space in the name on purpose
E={**os.environ,'REEL_MODEL':'tiny','PYTHONUTF8':'0'}
def go(*a,**k): print('>',*a[-6:],flush=True); r=subprocess.run([str(x) for x in a],env=E,**k); assert r.returncode==k.get('want',0),a
kit=R/'skills/sir-reels/kit/reel.py'; go(sys.executable,kit,'setup')
from urllib.request import urlretrieve
urlretrieve('https://raw.githubusercontent.com/scikit-image/scikit-image/v0.24.0/skimage/data/astronaut.png',T/'face.png')
if platform.system()=='Windows': subprocess.run(['powershell','-c',f"Add-Type -AssemblyName System.Speech;$s=New-Object System.Speech.Synthesis.SpeechSynthesizer;$s.SetOutputToWaveFile('{T/'v.wav'}');$s.Speak('Friends, expired goods are a loss. Goods and services tax credit is also a loss for the factory.')"],check=True)
else: subprocess.run(['say','-o',str(T/'v.wav'),'--data-format=LEI16@22050','Friends, expired goods are a loss. Goods and services tax credit is also a loss for the factory.'],check=True)
# tagged as iPhone-style HDR so that conversion is tested too
go('ffmpeg','-y','-loglevel','error','-loop','1','-i',T/'face.png','-i',T/'v.wav','-t','5','-r','30','-vf',"scale=1200:1200,zoompan=z='1.05+0.03*sin(on/12)':x='40+20*sin(on/9)':d=1:s=1080x1080:fps=30,pad=1080:1920:0:840:gray,format=yuv420p10le",'-c:v','libx265','-x265-params','log-level=error:colorprim=bt2020:transfer=arib-std-b67:colormatrix=bt2020nc','-tag:v','hvc1','-c:a','aac',T/'in.mov')
go(sys.executable,kit,'new',T/'p'); P=T/'p'; reel=lambda *a:go(sys.executable,'reel.py',*a,cwd=P)
reel('prepare',T/'in.mov',T/'w'); reel('transcribe',T/'w'); reel('retakes',T/'w')
go('ffmpeg','-y','-loglevel','error','-f','lavfi','-i','color=white:s=600x600','-vf',"drawbox=150:150:300:300:0x1650C4:fill",'-frames:v','1',T/'pic.png'); reel('add-image',T/'pic.png','box')
s=(P/'reels/_template.js').read_text(encoding='utf-8'); s=s.replace("name: '_template'","name: 'smoke'").replace("end: 5 }","end: 4.6 }").replace("tile('chips', 200, 560, u, 2.7, { label: 'Chips' })","photo('box', 200, 560, u, 2.7, { label: 'Chips', s: .7 })"); assert "photo('box'" in s; (P/'reels/smoke.js').write_text(s,encoding='utf-8')
reel('steady',T/'w','20','60'); reel('sheet','smoke',T/'w','hook:1.2','main:4'); reel('render','smoke',T/'w'); reel('check','smoke',T/'w','0.3')
n=[len(list((T/'w'/x).glob('*.*g'))) for x in 'fms']; assert n[0]>=145 and len(set(n))==1,n
L=json.loads((P/'out/smoke.json').read_text()); assert len(L['log'])>20
print('ALL STEPS PASSED on',platform.platform())
