"""Edsvad - Hall of Oaths. Metres, north +Y. Run via Blender --background --factory-startup."""
import bpy as b, bmesh, json, random as R
import numpy as np
from math import *
from mathutils import Vector as V
from pathlib import Path
b.ops.wm.read_factory_settings(use_empty=True)
sc=b.context.scene
root=Path(__file__).resolve().parents[2]
out=root/'SourceArt/Environment/Edsvad'
out.mkdir(parents=True,exist_ok=True)

R.seed(8391)
rand=R.uniform
ref=out.parent/'JournalStudy'
study=json.loads((ref/'JournalStudy.json').read_text())
palette=study['materials']
with b.data.libraries.load(str(ref/'JournalStudy.blend')) as (src,asset):
 asset.meshes=list(src.meshes)
 asset.materials=list(src.materials)
library={m.name.replace('SM_JS_','').replace('SM_LC_',''):m for m in asset.meshes if m}
mats={m.name:m for m in asset.materials if m}
chamber=out.parent/'LeahChamber'
reuse=['Cask','Coffer','Stack','Runner','Letters','Decanter','Pail','Candelabrum','Low','Grain','HearthMat']
with b.data.libraries.load(str(chamber/'LeahChamber.blend')) as (src,asset):
 asset.meshes=list(reuse)
for k,m in zip(reuse,asset.meshes):
 if m:library[k]=m
for im in b.data.images:
 if im.name.startswith('T_'):
  p=ref if im.name.startswith('T_JS_') else out.parent/'Props/LeahCandles'
  im.filepath=str(p/(im.name.split('.')[0]+'.png'))
maps={im.name[5:]:im for im in b.data.images if im.name.startswith('T_JS_')}
print('LINKS',list(library),list(maps),list(mats))
extra={}
def tint(name,source,hexcolor,power=0):
 c=[(v/255)**2.2 for v in bytes.fromhex(hexcolor)]
 m=mats[source].copy();m.name=name;mats[name]=m
 palette[name]=(c,*palette[source][1:3],palette[source][3],power)
 extra[name]=palette[name]
 for node in m.node_tree.nodes:
  if node.type=='MIX_RGB':node.inputs[1].default_value=(*c,1)
  if node.type=='BSDF_PRINCIPLED':
   for k,v in [('Base Color',(*c,1)),('Emission Color',(*c,1)),('Emission Strength',power)]:node.inputs[k].default_value=v
tint('Slate','Rock','414347');tint('Basalt','Granite','302e31');tint('Silverstone','Ash','777579')
tint('Embers','Ember','ff9c36',2.45);tint('Mistglass','Ember','53849c',.584)
tint('Verdigris','Granite','35494b');tint('GarnetCloth','Wine','76212b')
instances=[];lights=[];bounds=[]
def begin():
 global verts,faces,ids
 verts=[];faces=[];ids=[]
def ring(ps):
 i=len(verts);verts.extend(ps);return list(range(i,len(verts)))
def face(a,k):faces.append(a);ids.append(k)
def join(a,d,k):
 for i in range(len(a)):face([a[i-1],a[i],d[i],d[i-1]],k)
def solid(rows,k):
 for i,row in enumerate(rows):
  a=ring(row)
  if i:join(prev,a,k)
  else:face(a,k)
  prev=a
 face(a,k)
def box(k,x,y,z,w,d,h,cut=.02,rot=0):
 w/=2;d/=2;h/=2;r=min(cut,w*.39,d*.39,h*.59)
 def row(a,b,t):
  return [(x+u*cos(rot)-v*sin(rot),y+u*sin(rot)+v*cos(rot),z+t) for u,v in [(a-r,b),(-a+r,b),(-a,b-r),(-a,-b+r),(-a+r,-b),(a-r,-b),(a,-b+r),(a,b-r)]]
 solid([row(w-r,d-r,-h),row(w,d,r-h),row(w,d,h-r),row(w-r,d-r,h)],k)
def tube(k,pts,n=7):
 rows=[];ps=[V(p[:3]) for p in pts]
 for i,p in enumerate(ps):
  t=(ps[min(i+1,len(ps)-1)]-ps[max(0,i-1)]).normalized()
  if not i:u=t.orthogonal()
  u=(u-t*u.dot(t)).normalized();v=t.cross(u)
  rows.append([p+pts[i][3]*(cos(j*tau/n)*u+sin(j*tau/n)*v) for j in range(n)])
 solid(rows,k)
def line(k,p,q,r,n=7):tube(k,[(*p,r),(*q,r)],n)
def lump(k,x,y,z,w,d,h):
 rows=[]
 for t,r in [(-.85,.56),(-.24,1),(.48,.84),(.9,.48)]:
  rows.append([(x+w*r*rand(.83,1.12)*cos(j*tau/7+t*.2),y+d*r*rand(.83,1.12)*sin(j*tau/7+t*.2),z+h*(t+rand(-.11,.1))) for j in range(7)])
 solid(rows,k)
def circle(k,x,y,z,r,w,n=36):
 tube(k,[(x+r*cos(tau*i/n),y+r*sin(tau*i/n),z,w) for i in range(n+1)],6)
