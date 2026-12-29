import json,os,sys
from faster_whisper import WhisperModel
HOME=os.environ.get('REEL_HOME',os.path.expanduser('~/.sir-reels'))
MODEL=os.environ.get('REEL_MODEL') or (HOME+'/large-v3' if os.path.exists(HOME+'/large-v3') else 'large-v3')   # downloads once (about 3 GB)
m=WhisperModel(MODEL,device='cpu',compute_type='int8',cpu_threads=min(10,os.cpu_count() or 4))
import wave,numpy as np
with wave.open(sys.argv[1]) as w: audio=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768     # a.wav is 16 kHz mono; read here because some PyAV versions break Whisper's own reader
seg,info=m.transcribe(audio,language='hi',word_timestamps=True,beam_size=1,condition_on_previous_text=False,initial_prompt='CA, GST, Income Tax, ITC, FMCG, notice, return, input tax credit, students.')
out=[]
for s in seg:
    print(f'{s.start:.2f}-{s.end:.2f} {s.text}',flush=True)
    out.append(dict(s=s.start,e=s.end,t=s.text,w=[(round(w.start,2),round(w.end,2),w.word,round(w.probability,2)) for w in s.words]))
json.dump(out,open(sys.argv[2],'w',encoding='utf-8'),ensure_ascii=False)
