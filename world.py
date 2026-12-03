import bpy as b,random,math,os
from mathutils import Vector
from math import pi,sin,cos
random.seed(5);R=random.uniform
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.render.engine='CYCLES';s.cycles.samples=7;s.cycles.use_denoising=False;s.cycles.max_bounces=3
s.render.resolution_x=864;s.render.resolution_y=1536;s.render.resolution_percentage=100
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
s.world=b.data.worlds.new('Alpine');s.world.use_nodes=True;bg=s.world.node_tree.nodes['Background']
mats={}
def mat(c):
 if c not in mats:
  m=b.data.materials.new(c);m.use_nodes=True;n=m.node_tree.nodes.get('Principled BSDF');co=[(int(c[i:i+2],16)/255)**2.2 for i in (0,2,4)]+[1];n.inputs['Base Color'].default_value=co;n.inputs['Roughness'].default_value=.37
  if c==lit:n.inputs['Emission Color'].default_value=co;n.inputs['Emission Strength'].default_value=5
  if c in [gold,iron]:n.inputs['Metallic'].default_value=.65
  mats[c]=m
 return mats[c]
snow='e0edff';iron='233042';gold='e7a541';lit='ffb757';red='af2435';wood='814433';pine='184955'
cache={}
def obj(p,d,c,k='box',a=(0,0,0),bev=0):
 key=k,c,d,bev
 if key not in cache:
  import bmesh
  bm=bmesh.new()
  if k=='box':bmesh.ops.create_cube(bm,size=1)
  else:bmesh.ops.create_cone(bm,cap_ends=True,segments=12 if k=='cone' else 32,radius1=.5,radius2=0 if k=='cone' else .5,depth=1)
  mesh=b.data.meshes.new(k);bm.to_mesh(mesh);bm.free()
  o=b.data.objects.new(k,mesh);s.collection.objects.link(o)
  for v in mesh.vertices:v.co=Vector([x*y for x,y in zip(v.co,d)])
  mesh.materials.append(mat(c));cache[key]=mesh
 else:o=b.data.objects.new(k,cache[key]);s.collection.objects.link(o)
 o.location=p;o.rotation_euler=a
 if bev:q=o.modifiers.new('Soft edges','BEVEL');q.width=bev;q.segments=2
 return o
def box(x,y,z,w,l,h,c,v=0):return obj((x,y,z),(w,l,h),c,bev=v)
def cyl(x,y,z,w,h,c,a=(0,0,0)):return obj((x,y,z),(w,w,h),c,'tube',a,.012)
def bulb(x,y,z,e):
 l=b.data.lights.new('Amber','POINT');l.energy=e;l.color=(1,.44,.12);l.shadow_soft_size=.45;o=b.data.objects.new('Lamp',l);s.collection.objects.link(o);o.location=(x,y,z)
box(0,0,-.72,250,250,.4,snow);box(4,0,-.31,8,80,.56,'586278');box(4,0,-.04,8,80,.1,snow,.04)
for y in range(-38,39):
 box(.22,y,.02,.39,.985,.04,'efbb56',.01)
 for j in [0,.5]:box(-2.05,y+j,-.45,2.65,.26,.14,wood)
for x in [-2.88,-1.22]:box(x,0,-.305,.125,85,.17,iron,.02)
for i in range(88):
 x=R(-30,-6) if i<52 else R(6,28);y=R(-19,39);h=R(4,11)
 cyl(x,y,h*.22,.28,h*.55,wood)
 for j in range(4):
  w=h*(.49-j*.07);z=h*(.32+j*.17)
  for dz,c in [(0,pine),(.28,snow)]:obj((x,y,z+dz),(w,w,h*.44),c,'cone')
for i in range(32):
 x=R(-65,65);y=R(42,70);h=R(15,36)
 obj((x,y,h/2-2),(34,30,h),'7589a5','cone');obj((x,y,h*.76-1.7),(17,15,h*.5),snow,'cone')