def finish(name):
 mesh=b.data.meshes.new(name);mesh.from_pydata(verts,[],faces);mesh.update()
 ob=b.data.objects.new('SM_EV_'+name,mesh);sc.collection.objects.link(ob)
 keys=list(dict.fromkeys(ids))
 for k in keys:mesh.materials.append(mats[k])
 uv=mesh.uv_layers.new(name='Surface')
 for p,k in zip(mesh.polygons,ids):
  p.material_index=keys.index(k)
  a,c,d=map(abs,p.normal)
  for i in p.loop_indices:
   x,y,z=verts[mesh.loops[i].vertex_index]
   u,v=(x,y) if d>=max(a,c) else ((y,z) if a>c else (x,z))
   size=dict(Oak=1.21,Weave=.94,Hide=.42).get(palette[k][3],1.38)
   if palette[k][3]=='Oak' and d>=max(a,c) and k not in ('Floor','Umber','Flax'):u,v=v,u
   u+=.127;v+=.346
   uv.data[i].uv=(u/size,v/size)
 bm=bmesh.new();bm.from_mesh(mesh);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bmesh.ops.triangulate(bm,faces=list(bm.faces));bm.to_mesh(mesh);bm.free()
 if name in ('Mattress','Quilt','Curtain','Bread','Decanter','Pillows','Fruit','Flames','Straw'):
  for p in mesh.polygons:p.use_smooth=True
 b.context.view_layer.objects.active=ob;ob.select_set(True)
 if '--wear' not in __import__('sys').argv or name in ('Flags0','Flags1','Flags2','Bier','Bay','Pier','Wheel','Scree'):
  b.ops.export_scene.fbx(filepath=str(out/(ob.name+'.fbx')),use_selection=True,object_types={'MESH'},bake_anim=False,mesh_smooth_type='FACE',path_mode='STRIP')
 ob.select_set(False);library[name]=mesh;sc.collection.objects.unlink(ob)
def place(name,x,y,z=0,a=0,s=1):
 ob=b.data.objects.new(name,library[name]);sc.collection.objects.link(ob)
 ob.location=(x,y,z);ob.rotation_euler.z=a;ob.scale=(s,s,s)
 instances.append((name,x,y,z,-degrees(a),s))
def light(x,y,z,p,r,warm=True):
 p*=1.22
 lights.append([x,y,z,p,r,warm])
 b.ops.object.light_add(type='POINT',location=(x,y,z))
 l=b.context.object;l.data.energy=p*.087;l.data.color=(1,.45,.16) if warm else (.39,.651,1);l.data.shadow_soft_size=.061 if warm else .84;l.select_set(False)




def turned(k,x,y,z,prof,n=28):
 solid([[(x+r*cos(a*tau/n),y+r*sin(a*tau/n),z+h) for a in range(n)] for h,r in prof],k)
def oval(k,x,y,z,w,d,h,n=24):
 solid([[(x+w*cos(tau*j/n)*sin(t*pi/16),y+d*sin(tau*j/n)*sin(t*pi/16),z-h*cos(t*pi/16)) for j in range(n)] for t in [.15]+list(range(1,16))+[15.85]],k)
def stroke(k,pts,w=.003,n=7):
 tube(k,[(*p,w) for p in pts],n)
def board(k,x,y,z,L,D,T):
 # Irregular hand-planed outline, eased ends and dark splits.
 def edge(i,zs,t):
  a=i*tau/56
  def sp(v):return copysign(abs(v)**.22,v)
  return (x+sp(cos(a))*(L*.5-t)+.003*cos(a*8),y+sp(sin(a))*(D*.5-t)+.002*sin(17*a),z+zs+.0015*sin(a*7))
 solid([[edge(i,h,r) for i in range(56)] for h,r in [(-T/2,.01),(-T/2+.011,0),(T/2-.012,0),(T/2,.009)]],k)
 for s in [-1,1]:
  for j in range(4):
   a=x+s*(L*.5-.011);v=y+rand(-.4,.4)*D
   tube('Bark',[(a,v,z+T*.5,.0029),(a-s*.045,v+.002,z+T*.5,.0019),(a-s*rand(.064,.207),v+.001,z+T*.5,.0004)],5)
def nail(x,y,z):
 turned('Iron',x,y,z,[(0,.009),(.004,.01),(.006,.006)],9)

def surface(fn,m,n,k):
 prev=None
 for i in range(m+1):
  a=ring([fn(2*i/m-1,2*j/n-1) for j in range(n+1)])
  if prev:
   for j in range(n):face([prev[j],a[j],a[j+1],prev[j+1]],k)
  prev=a
def wax(n,x,y,z,s,a=0):
 if n=='Votive':x+=.018*sin(a);y-=.018*cos(a)
 place(n,x,y,z,a,s)
 h=dict(Pillar=.283,Stub=.125,Votive=.331)[n]*s
 light(x-.021*s*sin(a),y+.066*s*cos(a),z+h+.036,3.5*s*s*(1.9 if n=='Votive' else 1),.84*s)

def prop(n,x,y,w,d,a=0,s=1,z=0):
 place(n,x,y,z,a,s)
 bounds.append((x,y,(w*abs(cos(a))+d*abs(sin(a)))*s,(d*abs(cos(a))+w*abs(sin(a)))*s))
