from PIL import Image,ImageDraw,ImageFilter
from math import *
ink='#201b27';white='#fffaf0';gold='#ffbe38'
class Pen:
 def __init__(s,im,x,y,z,flip=1):s.d=ImageDraw.Draw(im);s.x=x;s.y=y;s.z=z;s.f=flip
 def p(s,x,y):return round(s.x+s.z*x*s.f),round(s.y+s.z*y)
 def e(s,x,y,a,b,c,w=0,o=ink):
  x,y=s.p(x,y);a,b=round(a*s.z),round(b*s.z);s.d.ellipse((x-a,y-b,x+a,y+b),c,o if w else None,max(1,round(w*s.z)))
 def l(s,P,c=ink,w=5):
  s.d.line([s.p(*p) for p in P],c,max(1,round(w*s.z)),joint='curve')
  for p in [P[0],P[-1]]:s.e(*p,w/2,w/2,c)
 def poly(s,P,c,w=4):
  s.d.polygon([s.p(*p) for p in P],c)
  if w:s.l(P+[P[0]],ink,w)
 def arc(s,x,y,r,h,a,b,c=ink,w=4):s.l([(x+r*cos(radians(i)),y+h*sin(radians(i))) for i in range(a,b+1,4)],c,w)
def shadow(im,x,y,w):
 a=Image.new('RGBA',(360,80));ImageDraw.Draw(a).ellipse((29,21,330,60),(21,19,45,122));a=a.filter(ImageFilter.GaussianBlur(9)).resize((int(w*2.4),int(w*.55)));im.paste(a,(int(x-a.width/2),int(y-a.height/2)),a)
def ball(im,x,y,r,star=False,bites=False):
 p=Pen(im,x,y,r/50);p.e(0,0,50,50,'#78971b',4);p.e(-3,-6,44,40,'#c7ef27');p.e(-11,-18,29,21,'#def84d');p.arc(-48,0,24,43,-52,52,white,4);p.arc(48,0,24,43,128,232,white,4)
 if star:p.poly([(sin(i*pi/5)*(22 if i%2==0 else 10),-cos(i*pi/5)*(22 if i%2==0 else 10)) for i in range(10)],ink,0)
 if bites:
  for i in range(4):p.e(-16+i*10,25+sin(i)*4,2.5,4,'#657320')
def dog(im,x,y,z,t,other=False,walk=0,look=0,carry=False,star=False,flip=1):
 shadow(im,x,y,90*z);p=Pen(im,x,y,z,flip);a=sin(t*16);b=abs(a)*8*walk+sin(t*5)*2
 fur,shade,scarf=('#52465c','#322739','#ff4863') if other else ('#ed8a29','#a94620','#009eac')
 tail=[(-66,-55-b),(-101,-65-b),(-120+14*sin(12*t),-101+15*cos(12*t))]
 p.l(tail,ink,26);p.l(tail,fur,18);p.l(tail[-2:],white,14)
 for i,u in enumerate([-67,-42,13,35]):
  dx=walk*a*17*(-1)**i;yy=-9-abs(dx)*.43
  p.l([(u,-42-b),(u+dx,yy)],ink,22);p.l([(u,-42-b),(u+dx,yy)],fur,14);p.e(u+dx+3,yy,14,9,white,3)
 p.e(-21,-56-b,72,40,fur,5);p.e(-8,-43-b,47,22,white)
 p.l([(-16,-84-b),(-52,-87-b),(-81,-78-b+sin(t*9)*7)],ink,21);p.l([(-16,-84-b),(-52,-87-b),(-81,-78-b+sin(t*9)*7)],scarf,14)
 p.e(20,-79-b,47,15,scarf,4);p.e(23,-66-b,10,10,gold,3)
 p.y-=z*(b+look*10);p.x+=z*flip*(3*sin(4*t))
 for u in [-1,1]:
  X=22+u*39
  if other:p.e(X+u*14,-132,24,46,shade,5)
  else:
   p.poly([(X-u*22,-157),(X+u*14,-204+4*sin(8*t+u)),(X+u*17,-128)],fur,5);p.poly([(X-u*11,-156),(X+u*10,-188),(X+u*10,-146)],'#ffb99e',0)
 p.e(22,-128,61,55,fur,5);p.e(25,-115,51,35,white);p.e(26,-141,15,36,white)
 for u in [-1,1]:
  X=27+u*25;Y=-134-look*7
  if (t+other*.45)%2.83<.105:p.arc(X,Y,8,5,188,352,ink,4)
  else:
   p.e(X,Y,7,10,ink);p.e(X+2,Y-4,2,3,white)
  p.l([(X-6,Y-16-u*3),(X+6,Y-16+u*3)],ink,3)
  p.e(X+u*10,-115,7,3,'#f7ac91')
 p.e(34,-103,11,12,ink);p.e(34,-99,7,7,'#f46b78');p.e(34,-114,21,11,white);p.e(34,-118,11,7,ink)
 p.arc(26,-111,8,6,0,148,ink,2);p.arc(42,-111,8,6,32,180,ink,2)
 mouth=p.p(36,-95)
 if carry:ball(im,*mouth,23*z,star)
 return mouth
