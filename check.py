from film import *
import re
from pathlib import Path
video='output/Fetch.mp4'
def proc(*args):
 z=subprocess.run(args,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True);return z.stdout.decode(),z.stderr.decode()
data=json.loads(proc('ffprobe','-v','error','-show_streams','-of','json',video)[0])['streams']
v=next(a for a in data if a['codec_type']=='video');audio=next(a for a in data if a['codec_type']=='audio')
assert (v['width'],v['height'],v['pix_fmt'],v['codec_name'],v['r_frame_rate'],audio['codec_name'])==(1080,1920,'yuv420p','h264','30/1','aac')
assert abs(float(v['duration'])-T)<.05 and abs(float(audio['duration'])-T)<.06
assert all(0<=a['start']<a['end']<=T for a in words)
assert all(a['end']<=b['start']+.001 for a,b in zip(words,words[1:]))
assert sum(map(len,groups))==len(words)
assert max(font.getlength(' '.join(w['text'] for w in g)) for g in groups)<W*.9
def ts(t):
 ms=round(t*1000);return '%02d:%02d:%02d,%03d'%(ms//3600000,ms//60000%60,ms//1000%60,ms%1000)
Path('output/Fetch.srt').write_text(''.join(f"{i+1}\n{ts(g[0]['start'])} --> {ts(g[-1]['end'])}\n"+' '.join(w['text'] for w in g)+'\n\n' for i,g in enumerate(groups)))
_,s=proc('ffmpeg','-nostats','-xerror','-i',video,'-af','ebur128=peak=true','-f','null','-')
report=f"{v['nb_frames']} frames | {v['duration']} seconds | 1080 x 1920, 30 fps | H.264, AAC\nFull decode passed. {len(words)} aligned groups. {len(groups)} subtitle cues.\n"+s.split('Summary:')[-1].split('[out#')[0]
print(report);Path('output/QA.txt').write_text(report)