def ornament(k,x,y,z,r,petals=8):
 stroke(k,[(x+cos(t)*(r*.64+.32*r*cos(petals*t)),y+sin(t)*(r*.64+.32*r*cos(petals*t)),z) for t in (tau*i/120 for i in range(121))],.006)
 circle(k,x,y,z,r,.007,80)
 circle(k,x,y,z,r*.26,.006,32)

# Split flagstones
stone=['Slate','Granite','Slate','Silverstone','Rock','Granite','Ash']
# Dressed stone in local surface space. Each joint has its own shoulders.
weather=R.Random(51739)
wr=weather.uniform
def patina():
 # Periodic mineral bands with ochre deposits and scattered dark inclusions.
 size=1024
 v,u=np.mgrid[0:size,0:size].astype(np.float32)/size
 rng=np.random.default_rng(16)
 def field(x,y,nu,nv):
  z=rng.standard_normal((nv,nu)).astype(np.float32)
  i,j=x*nu,y*nv
  a,b=np.floor(i).astype(int),np.floor(j).astype(int)
  i-=a;j-=b
  i=i*i*(3-2*i);j=j*j*(3-2*j)
  def at(p,q):return z[(b+q)%nv,(a+p)%nu]
  return ((1-i)*at(0,0)+i*at(1,0))*(1-j)+((1-i)*at(0,1)+i*at(1,1))*j
 w=v+.035*field(u,v,4,4)+.007*field(u,v,13,16)+.002*field(u,v,55,45)
 seams=field(u,w,7,18)
 dust=field(u,w,32,49)
 warm=np.clip(.54*field(u,w,5,7)+.33*dust,0,1)
 pits=np.clip(-1.44-field(u,v,201,253)-dust*.35,0,1)
 y=.71+.069*field(u,v,5,6)+.061*seams+.037*dust+.034*field(u,w,70,173)+.026*field(u,v,431,433)-.24*pits
 y+=.095*np.exp(-abs(seams+.49)*28)
 pixels=np.stack((y+.054*warm,y-.013*warm,y-.086*warm,np.ones_like(y)),axis=2)
 im=b.data.images.new('T_EV_Limestone',width=size,height=size,alpha=False)
 im.pixels.foreach_set(np.clip(pixels,0,1).astype(np.float32).ravel())
 im.filepath_raw=str(out/'T_EV_Limestone.png');im.file_format='PNG';im.save()
 return im
limestone=patina()
for n,h in [('Chalk','897969'),('Pewter','635f58'),('Fossil','655747'),('Soot','343132'),('Lichen','424639'),('Worn','766c61'),('Spall','95836c')]:
 tint(n,'Ash',h)
 for node in mats[n].node_tree.nodes:
  if node.type=='TEX_IMAGE' and node.image and 'Normal' not in node.image.name:node.image=limestone
 col,rough,met,tex,emit=extra[n]
 extra[n]=(col,.61 if n=='Worn' else .86,met,'Limestone',emit)
 mats[n].node_tree.nodes.get('Principled BSDF').inputs['Roughness'].default_value=extra[n][1]
def masonry(w,d,depth,project,k,split=False,ch=.031,wear=1):
 a=w*.5;c=d*.5
 def corner(x,y):
  p=min(w,d)*wr(.043,.195)*wear
  if weather.random()<.13:p*=1.6
  p=min(p,.32*min(w,d))
  return [(x*a,y*(c-p)),(x*(a-p*wr(.24,.76)),y*(c-p*wr(.14,.46))),(x*(a-p),y*c)]
 def edge(x,y):
  q=corner(x,y)
  return q if x*y>0 else q[::-1]
 tr,tl,bl,br=[edge(x,y) for x,y in [(1,1),(-1,1),(-1,-1),(1,-1)]]
 # Chipped bites along the exposed bed joints
 def bite(p,q):
  r=wr(.13,.84)
  m=q[0]-p[0];b=min(abs(m)*.112,wr(.027,.126)*wear)
  x=p[0]+m*r
  s=1 if m>0 else -1
  return [(x-s*b,p[1]),(x-s*b*.42,p[1]+s*b*.36),(x+s*b*.26,p[1]+s*b*wr(.44,.94)),(x+s*b,p[1])] if weather.random()<.62 and abs(m)>.2 else []
 if split:
  offset=wr(-.135,.135)*w
  lean=wr(-.129,.129)*w
  seam=[(offset+lean*(i/4-1)+wr(-.045,.045)*min(w,1),c*(1-i*.25)) for i in range(9)]
  parts=[tr+[(x+.005,y) for x,y in seam]+br,tl+bl+[(x-.005,y) for x,y in seam[::-1]]]
 else:parts=[tr+bite(tr[-1],tl[0])+tl+bl+bite(bl[-1],br[0])+br]
 for poly in parts:
  shift=wr(-.012,0) if split else 0
  cut=[wr(.54,1.56)*min(ch,depth*.31) for _ in poly]
  levels=[]
  for layer in range(4):
   pts=[]
   for j,(x,y) in enumerate(poly):
    left=V((x-poly[j-1][0],y-poly[j-1][1])).normalized()
    right=V((poly[(j+1)%len(poly)][0]-x,poly[(j+1)%len(poly)][1]-y)).normalized()
    normal=(left+right).normalized()
    v=cut[j]
    inset=[.003,.002,.37*v,.86*v][layer]
    h=[-depth,-v,-v*.39,0][layer]
    pts.append(project(x-normal.y*inset,y+normal.x*inset,h+shift))
   levels.append(ring(pts))
  face(levels[0],k)
  for layer in range(3):
   low,high=levels[layer:layer+2]
   for j in range(len(poly)):
    mat=k
    if layer==2 and weather.random()<.31:mat='Spall' if k not in ('Soot','Lichen') else 'Fossil'
    face([low[j-1],low[j],high[j],high[j-1]],mat)
  face(levels[-1],k)
