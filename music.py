import numpy as np,wave,json,subprocess
from scipy.io import wavfile
from scipy.ndimage import maximum_filter1d,uniform_filter1d
S,y=wavfile.read('output/narration.wav');y=y.astype(float)/32768
beats=json.load(open('output/beats.json'));words=json.load(open('output/words.json'));st=[x['start'] for x in beats]
rng=np.random.default_rng(182);music=np.zeros_like(y);fx=music.copy()
def note(a,start,f,dur,vol,dec=4,slide=0,noise=0):
 j=int(S*start);q=a[j:j+int(S*dur)];t=np.arange(len(q))/S
 z=2*np.pi*(f*t+slide*t*t/2);env=np.minimum(1,t*140)*np.exp(-dec*t/dur)*np.minimum(1,(dur-t)*70)
 q+=vol*env*(np.sin(z)+.3*np.sin(2*z)+.12*np.sin(3.002*z)+noise*rng.normal(size=len(q)))
def hz(n):return 440*2**((n-69)/12)
for k,t in enumerate(np.arange(0,len(y)/S,.24)):
 if st[12]+1.1<t<st[13] or st[13]+2.1<t<st[14]:continue
 chord=[[50,57,62,65,69,76],[46,53,62,65,70,74],[53,60,65,69,72,77],[48,55,64,67,72,76]][(k//8)%4]
 if k%4==0:note(music,t,hz(chord[0]),.89,.085,3)
 if k%8 in [0,3,4,6,7]:note(music,t,hz(chord[[2,3,4,5,4,3,3,4][k%8]]),.54,.044)
 if k%4==2:note(music,t,140,.09,.017,5,-850,1.5)
 if k%8==0:
  for n in chord[1:4]:note(music,t,hz(n),1.88,.014,1.5)
for i in [0,3,7,11]:
 for f in [523,659,784]:note(fx,st[i]+.06,f,.81,.035,2,22,.08)
for i in [2,4,9,10,12,14]:
 for j in range(3):note(fx,st[i]+[.48,.75,.35,.42,.85,4.2][[2,4,9,10,12,14].index(i)]+.24*j,450+j*80,.12,.094/(1+j),4,-2500,.08)
for i in [6,8,13]:
 for n in [79,86]:note(fx,st[i]+.18+(n-79)*.032,hz(n),.87,.049,4)
for i in [1,9,11]:
 for j in range(8):note(fx,st[i]+.145*j,102,.071,.022,4,-300,1.3)
for j in range(2):note(fx,st[-1]+3.94+j*.16,700+300*j,.46,.06,3)
env=uniform_filter1d(maximum_filter1d(abs(y),size=4800),size=5400)
music*=1-.59*np.clip(env*8,0,1);music[-18000:]*=np.linspace(1,0,18000)
for a,n in [(music,'score'),(fx,'effects'),(np.tanh(y*2.1+music+fx),'raw')]:wavfile.write('output/'+n+'.wav',S,(np.clip(a,-1,1)*32767).astype('<i2'))
subprocess.run(['ffmpeg','-loglevel','error','-y','-i','output/raw.wav','-af','loudnorm=I=-14:TP=-2:LRA=5','-ar','48000','output/mix.wav'],check=True)
