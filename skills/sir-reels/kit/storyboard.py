# Makes a detailed storyboard page.  python reel.py storyboard <board.json> <out.html>
# board.json: {"title","intro","scenes":[{"name","time","say","see","move","sound","why","pics":["frame.jpg", ...],"labels":["0:01", ...]}]}
# pics are paths relative to board.json: frames of the video, website captures, or stills from `sheet`.
import base64,html,json,subprocess,sys
from pathlib import Path
F=Path(sys.argv[1]).resolve(); B=json.loads(F.read_text(encoding='utf-8')); e=html.escape; rows=''; n=0
def pic(p):
    p=F.parent/p
    if not p.exists(): sys.exit(f'picture not found: {p}')
    return base64.b64encode(subprocess.run(['ffmpeg','-v','error','-i',str(p),'-vf','scale=400:-2','-frames:v','1','-q:v','4','-f','mjpeg','-'],capture_output=True,check=True).stdout).decode()
for k,s in enumerate(B['scenes'],1):
    miss=[x for x in ('name','time','say','see','move','sound') if not s.get(x)]
    if miss: sys.exit(f'scene {k} is not detailed enough, add: '+', '.join(miss))
    L=s.get('labels',[]); im=''
    for i,p in enumerate(s.get('pics',[])): im+=f'<figure><img alt="Scene {k}" src="data:image/jpeg;base64,{pic(p)}"><figcaption>{e(L[i]) if i<len(L) else ""}</figcaption></figure>'; n+=1
    d=''.join(f'<dt>{a}</dt><dd>{e(s[b])}</dd>' for a,b in (('Sir says','say'),('You see','see'),('How it moves','move'),('Music and sound','sound'),('Why','why')) if s.get(b))
    rows+=f'<section><header><b>{k}</b><h2>{e(s["name"])}</h2><span>{e(s["time"])}</span></header><div class="row"><div class="pics">{im or "<p>Picture comes after approval.</p>"}</div><dl>{d}</dl></div></section>'
Path(sys.argv[2]).write_text(f'''<!DOCTYPE html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(B['title'])}</title><style>
*{{box-sizing:border-box;margin:0}}body{{font:16px/1.55 Manrope,"Kohinoor Devanagari","Nirmala UI",system-ui,sans-serif;color:#04122F;background:#F8FBFF}}main{{max-width:1080px;margin:auto;padding:36px 20px 70px}}h1{{font-size:32px;line-height:1.2;color:#0B3D91}}.in{{margin:10px 0 6px;max-width:720px;color:#434c61}}
section{{background:#fff;border:1px solid #DDEAF5;border-radius:18px;padding:20px;margin-top:20px}}header{{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin-bottom:16px}}header b{{background:#1650C4;color:#fff;border-radius:50%;width:34px;height:34px;display:grid;place-items:center}}h2{{font-size:20px;flex:1;min-width:180px}}header span{{color:#0B3D91;background:#EAF2FD;border-radius:20px;padding:4px 14px;font-weight:700}}
.row{{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:24px}}.pics{{display:flex;gap:12px;align-items:flex-start;color:#565D6F}}figure{{flex:1;min-width:0;max-width:200px}}img{{width:100%;display:block;border-radius:12px;border:1px solid #DDEAF5}}figcaption{{text-align:center;font-size:13px;color:#565D6F;margin-top:4px}}dt{{font-weight:800;color:#0B3D91;font-size:14px}}dd{{margin:0 0 12px}}@media(max-width:760px){{.row{{grid-template-columns:minmax(0,1fr)}}h1{{font-size:26px}}}}
</style><main><h1>{e(B['title'])}</h1><p class="in">{e(B.get('intro',''))}</p>{rows}</main></html>''',encoding='utf-8'); print(len(B['scenes']),'scenes,',n,'pictures ->',sys.argv[2])