def block(x,y,z,w,d,h,k):
 yaw=wr(-.012,.012)
 masonry(w,h,d,lambda u,v,t:(x+u,y-d/2-t+u*yaw,z+v+u*yaw),k,weather.random()<.104,.038)
def slab(x,y,w,d,h):
 # Preserve the original placement seed for props, lights and FX.
 for _ in range(28):R.random()
 R.choice(stone);R.random()
 slope=wr(-.009,.009)
 tone=weather.choice(['Fossil','Pewter','Worn','Pewter','Granite','Fossil','Worn'])
 masonry(w,d,.121,lambda u,v,t:(x+u,y+v,h+t+u*slope),tone,weather.random()<.21,.028,1.11)
for m in range(3):
 begin()
 box('Basalt',0,0,-.116,4,4,.119)
 breaks=[-2]+[-2+t*2/3+wr(-.107,.107) for t in range(1,6)]+[2]
 for j in range(6):
  n=3+(j+m)%2
  ends=[-2]+[-2+4*i/n+rand(-.17,.17) for i in range(1,n)]+[2]
  for a,c in zip(ends,ends[1:]):slab((a+c)/2,(breaks[j]+breaks[j+1])*.5,c-a-wr(.009,.021),breaks[j+1]-breaks[j]-wr(.009,.016),rand(-.012,.003))
 finish('Flags'+str(m))
for i in range(-2,3):
 for j in range(-2,3):place('Flags'+str(R.randrange(3)),i*4,j*4,0,R.choice([0,pi]))
# Ashlar bays and carved voussoirs
def arch(k,r,w,z,y,d,start=0,end=pi,n=24):
 for i in range(n):
  a=start+(end-start)*i/n+.003
  c=start+(end-start)*(i+1)/n-.003
  old=R.choice(k) if isinstance(k,list) else k
  tone=weather.choice(['Fossil','Pewter','Chalk','Worn','Granite'])
  mid=.5*(a+c);radius=r+w/2;offset=wr(-.042,.022)
  def polar(u,v,h):
   t=mid+u/radius
   return ((radius+v)*cos(t),y-d*.5+offset-h,z+(radius+v)*sin(t))
  masonry((c-a)*radius,w+wr(-.031,.02),d,polar,tone,weather.random()<.111,.032)
def arc(k,r,z,y,w,a=0,c=tau):
 stroke(k,[(r*cos(t),y,z+r*sin(t)) for t in (a+(c-a)*i/64 for i in range(65))],w,8)
def turned_front(k,x,y,z,r,d):
 solid([[(x+q*cos(i*tau/56),yy,z+q*sin(i*tau/56)) for i in range(56)] for yy,q in [(y,r),(y-d,r)]],k)
begin()
box('Basalt',0,.19,2.96,6.43,.41,5.94)
for j in range(13):
 ends=[-3.23]+[-3.23+i*1.076+.495*(j%2) for i in range(1,6)]+[3.23]
 for a,c in zip(ends,ends[1:]):
  k=R.choice(['Slate','Granite','Basalt','Granite'])
  offset=rand(.02,.068)
  rand(-.007,.007)
  block(.5*(a+c),offset,.231+j*.46,c-a-.014,.274,.45,weather.choice(['Lichen','Soot','Granite']) if j<3 else weather.choice(['Fossil','Pewter','Granite','Slate']))
for z in [.21,.51,2.71,5.73,5.94]:
 for i in range(-2,3):block(i*1.294,-.124,z,1.284,.36,.19,'Pewter' if z>.55 else 'Lichen')
arch(stone,2.32,.394,2.697,-.29,.41,n=19)
for r,k,w in [(2.755,'Basalt',.115),(2.261,'Rock',.107),(2.146,'Slate',.07),(2.386,'Bronze',.031)]:
 arc(k,r,2.697,-.504,w,0,pi)
 for t in [-1,1]:line(k,(t*r,-.504,0),(t*r,-.504,2.7),w,11)
for s in [-1,1]:
 for j in range(6):
  R.choice(stone)
  block(s*2.52,-.274,.222+.448*j,.382,.466,.444,weather.choice(['Chalk','Pewter','Fossil']))
finish('Bay')
begin()
# Wheel window with petal tracery
turned_front('Basalt',0,-.172,3.015,1.959,.12)
turned_front('Mistglass',0,-.298,3.015,1.714,.054)
arch(['Slate','Rock','Granite'],1.727,.293,3.015,-.39,.28,0,tau,28)
for r,w,k in [(1.74,.083,'Bronze'),(1.63,.081,'Basalt'),(1.492,.042,'Iron'),(.447,.075,'Basalt'),(.31,.041,'Bronze')]:arc(k,r,3.015,-.486,w)
for i in range(12):
 a=tau*i/12
 def axis(u,v):return (u*cos(a)-v*sin(a),-.441,3.015+u*sin(a)+v*cos(a))
 stroke('Iron',[axis(.97+.534*cos(t),.223*sin(t)) for t in (j*tau/32 for j in range(33))],.059)
 line('Basalt',axis(.471,0),axis(1.694,0),.024)
 lump('Bronze',*axis(1.563,0),.063,.093,.063)
