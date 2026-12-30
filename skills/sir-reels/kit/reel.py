# One command for everything, same on Windows and Mac:  python reel.py <command> ...
#   setup | folders <main folder> | storyboard <board.json> <out.html> | new <folder> | prepare <video> <workdir> [start] [length] | transcribe <workdir> | retakes <workdir>
#   add-image <file> <name> | steady <workdir> <first frame> <last frame> | sheet <reel> <workdir> scene:seconds ... | render <reel> <workdir> | check <reel> <workdir> <clip start>
import json,os,shutil,subprocess,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent)); from common import *
K=Path(__file__).resolve().parent; ENV={**os.environ,'PYTHONUTF8':'1','REEL_HOME':str(HOME)}
try: sys.stdout.reconfigure(encoding='utf-8')
except Exception: pass
def run(*a,**k):
    r=subprocess.run([str(x) for x in a],env=ENV,**k)
    if r.returncode: sys.exit(r.returncode)
def py(s,*a): run(PY,K/s,*a)
def out(*a):
    try: return subprocess.run([str(x) for x in a],capture_output=True,text=True).stdout.strip()
    except OSError: return ''
def setup():
    miss=[]
    def need(n,ok,how): print(('ok       ' if ok else 'MISSING  ')+n+('' if ok else '  ->  '+how)); ok or miss.append(n)
    need('Windows or Mac',WIN or platform.system()=='Darwin','Linux has not been tried')
    need('Python 3.9 or newer',sys.version_info>=(3,9),'winget install Python.Python.3.12' if WIN else 'brew install python')
    v=out('node','-p','process.versions.node.split(".")[0]') if shutil.which('node') else ''; need('Node 20 or newer',v.isdigit() and int(v)>=20,'winget install OpenJS.NodeJS.LTS' if WIN else 'brew install node')
    need('ffmpeg',bool(shutil.which('ffmpeg') and shutil.which('ffprobe')),'winget install Gyan.FFmpeg' if WIN else 'brew install ffmpeg')
    if WIN: b=[Path(os.environ.get(e,''))/p for e in('PROGRAMFILES','PROGRAMFILES(X86)','LOCALAPPDATA') for p in('Google/Chrome/Application/chrome.exe','Microsoft/Edge/Application/msedge.exe')]
    else: b=[Path('/Applications/Google Chrome.app')]
    need('Chrome'+(' or Edge' if WIN else ''),bool(os.environ.get('CHROME')) or any(x.exists() for x in b),'https://www.google.com/chrome')
    if APPLE: need('Xcode command line tools',bool(shutil.which('swiftc') and out('xcode-select','-p')),'xcode-select --install')
    if miss: sys.exit('\nInstall what is missing, open a NEW terminal or Claude session, then run setup again.')
    HOME.mkdir(parents=True,exist_ok=True); mods='import faster_whisper,numpy,PIL'+('' if APPLE else ',cv2,onnxruntime')
    if not PY.exists():
        old=Path.home()/'reel-tools/venv/bin/python'
        if old.exists() and subprocess.run([str(old),'-c',mods],capture_output=True).returncode==0: (HOME/'venv').symlink_to(old.parent.parent)
        else: run(sys.executable,'-m','venv',HOME/'venv')
    if subprocess.run([str(PY),'-c',mods],capture_output=True).returncode: run(PY,'-m','pip','install','-q','--disable-pip-version-check','faster-whisper','numpy','pillow',*([] if APPLE else ['opencv-python-headless','onnxruntime']))
    if not APPLE: [model(n) for n in MODELS]
    r=HOME/'my-rules.md'
    if not r.exists(): r.write_text('# My reel rules, feedback and results\nPrivate to this computer. Newer rules here win over the shared PLAYBOOK.md.\n\n## My rules\n\n## Results\n| Reel | Length | Hook | Skip rate | Avg watch time | Sends / reach | Likes / reach | Saves | Follows | Lesson |\n|---|---|---|---|---|---|---|---|---|---|\n\n## Feedback log\n',encoding='utf-8')
    print('ok       Python tools\n\nReady. The first transcription downloads the speech model once (about 3 GB).')
SUB=('raw files','references','sound effects','exported files')
def folders(d):
    d=Path(d).expanduser()
    if not d.is_dir(): sys.exit(f'{d} is not a folder. Ask the user to connect one.')
    have={x.name.lower():x for x in d.iterdir() if x.is_dir()}
    for n in SUB:
        f=have.get(n); new=f is None
        if new: f=d/n; f.mkdir()
        k=[x.name for x in sorted(f.iterdir()) if not x.name.startswith('.')]; print(('made   ' if new else 'found  ')+f.name+': '+(', '.join(k[:12])+(f' and {len(k)-12} more' if len(k)>12 else '') if k else 'empty'))
def new(d):
    d=Path(d); (d/'reels').exists() and sys.exit(f'{d} already has a reel project')
    shutil.copytree(K,d,dirs_exist_ok=True,ignore=shutil.ignore_patterns('node_modules','out','__pycache__')); run(shutil.which('npm'),'ci','--silent',cwd=d); print('project ready in',d.resolve())
def sheet(r,w,*t):
    for f in Path(w).glob('still-*'): f.unlink()
    run('node','render-voice.mjs',r,w,*t); c=min(len(t),6)
    run('ffmpeg','-y','-loglevel','error','-framerate','1','-i',Path(w)/'still-%02d.jpg','-vf',f'scale=330:-1,tile={c}x{(len(t)+c-1)//c}:padding=6','-frames:v','1',Path(w)/'st.jpg')
C={'setup':setup,'folders':folders,'storyboard':lambda *a:py('storyboard.py',*a),'new':new,'prepare':lambda *a:py('prepare.py',*a),'transcribe':lambda w:py('transcribe.py',Path(w)/'a.wav',Path(w)/'words.json'),'retakes':lambda w:py('retakes.py',Path(w)/'words.json'),
 'add-image':lambda *a:py('add_image.py',*a),'steady':lambda *a:py('steady.py',*a),'sheet':sheet,'render':lambda r,w:run('node','render-voice.mjs',r,w),'check':lambda r,w,s:py('check.py',f'out/{r}.mp4',w,s)}
if len(sys.argv)<2 or sys.argv[1] not in C: sys.exit('commands: '+', '.join(C))
C[sys.argv[1]](*sys.argv[2:])
