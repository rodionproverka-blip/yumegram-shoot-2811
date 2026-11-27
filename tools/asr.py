from pathlib import Path
from faster_whisper import WhisperModel
import json
root=Path(__file__).resolve().parents[1];model=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=6)
for key,name in [('a','video_2026-11-27_17-59-27.mp4'),('b','video_2026-11-27_17-46-46.mp4')]:
 rows=[]
 segments,_=model.transcribe(str(Path('/Users/qerg/Downloads')/name),language='ru',beam_size=5,vad_filter=True)
 for s in segments:
  rows.append(dict(start=s.start,end=s.end,text=s.text));print(key,round(s.start,1),s.text,flush=True)
 (root/'sources/text'/f'{key}.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