turned_front('Bronze',0,-.454,3.015,.145,.2)
finish('Wheel')
begin()
# Heavy double gate with wrought strap hinges
for i in range(-8,8):
 x=(i+.5)*.251
 h=2.707+sqrt(2.139**2-x*x)
 box('Chestnut' if i%3 else 'Elm',x,-.234,h/2,.249,.259,h,.023)
for s in [-1,1]:
 for x in [.081,1.905]:box('Iron',x*s,-.401,1.69,.122,.091,3.37)
 for z in [.38,1.384,2.64,3.336]:
  box('Iron',1.069*s,-.413,z,1.683,.079,.153)
  for t in [-1,1]:
   stroke('Iron',[(s*(.99-.61*sin(a)),-.425,z+t*(.244-.244*cos(a))) for a in (i*2.76/21 for i in range(22))],.044)
  for j in range(7):lump('Bronze',s*(.33+j*.242),-.457,z,.043,.039,.043)
 turned_front('Bronze',s*.392,-.441,1.814,.153,.127)
 stroke('Bronze',[(s*.392+.152*cos(t),-.596,1.685+.166*sin(t)) for t in (j*tau/32 for j in range(33))],.036)
box('Embers',0,-.387,2.353,.024,.021,4.702)
box('Embers',0,-.412,.041,4.038,.017,.068)
arc('Bronze',2.063,2.697,-.467,.061,0,pi)
finish('Gate')
begin()
for z,r,h in [(0,.865,.269),(.265,.74,.142),(.406,.646,.182),(5,.693,.23),(5.217,.807,.204),(5.42,.911,.285)]:
 count=48
 rad=[r-wr(.002,.021)-(.073 if weather.random()<.102 else 0) for i in range(count)]
 solid([[(q*f*cos(i*tau/count),q*f*sin(i*tau/count),z+t+wr(-.009,.009)) for i,q in enumerate(rad)] for t,f in [(0,.931),(.038,1),(h-.041,1),(h,.94)]],'Lichen' if z<.29 else 'Pewter')
for i in range(8):
 t=tau*i/8
 for j,(lo,hi) in enumerate(zip([.544,1.34,2.571,3.911],[1.33,2.56,3.902,5.068])):
  n=14
  cavity=weather.randrange(n)
  rows=[]
  for t in [lo,lo+.033,lo+.081,lo+.149,hi-.11,hi-.046,hi]:
   row=[]
   for l in range(n):
    r=.129+.035*max(0,1.03-t)+.077*max(0,t-4.18)
    if t==lo or t==hi:r-=wr(.008,.028)
    if abs(l-cavity)<2 and t<lo+.142:r*=wr(.48,.89)
    row.append((.475*cos(i*tau/8)+(r+wr(-.006,.006))*cos(l*tau/n),.475*sin(i*tau/8)+(r+wr(-.006,.006))*sin(l*tau/n),t+wr(-.004,.004)))
   rows.append(row)
  solid(rows,weather.choice(['Pewter','Fossil','Granite']) if j else weather.choice(['Lichen','Soot','Granite']))
turned('Granite',0,0,.487,[(0,.532),(4.623,.491)])
for z in [.79,1.02,4.31,4.638,4.709]:circle('Bronze',0,0,z,.618,.044)
finish('Pier')
begin()
def flag(u,v):
 return (1.102*u,-.734+.088*cos(u*10+v)+.03*cos(22*u+v),3.051+1.799*v+.547*abs(u)**1.4*(1-v)/2-.053*sin(14*u)*(1-v))
surface(flag,54,34,'GarnetCloth')
cloth=flag
def stitched(u,v):
 x,y,z=cloth(u,v)
 return x,y-.019,z
def seam(points):
 stroke('Trim',[stitched(a+(c-a)*j/21,b+(d-b)*j/21) for (a,b),(c,d) in zip(points,points[1:]) for j in range(21)],.041)
for s in [-1,1]:
 for x in [.87,.937]:stroke('Trim',[flag(s*x,i/16) for i in range(-16,17)],.024)
 for y in [-.94,-.87]:stroke('Trim',[flag(i/28,y) for i in range(-28,29)],.024)
 for j in range(17):
  x,y,z=flag(s*(j+.5)/18,-1)
  line('Twine',(x,y,z),(x+.017,y,z-rand(.044,.179)),.013)
line('Bronze',(-1.43,-.734,4.851),(1.43,-.734,4.851),.063,13)
for s in [-1,1]:
 seam([(0,-.52),(s*.585,.286),(s*.485,-.118),(0,-.52)])
 stroke('Trim',[flag(s*.252*sin(t),.279+.176*cos(t)) for t in (j*pi/20 for j in range(21))],.034)
seam([(0,-.58),(0,.634)])
finish('Pennon')

# Clinker built funeral ship, with raised stems and gilt serpent carving
begin()
def hull(t,v,s):
 return (t*(3.583+.61*v),s*(1.164-.106*v*v)*(1-abs(t)**2.41)*(.413+.587*sqrt(max(0,v))),.366+1.18*v+.854*t**4)