def man(im,x,y,z,t,mood='smile',reach=0,side=-1):
 shadow(im,x,y,78*z);p=Pen(im,x,y,z,side);b=3*sin(4*t);q=reach
 for u in [-1,1]:
  p.l([(u*20,-128),(u*24+7*q,-61),(u*29,-9)],ink,9);p.e(u*30+5,-8,18,8,ink)
 p.y+=b*z
 p.l([(-38,-211),(-68,-168),(-47,-140)],ink,8)
 p.poly([(-42,-223),(41,-223),(51,-129),(31,-114),(-34,-114),(-49,-129)],'#125686',6)
 p.poly([(-42,-216),(-12,-185),(-12,-124),(-44,-132)],'#16385b',0)
 p.l([(-44,-131),(45,-131)],gold,4);p.l([(1,-199),(1,-132)],ink,3)
 for j in range(3):
  for u in [-1,1]:p.e(u*11,-184+j*19,4,4,gold,1)
 p.l([(43,-208),(62+15*q,-163+18*q),(53+45*q,-135+49*q)],ink,9)
 hand=p.p(53+45*q,-135+49*q);p.e(53+45*q,-135+49*q,13,13,white,4)
 p.l([(-32,-218),(-54,-184),(-59,-152+4*sin(5*t))],ink,24);p.l([(-32,-218),(-54,-184),(-59,-152+4*sin(5*t))],'#dc313c',16)
 p.e(0,-217,49,15,'#dc313c',5);p.x+=z*side*(q*13+3*sin(t*3));p.y+=z*q*9
 p.e(0,-279,72,70,'#dfd4ca',6);p.e(3,-284,65,63,white)
 for u in [-1,1]:
  X=9+u*26;Y=-277
  if t%3.1<.12 or mood=='laugh':p.arc(X,Y,10,8,185,353,ink,5)
  elif mood in ('shock','idea'):
   p.e(X,Y,16,18,white,3);p.e(X+3,Y+4,5,7,ink)
  else:p.e(X+3,Y+4,5,10,ink)
  h=-298-(mood=='shock')*8-(mood=='doubt' and u==1)*10
  k=6 if mood=='doubt' else -3
  p.l([(X-12,h-u*k),(X+10,h+u*k)],ink,5);p.e(X+u*11,-257,10,4,'#ffbaa1')
 if mood=='shock':p.e(10,-241,9,12,ink)
 elif mood=='doubt':p.arc(9,-233,18,10,202,338,ink,4)
 elif mood=='laugh':p.e(10,-245,22,15,ink);p.e(10,-239,14,6,'#f87179')
 else:p.arc(10,-254,21,15,20,160,ink,5)
 p.e(0,-349,84,34,'#15507d',6);p.poly([(-69,-354),(68,-354),(62,-318),(-62,-318)],'#17324e',5);p.l([(-60,-328),(60,-328)],gold,6);p.e(9,-318,69,10,ink);p.e(5,-347,15,16,gold,4);p.l([(-4,-347),(14,-347)],ink,3)
 return hand