for y in range(-12,29,8):
 box(6,y,2.45,4,7.98,4.9,'953f31')
 for j in range(17):box(3.987,y, .14+j*.28,.06,7.98,.255,wood,.01)
 for dy in [-2.6,0,2.6]:
  box(3.92,y+dy,2.06,.18,1.66,2.45,iron,.04);box(3.81,y+dy,2.06,.07,1.45,2.25,lit)
  for z in [1.65,2.45]:box(3.75,y+dy,z,.1,1.48,.065,wood)
  box(3.75,y+dy,2.05,.1,.07,2.3,wood)
 box(3.6,y,4.2,3.8,8,.24,iron);box(3.6,y,4.38,3.87,8,.18,snow,.06)
 for j in range(8):box(3.1,y+j-4,4,2.85,.15,.22,wood)
 box(2.5,y+3.8,2,.2,.2,4,'25404b',.02)
 cyl(2.4,y,3.7,.06,.65,iron);cyl(2.4,y,3.36,.41,.52,lit);cyl(2.4,y,3.68,.6,.12,iron);bulb(2.4,y,3.02,105)
for y in [-7,1,9,17]:
 for j in range(4):box(3.05+j*.16,y,.56,.145,2.6,.1,wood,.02)
 for j in range(3):box(3.61,y,.8+j*.18,.11,2.6,.15,wood,.02)
 for dy in [-1,1]:
  for x in [3.12,3.55]:box(x,y+dy,.29,.09,.1,.58,iron)
  box(3.6,y+dy,.87,.09,.1,.77,iron)
# Passenger coaches, brass trim and undercarriages
for y in [7,19.3,31.6]:
 box(-2.05,y,1.75,3.08,12,3,red,.15);box(-2.05,y,3.34,3.31,12.1,.43,iron,.2);box(-2.05,y,3.55,3.25,12,.16,snow,.078)
 for z in [.45,1.44,3.04]:box(-2.05,y,z,3.14,12.02,.068,gold,.02)
 for j in range(9):
  yy=y-5.2+j*1.3
  box(-.5,yy,2.24,.12,1.04,1.4,iron,.055);box(-.42,yy,2.24,.05,.89,1.23,lit,.022);box(-.38,yy,2.55,.06,.9,.06,wood)
 for x in [-3,-2.05,-1.1]:
  box(x,y-6,2.2,.8,.12,1.42,iron,.05);box(x,y-6.08,2.2,.67,.06,1.26,lit,.02)
  cyl(x,y-6.1,1,.29,.14,gold,(pi/2,0,0))
 for j in [-5,-3.8,3.8,5]:
  cyl(-2.05,y+j,.13,.88,2.32,iron,(0,pi/2,0))
  cyl(-.86,y+j,.13,.55,.07,gold,(0,pi/2,0))
 box(-2.05,y-6.25,.36,3,.52,.17,iron)
for y in [5,13,21]:
 cyl(.62,y,2,.115,4,iron);cyl(.62,y,4,.56,.72,lit);cyl(.62,y,4.4,.78,.12,iron);bulb(.62,y,3.62,140)
for x in [-5.4]:
 for y in range(-15,35,10):
  cyl(x,y,3,.18,7,wood);box(x,y,6,2,.17,.16,wood)
 for xx in [-.8,.8]:box(x+xx,5,6.1,.035,60,.035,iron)
b.ops.object.light_add(type='SUN',rotation=(.95,-.65,-.5));sun=b.context.object.data;sun.angle=.14;sun.color=(1,.72,.44)
b.ops.object.camera_add();cam=b.context.object;s.camera=cam
shots=[('platform',(1.35,-6,1.45),(1.15,1,1.36),33),('low',(.55,-3,.59),(1.6,1,1.12),30),('coach',(3.4,-2,1.55),(-.7,2,1.61),34),('high',(1.3,-4,6),(1.25,1,.65),34),('blue',(2.6,-5,1.1),(.65,1,1.52),32),('night',(.8,-4,1.65),(1.65,1,1.39),32),('wide',(-8,-10,6),(-1.2,5,1.6),36)]
for i,(name,p,t,lens) in enumerate(shots):
 night=i in [4,5];bg.inputs[0].default_value=(.064,.116,.34,1) if night else (.45,.67,1.12,1);sun.energy=.08 if night else 3.6
 cam.location=p;cam.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();cam.data.lens=lens
 s.render.filepath=os.path.abspath('plates/'+name+'.png')
 if i==0:b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Station.blend'))
 if not os.path.exists(s.render.filepath):b.ops.render.render(write_still=True)