for s in [-1,1]:
 for j in range(7):
  rows=[]
  for i in range(-32,33):
   row=[]
   for dy,dz in [(-.075,0),(.016,0),(.047,.022),(.065,.141),(.032,.153),(-.063,.151)]:
    x,y,z=hull(i/32,j/7+dz,s)
    row.append((x,y+s*dy,z))
   rows.append(row)
  solid(rows,['Umber','Chestnut','Elm','Chestnut','Elm','Umber','Chestnut'][j])
  for i in range(-9,10):
   x,y,z=hull(i/10,(j+.51)/7,s)
   lump('Iron',x,y+s*.058,z,.029,.026,.027)
 for v,k,r in [(1,'Umber',.119),(.956,'Bronze',.048),(.146,'Iron',.041)]:
  stroke(k,[hull(i/40,v,s) for i in range(-40,41)],r,10)
 for j in range(-3,4):
  x,y,z=hull(j*.178,.666,s)
  for k,r,d in [('Umber',.445,.1),('Iron',.429,.166),('Wine' if j%2 else 'Verdigris',.386,.18),('Bronze',.17,.199)]:
   turned_front(k,x,y+s*.079,z,r,-s*d)
  lump('Iron',x,y+s*.287,z,.134,.093,.134)
  for i in range(12):
   a=tau*i/12
   lump('Bronze',x+.408*cos(a),y+s*.251,z+.408*sin(a),.019,.018,.019)
 for t in [-1,1]:
  board('Umber',1.842*t,.36*s,.238,.401,1.267,.454)
for j in range(-4,5):box('Elm',j*.636,0,1.251,.622,1.92*(1-abs(j/5.9)**2.4),.088)
for s in [-1,1]:
 path=[(3.21,.454,.141),(3.78,1.17,.23),(4.191,2.033,.206),(4.174,2.46,.163),(4.018,2.921,.165),(4.071,3.291,.209),(4.296,3.492,.217),(4.63,3.431,.174),(4.813,3.224,.117)]
 tube('Chestnut',[(s*x,0,z,r) for x,z,r in path],13)
 for q in [-1,1]:
  stroke('Bronze',[(s*x,q*r*.964,z) for x,z,r in path],.034)
  lump('Gold',s*4.354,q*.199,3.494,.069,.038,.071)
  tube('Bronze',[(s*4.282,q*.132,3.532,.083),(s*4.061,q*.172,3.78,.056),(s*3.921,q*.2,3.946,.003)])
  for i in range(5):lump('Bronze',s*(4.17-.03*i),q*.149,2.488+i*.103,.057,.044,.063)
 tube('Umber',[(s*4.425,0,3.347,.126),(s*4.577,0,3.149,.058),(s*4.747,0,3.052,.008)])
 for i in range(6):
  z=1.894+.143*i
  circle('Bronze',s*(4.18-.039*max(0,i-3)),0,z,.214,.027)
finish('Longship')
# Stone plinth with offerings on the ledge
begin()
for j in range(9):
 for k in range(3):
  R.choice(stone)
  block(j-4,(k-1)*1.242,.168,.997,1.232,.333,weather.choice(['Fossil','Slate','Pewter']))
box('Basalt',0,0,.373,8.95,3.66,.102,.049)
for j in range(9):
 masonry(3.711,.992,.152,lambda u,v,t:(j-4-v,u,.57+t),weather.choice(['Worn','Fossil','Chalk']),j in (2,6),.039)
finish('Bier')
# Celestial brass and slate floor inlay
begin()
turned('Basalt',0,0,.007,[(0,2.639),(.014,2.627)],96)
for j in range(32):
 a=j*tau/32
 solid([[(r*cos(a+t),r*sin(a+t),z) for r,t in [(.42,.002),(2.61,.002),(2.61,.194),(.42,.194)]] for z in [.015,.027]],R.choice(['Slate','Slate','Verdigris']))
 for r in [2.28]:
  stroke('Bronze',[(d*cos(a+t),d*sin(a+t),.037) for d,t in [(r,0),(2.46,.097),(r,.196),(2.14,.097),(r,0)]],.017)
for r in [.43,.56,1.928,2.028,2.527,2.596]:circle('Bronze',0,0,.036,r,.019,112)
for j in range(8):
 t=j*pi/4
 for s in [-1,1]:
  stroke('Bronze',[(d*cos(t+s*a),d*sin(t+s*a),.038) for a,d in [(0,1.901),(.344,1.193),(.14,.608),(.516,.728),(.641,1.262)]],.029)
ornament('Gold',0,0,.042,.394)
finish('Seal')
begin()
for i in range(38):
 r=rand(.026,.161)
 lump(R.choice(stone),rand(-1.026,1.029),rand(-.329,.347),.016,r,r*rand(.49,.977),r*.627)
