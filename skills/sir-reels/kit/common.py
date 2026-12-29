# Shared settings for Windows and Mac.
import hashlib,os,platform,sys,urllib.request
from pathlib import Path
HOME=Path(os.environ.get('REEL_HOME') or Path.home()/'.sir-reels'); WIN=platform.system()=='Windows'
APPLE=platform.system()=='Darwin' and os.environ.get('REEL_ENGINE')!='portable'      # Apple's own person detection on a Mac, free models elsewhere
PY=HOME/'venv'/('Scripts/python.exe' if WIN else 'bin/python')
HF='https://huggingface.co/'
MODELS={ # name: (address pinned to one version, sha256)
 'modnet.onnx':(HF+'Xenova/modnet/resolve/fa2fa546052fba4c08921230a26cc69a333fca12/onnx/model.onnx','07c308cf0fc7e6e8b2065a12ed7fc07e1de8febb7dc7839d7b7f15dd66584df9'),
 'yunet.onnx':(HF+'opencv/face_detection_yunet/resolve/3cc26e7f1014a5ee5d74a42acee58bafc9d0a310/face_detection_yunet_2023mar.onnx','8f2383e4dd3cfbb4553ea8718107fc0423210dc964f9f4280604804ed2552fa4')}
def model(n):
    url,sha=MODELS[n]; p=HOME/'models'/n
    if not p.exists():
        p.parent.mkdir(parents=True,exist_ok=True); print('downloading',n,flush=True); t=p.with_suffix('.part'); urllib.request.urlretrieve(url,t)
        if hashlib.sha256(t.read_bytes()).hexdigest()!=sha: t.unlink(); sys.exit(f'{n}: download did not match, try again')
        t.replace(p)
    return str(p)
