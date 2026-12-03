from cast import *
import os,sys,subprocess,json,random,wave,bisect
from PIL import ImageFont,ImageEnhance,ImageOps
from functools import lru_cache
W,H=1080,1920;S=W/720
beats=json.load(open('output/beats.json'));words=json.load(open('output/words.json'))
B=[v['start'] for v in beats]
with wave.open('output/narration.wav') as w:T=w.getnframes()/w.getframerate()
B.append(T)
groups=[]
for i in range(len(beats)):
 a=[v for v in words if B[i]<=v['start']<B[i+1]]
 while a:
  g=[a.pop(0)]
  while a and len(g)<3 and len(' '.join(v['text'] for v in g+[a[0]]))<=16 and not g[-1]['text'].endswith(('.',',','?','!')) and (len(g)<2 or len(g[-1]['text'])<4):g.append(a.pop(0))
  groups.append(g)
@lru_cache(None)
def plate(n,blur):
 a=Image.open('plates/'+n+'.png').convert('RGB').filter(ImageFilter.GaussianBlur(1.48+blur));a=ImageEnhance.Color(a).enhance(1.21)
 glow=a.filter(ImageFilter.GaussianBlur(19)).point(lambda v:max(0,v-162)*2)
 from PIL import ImageChops
 return ImageChops.screen(a,ImageEnhance.Brightness(glow).enhance(.24))
def cut(n,u,close=False):
 a=plate(n,4 if close else 0);w=a.width/(1.02+.112*u);x=(a.width-w)*(.5+.42*sin(4*u));y=(a.height-w*16/9)*.47
 return a.resize((W,H),Image.Resampling.BILINEAR,box=(x,y,x+w,y+w*16/9))
def cabin(t):
 im=Image.new('RGB',(W,H),'#ffdfad');d=ImageDraw.Draw(im)
 for y in range(0,1000,5):d.rectangle((0,y,W,y+5),(100+int(y*.15),167+int(y*.066),221))
 for j in range(3):
  for k in range(8):
   x=(k*470-t*(80+100*j))%3760-510;y=345+155*j+100*sin(k*4);c=['#8c9bb8','#576987','#28485d'][j]
   d.polygon([(x-440,1320),(x,y),(x+530,1320)],c);d.polygon([(x-440,1320),(x,y),(x+74,1320)],'#a9bcd5');d.polygon([(x-96,y+(1320-y)*.218),(x,y),(x+118,y+(1320-y)*.223),(x+16,y+112),(x-11,y+149)],'#fcf2e2')
 d.rectangle((0,970,W,H),'#e4ecff')
 for k in range(18):
  x=(k*150-t*905)%2700-180;h=290+180*sin(k*7.1)
  for j in range(3):
   y=1030-j*h*.19;r=h*(.32-.055*j);d.polygon([(x-r,y),(x,y-h*.56),(x+r,y)],'#214255');d.polygon([(x-r*.85,y-30),(x,y-h*.56),(x+r*.85,y-30)],'#ddefff')
 for w,c in [(121,'#2b1a27'),(101,'#ffb84a'),(91,'#803333'),(65,'#482231')]:d.rounded_rectangle((-12,80,W+12,1300),120,outline=c,width=w)
 d.rectangle((0,1290,W,H),'#672733');d.rectangle((0,1270,W,1317),'#e2a756')
 return im