finish('Scree')
# Back walls leave the two camera-facing sides open.
bounds.extend([(-9.23,0,1.54,20),(9.826,0,.35,20),(0,9.23,20,1.54),(0,-9.826,20,.35)])
for x,y,a in [(0,9.654,0),(-9.654,0,pi/2)]:
 for j in [-1,0,1]:
  X=x+6.431*j*cos(a);Y=y+6.431*j*sin(a)
  place('Bay',X,Y,0,a)
  feature='Gate' if not j and not a else 'Wheel' if (not j or (a and j==1)) else 'Pennon'
  place(feature,X,Y,0,a)
  if feature=='Wheel':light(X+sin(a)*1.392,Y-cos(a)*1.392,3.494,438,6.835,False)
 for t in [-9.043,-3.216,3.216,9.049]:
  if t==9.049 and a:continue
  X=x+t*cos(a)+.572*sin(a);Y=y+t*sin(a)-.572*cos(a)
  place('Pier',X,Y,0,a)
  place('Scree',X+sin(a)*.719,Y-cos(a)*.719,.018,a)
for j in range(-4,5):
 for a in [0,pi/2]:
  x,y=(9.812,2.172*j) if a else (2.172*j,-9.812)
  place('Low',x,y,0,a,.548)
place('Seal',.66,-.679)
prop('Bier',-6.427,-.516,9.111,3.847,pi/2)
place('Longship',-6.427,-.516,.572,pi/2)
begin()
def shroud(u,v):
 return (1.212*u,.751*v, .04+.011*sin(17*u+v*2)-.009*cos(16*v)+.023*sin(7*u)*v*v)
surface(shroud,66,34,'GarnetCloth')
for s in [-1,1]:
 for t in [.826,.914]:stroke('Trim',[shroud(i/40,t*s) for i in range(-40,41)],.014)
 for j in range(31):
  x,y,z=shroud(s,j/16-.931)
  line('Trim',(x,y,z),(x+s*rand(.038,.116),y,.001),.011)
solid([[(x,y,z) for y,z in [(-w,.132),(0,.196),(w,.132),(0,.092)]] for x,w in [(-.572,.138),(-.39,.161),(.712,.097),(1.128,.004)]],'Silver')
line('Bronze',(-.484,0,.197),(.669,0,.197),.018)
line('Oxblood',(-1.073,0,.145),(-.536,0,.145),.064,12)
for i in range(9):line('Gold',(-1.031+i*.057,0,.145),(-1.014+i*.057,0,.145),.069)
for s in [-1,1]:
 tube('Bronze',[(-.598,0,.145,.094),(-.572,.235*s,.145,.068),(-.484,.407*s,.145,.041),(-.365,.424*s,.145,.021)])
lump('Gold',-1.11,0,.145,.108,.103,.101)
lump('Gold',-.576,0,.19,.141,.15,.076)
lump('Garnet',-.576,0,.248,.082,.084,.047)
finish('Oathblade')
place('Oathblade',-6.427,-.516,1.871,pi/2)
for j in [-1,1]:
 place('Stack',-6.405,-.516+j*1.831,1.873,pi/2)
 for t in [-1,1]:wax('Pillar',-6.427+t*.342,-.516+j*1.381,1.87,1.71)
for i in range(9):
 y=i-4.517
 if i in (0,1,4,7,8):
  wax('Votive',-4.619,y,.574,rand(.994,1.496),pi/2)
  light(-4.18,y,1.249,92,3.233)
 else:
  wax('Stub',-4.828,y,.574,1.727)
for y in [-5.934,4.841]:
 prop('Candelabrum',-5.714,y,.68,.68)
 for i in range(4):wax('Pillar',-5.714+.305*cos(i*pi/2),y+.305*sin(i*pi/2)-.069,1.65,1.185)
 light(-5.614,y,2.232,238,4.233)
for x in [-3.234,3.234]:
 prop('Cask',x,7.611,1.053,1.053,0,1.1)
 wax('Votive',x,7.256,1.34,1.404)
 light(x,7.042,2.166,263,4.913)
place('Runner',0,5.793,0,0,1.017)
light(0,8.341,1.126,191,3.35)
# Oath keeper's writing table and supply corner
prop('Desk',5.876,7.477,2.85,1.06,0,1.164)
place('Medallion',5.876,6.924,0,0,1.187)
place('Letters',5.774,7.5,1.17,.042)
place('Stack',6.986,7.606,1.17,-.223,.92)
place('Porcelain',6.588,7.26,1.17)
place('Vapour',6.588,7.26,1.17)
wax('Votive',4.547,6.862,1.168,1.302)
light(4.855,6.422,1.983,208,3.84)
prop('Stool',5.914,6.213,.487,.487,.17,1.127)
for x,y,a in [(-7.496,6.319,1.442),(8.221,3.382,1.587),(-6.326,-7.826,.237),(5.711,-8.252,-.117)]:
 prop('Coffer',x,y,1.759,.906,a)
 prop('Cask',x+1.612*cos(a),y+1.612*sin(a),1.027,1.027,0,1.094)
 wax('Votive',x+1.612*cos(a),y+1.612*sin(a)-.318,1.333,1.147)
 light(x+1.612*cos(a),y+1.612*sin(a)-.55,2.021,142,3.865)
 prop('Satchel',x-1.42*cos(a),y-1.42*sin(a),.89,.51,a,1.127)
 place('Scree',x+.732*sin(a),y-.732*cos(a),.01,a)
for x,y in [(8.492,-6.904),(8.593,-5.821),(-3.628,-8.413),(8.294,6.782)]:
 prop('Pail',x,y,.742,.742,.61)
 prop('Grain',x-.741,y-.316,.638,.638)
