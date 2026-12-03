import sys,subprocess,os,shutil
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
def go(*args):subprocess.run(list(args),check=True)
def py(*args):go(sys.executable,*args)
if not shutil.which('ffmpeg') or not shutil.which('ffprobe'):raise SystemExit('Install FFmpeg with ffprobe on PATH.')
flags=sys.argv[1:]
if '--sets' in flags:
 for p in Path('plates').glob('*.png'):p.unlink()
 go('blender','-b','--python-exit-code','1','-P','world.py')
if '--voice' in flags or not Path('output/narration.wav').exists():py('voice.py','story.json','output')
py('music.py');py('film.py','preview')
if '--preview' not in flags:
 py('film.py');py('check.py')