rng=random.Random(32);flakes=[(rng.random()*720,rng.random()*1280,rng.uniform(1,4)) for _ in range(95)]
font=ImageFont.truetype('DejaVuSans-Bold.ttf',66)
def frame(t):
 i=bisect.bisect_right(B,t)-1;v=t-B[i];u=v/(B[i+1]-B[i]);r=lambda a,b:max(0,min(1,(u-a)/(b-a)))
 def ease(a,b):
  f=r(a,b);return f*f*(3-2*f)
 name=['platform','low','platform','night','night','platform','night','platform','low','high','platform','platform','high','platform','blue'][i]
 if i==0 and .34<u<.7:name='wide'
 if i==3 and u<.52:name='platform'
 if i==6 and u>.3:name='blue'
 if i==8 and u<.47:name='platform'
 if i==9 and u<.37:name='platform'
 if i==13 and u>.53:name='low'
 if i==14 and u>.52:name='platform'
 inside=(i==7 and u>.32) or (i==11 and u<.69) or (i==0 and .34<u<.7)
 im=cabin(t) if inside else cut(name,u,(i==5 and u>.62) or i==6 or (i==13 and u>.53) or (i==0 and u<.34))
 def D(x,y,z,*a,**kw):return tuple(v/S for v in dog(im,x*S,y*S,z*S,t,*a,**kw))
 def M(x,y,z,*a,**kw):return tuple(v/S for v in man(im,x*S,y*S,z*S,t,*a,**kw))
 def F(x,y,z,*a):ball(im,x*S,y*S,z*S,*a)
 def toss(a,b,f,h=120,z=33,mark=True):F(a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f-4*h*f*(1-f),z,mark)
 if i==0:
  if u<.34:D(325,877,2.83+.5*u,False,0,.3,True)
  elif inside:
   M(465,1130,2.04,'shock',.35);F(228,705+sin(12*t)*8,68)
  else:D(248,842,1.38,False,0,1,True);M(498,830,1.41,'smile',.65)
 elif i==1:
  M(517,842,1.52,'smile',ease(.6,1));D(-151+402*ease(.18,.95),853,1.45,False,1-r(.84,.97),.6,True)
 elif i==2:
  h=M(541,843,1.74,'doubt',1-.55*ease(.52,.86));m=D(236-435*ease(.65,1),864,1.54,False,r(.63,.75),.4,flip=1 if u<.65 else -1)
  toss(m,h,ease(.16,.47),66,34,False)
 elif i==3:
  if u<.52:M(356,1100,2.15,'doubt',.2)
  else:D(-60+430*ease(.52,.98),838,1.81,False,1,1)
 elif i==4:
  D(207,831,1.64,False,0,-.4);F(499,776-abs(sin(10*v))*70*(1-u),51)
 elif i==5:
  if u<.62:
   h=M(405,1063,2.15,'doubt',.18);F(*h,53)
  else:
   F(352,567,183,u>.804)
   p=Pen(im,0,0,S);x=356+63*cos(27*v);y=559+63*sin(27*v);x+=450*ease(.82,.96);p.l([(x,y),(x+248,y-255)],ink,36);p.l([(x+26,y-26),(x+246,y-253)],'#416a90',23)
 elif i==6:
  if u<.3:M(365,1092,2.26,'shock')
  else:
   F(355,557,163+49*ease(.51,.73),True,u>.57)
   if u>.63:
    p=Pen(im,0,0,S);p.arc(354,666,97,48,-90,int(-89+360*r(.63,.81)),'#ff422d',8)
 elif i==7:
  if inside:
   h=M(388,1010+5*sin(21*t),2.12,'doubt',.1);F(*h,48,True)
  else:M(398,817,1.28,'doubt')
 elif i==8:
  if u<.47:M(438,1009,1.93,'shock',.27)
  else:D(405,851,1.25+1.21*ease(.47,.85),True,0,1,flip=-1)
 elif i==9:
  if u<.37:
   m=D(432,833-95*sin(pi*r(0,.37)),2,True,0,.4,flip=-1);toss((-48,507),m,ease(0,.21),90,43)
  else:
   a=2*pi*r(.37,1);D(351+224*sin(a),687+134*cos(a),1.05+.32*cos(a),True,1,0,True,True,1 if cos(a)>0 else -1)
 elif i==10:
  m=D(531,848,1.51,True,0,.2,flip=-1);h=M(175,829,1.4,'shock',1,1);toss(m,h,ease(.14,.5),83)
 elif i==11:
  if inside:M(483,1035,2.05,'smile');D(230,801,1.44,True,0,1,True,True)
  else:D(173,822,1.18,False,0,1);D(640-111*ease(.69,1),822,1.19,True,1,0,True,True,-1);M(376,744,1.24,'smile')
 elif i in [12,13,14]:
  if i==13 and u>.53:
   M(360,1125,2.41,'shock',.12)
   p=Pen(im,0,0,S)
   for j in range(3):p.l([(558+j*9,341+j*42),(607+j*11,297+j*54)],gold,11)
  else:
   q=ease(.03,.37) if i==12 else 1 if i==13 else 1-ease(.45,.68)
   h=M(421,735,1.33,'smile' if i==12 else 'shock' if i==13 or u<.52 else 'laugh',q)
   look=0 if i==12 else ease(.12,.33) if i==13 else 1
   for j in range(2):D(164+390*j,848,1.17,bool(j),0,look,flip=1-2*j)
   if i==12:toss(h,(360,820),ease(.18,.39),10,28)
   elif i==13:F(360,820,28,True)
   elif u<.75:toss((360,820),h,ease(.42,.66),22,28)
   else:
    f=ease(.75,1);F(h[0]+(360-h[0])*f,h[1]-325*sin(pi*f),27+365*f**4,True)
 d=ImageDraw.Draw(im,'RGBA')
 if not inside:
  for x,y,z in flakes:
   x=((x+t*z*11+13*sin(t+y))%720)*S;y=((y+t*z*23)%1280)*S;d.ellipse((x-z,y-z,x+z,y+z),(255,255,255,166))
 g=next((g for g in reversed(groups) if t>=g[0]['start']-.055),None)
 if g and t<g[-1]['end']+.21:
  label=' '.join(a['text'] for a in g);x=W/2-font.getlength(label)/2
  for a in g:
   c='#ffdb4d' if a['start']-.055<=t<=a['end']+.024 and len(a['text'])>3 else 'white'
   d.text((x,1356),a['text'],font=font,anchor='ls',fill=c,stroke_width=8,stroke_fill='#151320');x+=font.getlength(a['text']+' ')
 return im
if __name__=='__main__':
 if 'preview' in sys.argv:
  sheet=Image.new('RGB',(6*198,4*352))
  for j,t in enumerate([.5,2.4,4,7.8,9.6,12,14,16,19,21.6,24.9,26,28,31.9,33.3,34.4,37,39,41,44,46.7,48,52.5,53.8]):
   sheet.paste(frame(t*T/54.15).resize((198,352)),(198*(j%6),352*(j//6)))
  sheet.save('output/Preview.jpg',quality=93)
 else:
  p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i','output/mix.wav','-c:v','libx264','-preset','veryfast','-threads','4','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','output/Fetch.mp4'],stdin=subprocess.PIPE)
  for i in range(ceil(T*30)):
   p.stdin.write(frame(i/30).tobytes())
   if i%150==0:print(i,flush=True)
  p.stdin.close();assert p.wait()==0