for x,y in [(-3,-1),(2,2),(4,-4),(-2,-6),(-3,5)]:light(x,y,5.133,477,9.73,False)
light(-6.481,-.393,2.964,167,3.009)
light(-4.42,-.393,3.764,287,5.235)
begin()
for s in [-1,1]:
 board('Elm',0,s*.16,.668,2.839,.314,.104)
 box('Umber',s*1.092,0,.314,.164,.494,.622)
 box('Chestnut',s*1.092,0,.076,.242,.674,.141)
 for t in [-1,1]:nail(s*1.094,t*.197,.721)
box('Chestnut',0,0,.302,2.522,.113,.141)
finish('Bench')
for x,y,a in [(-1.221,-7.471,.036),(6.523,-2.131,pi/2)]:
 prop('Bench',x,y,2.831,.633,a)
 place('Stack',x-.76*cos(a),y-.76*sin(a),.724,a,.77)
 wax('Votive',x+.85*cos(a)+.32*sin(a),y+.85*sin(a)-.32*cos(a),.723,.99,a)
 light(x+.85*cos(a),y+.85*sin(a),1.324,93,3.02)
begin()
for s in [-1,1]:
 box('Elm',s*.922,0,.796,.167,.178,1.588)
 box('Umber',s*.922,0,.104,.211,.853,.205)
 for z in [.26,1.418]:box('Iron',s*.922,0,z,.195,.211,.095)
for z in [.233,1.202]:box('Chestnut',0,0,z,2.106,.215,.177)
for i in range(6):
 x=(i-2.5)*.291;h=rand(1.688,2.211)
 line('Elm',(x,-.232,.026),(x,-.142,h),.042,11)
 for z in [h-.108,h-.054,h]:line('Bronze',(x,-.147,z),(x,-.147,z+.031),.055,10)
 solid([[(x+dx,-.141+dy,z) for dx,dy in [(r,0),(0,.044),(-r,0),(0,-.044)]] for z,r in [(h,.031),(h+.141,.108),(h+.433,.003)]],'Silver')
for x in [-.501,.531]:
 for k,r,d in [('Iron',.503,.076),('GarnetCloth',.461,.091),('Bronze',.167,.126)]:turned_front(k,x,-.287,.531,r,d)
 lump('Iron',x,-.43,.531,.129,.072,.129)
 for j in range(16):
  a=tau*j/16
  lump('Bronze',x+.476*cos(a),-.381,.531+.476*sin(a),.022,.025,.023)
finish('Spears')
prop('Spears',8.704,-2.428,2.106,.88,-pi/2)
place('HearthMat',7.601,-2.441,0,pi/2,1.137)
place('HearthMat',-3.426,-.527,0,pi/2,1.182)
light(7.633,-2.613,2.636,165,3.415,False)
data=dict(materials=extra,reuse=reuse,objects=instances,lights=lights,bounds=bounds,start=[0,-3.51],shared=sorted({n for n,*_ in instances if not (out/('SM_EV_'+n+'.fbx')).exists()}))
(out/'Edsvad.json').write_text(json.dumps(data,indent=1))
preview=root/'SourceArt/Previews';preview.mkdir(parents=True,exist_ok=True)
sc.world=b.data.worlds.new('Nightfall');sc.world.use_nodes=True
sc.world.node_tree.nodes.get('Background').inputs[0].default_value=(.053,.057,.068,1)
wn=sc.world.node_tree
ray=wn.nodes.new('ShaderNodeLightPath')
mix=wn.nodes.new('ShaderNodeMixShader')
dark=wn.nodes.new('ShaderNodeBackground')
dark.inputs[0].default_value=(.003,.003,.004,1)
wn.links.new(ray.outputs[0],mix.inputs[0])
wn.links.new(wn.nodes.get('Background').outputs[0],mix.inputs[1])
wn.links.new(dark.outputs[0],mix.inputs[2])
wn.links.new(mix.outputs[0],wn.nodes.get('World Output').inputs[0])
b.ops.object.camera_add();cam=b.context.object;sc.camera=cam
sc.render.engine='CYCLES';sc.cycles.samples=6;sc.cycles.use_denoising=True
sc.render.resolution_x=1504;sc.render.resolution_y=940;sc.render.resolution_percentage=100
sc.view_settings.exposure=1.02
b.context.preferences.filepaths.save_version=0
for name,x,y,z,dist,fov,tilt,pan in [('Room',0,0,1.05,64,30,54,47),('Ship',-6.49,-.517,1.817,11.876,55,72,70),('Paving',-2.294,1.854,.013,6.11,51,43,47),('Blade',-6.46,-.52,1.871,4.389,48,25,71),('Gate',.31,8.045,2.079,10.204,54,73,23)]:
 if '--wear' in __import__('sys').argv and name=='Blade':continue
 if '--quick' in __import__('sys').argv and name!='Room':continue
 cam.data.angle=radians(fov)
 cam.rotation_euler=(radians(tilt),0,radians(pan))
 cam.location=V((x,y,z))+cam.rotation_euler.to_matrix()@V((0,0,dist))
 if name=='Room':b.ops.wm.save_as_mainfile(filepath=str(out/'Edsvad.blend'),compress=True,relative_remap=True)
 sc.render.filepath=str(preview/('EV_'+name+'.png'));b.ops.render.render(write_still=True)
print('COMPLETE',len(instances))
