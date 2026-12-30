# One command for YMConnects reels, on top of the sir-reels kit.  python ym.py <command> ...
#   new <folder> | transcribe <video> <workdir> | cut <plan.json> <workdir> | gaps <workdir> [seconds]
#   capture-live [/page ...] | capture-app <site code folder> | layers | storyboard <board.json> <out.html>
#   music <workdir> <music.json> | sheet <reel> <workdir> <seconds ...> | render <reel> <workdir> | check <reel> <workdir>
import os,shutil,subprocess,sys,tempfile
from pathlib import Path
K=Path(__file__).resolve().parent; HOME=Path(os.environ.get('REEL_HOME') or Path.home()/'.sir-reels'); PY=HOME/'venv'/('Scripts/python.exe' if os.name=='nt' else 'bin/python')
def run(*a,**k):
    r=subprocess.run([str(x) for x in a],env={**os.environ,'PYTHONUTF8':'1',**k.pop('env',{})},**k)
    if r.returncode: sys.exit(r.returncode)
py=lambda s,*a:run(PY,K/s,*a); node=lambda s,*a:run('node',s,*a)
def new(d):
    base=K.parent.parent/'sir-reels'/'kit'
    if not base.exists(): sys.exit('The sir-reels skill must be installed next to this one.')
    run(sys.executable,base/'reel.py','new',d); shutil.copytree(K,d,dirs_exist_ok=True,ignore=shutil.ignore_patterns('__pycache__')); print('YMConnects parts added')
def transcribe(v,w):
    w=Path(w); w.mkdir(parents=True,exist_ok=True); run('ffmpeg','-y','-v','error','-i',v,'-vn','-ac','1','-ar','16000',w/'a.wav'); py('transcribe.py',w/'a.wav',w/'words.json')
def app(repo):
    repo=Path(repo).expanduser().resolve(); front=repo/'frontend'
    if not (front/'node_modules').exists(): sys.exit(f'{front}/node_modules is missing. Ask the user to run npm install in their site folder first.')
    ref='origin/main' if subprocess.run(['git','-C',str(repo),'rev-parse','-q','--verify','origin/main'],capture_output=True).returncode==0 else 'HEAD'
    with tempfile.TemporaryDirectory() as t:       # a private copy of committed code only: no .env files, and the user's folder is not changed
        z=Path(t)/'s.zip'; run('git','-C',repo,'archive','--format=zip','-o',z,ref,'frontend'); shutil.unpack_archive(z,t); f=Path(t)/'frontend'
        for x in f.glob('.env*'): x.unlink()
        try: (f/'node_modules').symlink_to(front/'node_modules',target_is_directory=True)
        except OSError: shutil.copytree(front/'node_modules',f/'node_modules')
        run('node',front/'node_modules/vite/bin/vite.js','build','--outDir',Path(t)/'dist','--emptyOutDir','--logLevel','error',cwd=f,env={'VITE_SUPABASE_URL':'https://demo.invalid','VITE_SUPABASE_ANON_KEY':'demo','VITE_BACKEND_URL':'https://api.invalid'}); node('capture-app.mjs',Path(t)/'dist')
def sheet(r,w,*t):
    for f in Path(w).glob('still-*'): f.unlink()
    node('render-track.mjs',r,w,*t); c=min(len(t),7); run('ffmpeg','-y','-v','error','-framerate','1','-i',Path(w)/'still-%02d.jpg','-vf',f'scale=330:-1,tile={c}x{(len(t)+c-1)//c}:padding=6','-frames:v','1',Path(w)/'st.jpg')
C={'new':new,'transcribe':transcribe,'cut':lambda *a:py('cut.py',*a),'gaps':lambda *a:py('gaps.py',*a),'capture-live':lambda *a:node('capture-live.mjs',*a),'capture-app':app,'layers':lambda:node('layers.mjs','brand/logo-ymconnects.svg','brand'),
 'storyboard':lambda *a:py('storyboard.py',*a),'music':lambda w,j:py('music.py',Path(w)/'music.wav',j),'sheet':sheet,'render':lambda r,w:node('render-track.mjs',r,w),'check':lambda r,w:py('check.py',f'out/{r}.mp4',w,'0')}
if len(sys.argv)<2 or sys.argv[1] not in C: sys.exit('commands: '+', '.join(C))
C[sys.argv[1]](*sys.argv[2:])
