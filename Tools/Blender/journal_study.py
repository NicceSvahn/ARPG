"""Journal study. Metres, north +Y. Run via Blender --background --factory-startup."""
import bpy as b, bmesh, json, random as R
import numpy as np
from math import *
from mathutils import Vector as V
from pathlib import Path
b.ops.wm.read_factory_settings(use_empty=True)
sc=b.context.scene
root=Path(__file__).resolve().parents[2]
out=root/'SourceArt/Environment/JournalStudy'
out.mkdir(parents=True,exist_ok=True)
R.seed(381)
rand=R.uniform
# Seamless colour and relief fields in linear space
rng=np.random.default_rng(42);N=1024
def grain(h,w):
 def smooth(a,n):
  t=np.arange(N)*n/N;i=t.astype(int);t-=i;t=t*t*(3-2*t)
  return a[:,i]*(1-t)+a[:,(i+1)%n]*t
 return smooth(smooth(rng.normal(size=(h,w)),w).T,h).T
y,x=np.indices((N,N))/N
rock=sum(grain(k,k)*v for k,v in [(5,.13),(16,.085),(48,.08),(105,.073),(300,.08),(512,.05)])
wood=x+.008*grain(4,8)+.004*grain(12,21)+.002*grain(32,43)
for cx,cy,r in [(.2,.37,.09),(.77,.74,.054),(.46,.13,.04),(.35,.91,.05)]:
 d=((x-cx+.5)%1-.5);v=((y-cy+.5)%1-.5)
 wood+=d*.85*np.exp(-(d*d+v*v*.32)/r**2)
grainline=np.sin(wood*221+np.sin(wood*91)*1.8)
oak=.1*grain(5,48)+.037*grain(52,221)+.055*grainline-.16*np.maximum(0,grainline)**12+.042*np.cos(wood*643)+.05*grain(8,19)+.13*grain(3,6)
maps={}
for name,f in [('Hide',.115*grain(5,6)+.06*grain(16,16)+.047*grain(70,80)-.085*np.abs(grain(211,162))+.034*grain(622,510)),('Stone',rock*.73),('Oak',oak),('Weave',.045*(np.cos(x*1570)+np.cos(y*1570))+.064*grain(8,9)+rock*.31)]:
 dy,dx=np.gradient(f)
 vec=np.stack([-dx*1.45,-dy*1.45,np.ones_like(x)],2)
 vec/=np.linalg.norm(vec,axis=2,keepdims=True)
 for suffix,arr in [('',np.clip(.62+f,.12,1)[:,:,None]**.4545),('_Normal',vec*.5+.5)]:
  key=name+suffix
  im=b.data.images.new('T_JS_'+key,N,N,is_data=bool(suffix))
  px=np.ones((N,N,4),dtype='f');px[:,:,:3]=arr
  im.pixels.foreach_set(px.ravel());im.filepath_raw=str(out/(im.name+'.png'));im.file_format='PNG';im.save();maps[key]=im
palette={};mats={}
def mat(k,h,rough=.75,metal=0,tex='Stone',emit=0):
 c=[(v/255)**2.2 for v in bytes.fromhex(h)]
 palette[k]=(c,rough,metal,tex,emit)
 m=b.data.materials.new(k);m.use_nodes=True;mats[k]=m
 p=m.node_tree.nodes.get('Principled BSDF').inputs
 for name,val in [('Base Color',(*c,1)),('Roughness',rough),('Metallic',metal),('Emission Color',(*c,1)),('Emission Strength',emit)]:p[name].default_value=val
 if tex:
  def node(kind):return m.node_tree.nodes.new('ShaderNode'+kind)
  link=m.node_tree.links.new
  a=node('TexImage');a.image=maps[tex];a.location=(-740,230)
  mix=node('MixRGB');mix.blend_type='MULTIPLY';mix.inputs[0].default_value=1;mix.inputs[1].default_value=(*c,1);mix.location=(-420,230)
  link(a.outputs[0],mix.inputs[2]);link(mix.outputs[0],p['Base Color'])
  n=node('TexImage');n.image=maps[tex+'_Normal'];n.location=(-740,-150)
  bump=node('NormalMap');bump.location=(-400,-140);link(n.outputs[0],bump.inputs[1]);link(bump.outputs[0],p['Normal'])

for k,h in dict(Pine='955939',Elm='774132',Bark='462927',Chestnut='643729',Floor='755142',Dusky='63463d',Umber='826049',Cut='bc8654').items():mat(k,h,.66,0,'Oak')
for k,h in dict(Ash='786455',Granite='504745',Rock='695947',Plaster='97816b',Ink='1b1416',Bone='dec49c',Pot='654033',Ivory='ead69d',Paper='cfac72',Tea='ab7945').items():mat(k,h)
for k,h in dict(Sage='7c7862',Trim='b39c74',Hem='5d5647',Wine='61312b',Rug='363b35',Olive='585e4f',Twine='aa8a5a').items():mat(k,h,.91,0,'Weave')
for k,h in dict(Oxblood='9a2919',Scar='cb5527',Spine='4a1813',Tool='671e14').items():mat(k,h,.51,0,'Hide')
mat('Iron','473a32',.47,.56);mat('Bronze','9c6434',.43,.57);mat('Gold','eeb761',.37,.66);mat('Silver','bdb39b',.4,.64)
mat('Garnet','a2160c',.19,.25,None,.23);mat('Ember','ff5719',.43,0,None,2.1)
mat('Mist','82796b',.9,0,None,.12)
library={};instances=[];lights=[];bounds=[]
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
 ob=b.data.objects.new('SM_JS_'+name,mesh);sc.collection.objects.link(ob)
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
 if name in ('Pall','Satchel','Porcelain','Cord','Vapour'):
  for p in mesh.polygons:p.use_smooth=True
 b.context.view_layer.objects.active=ob;ob.select_set(True)
 b.ops.export_scene.fbx(filepath=str(out/(ob.name+'.fbx')),use_selection=True,object_types={'MESH'},bake_anim=False,mesh_smooth_type='FACE',path_mode='STRIP')
 ob.select_set(False);library[name]=mesh;sc.collection.objects.unlink(ob)
def place(name,x,y,z=0,a=0,s=1):
 ob=b.data.objects.new(name,library[name]);sc.collection.objects.link(ob)
 ob.location=(x,y,z);ob.rotation_euler.z=a;ob.scale=(s,s,s)
 instances.append((name,x,y,z,-degrees(a),s))
def light(x,y,z,p,r,warm=True):
 p*=1
 lights.append([x,y,z,p,r,warm])
 b.ops.object.light_add(type='POINT',location=(x,y,z))
 l=b.context.object;l.data.energy=p*.087;l.data.color=(1,.45,.16) if warm else (.64,.73,.96);l.data.shadow_soft_size=.061;l.select_set(False)




# The approved cluster is linked in UE and appended for Blender previews.
with b.data.libraries.load(str(out.parent/'Props/LeahCandles/LeahCandles.blend')) as (src,asset):
 asset.meshes=['SM_LC_Votive']
library['Votive']=asset.meshes[0]
for im in b.data.images:
 if im.name.startswith('T_LC_'):im.filepath=str(out.parent/'Props/LeahCandles'/(im.name+'.png'))
def single(name,H,lean):
 vs=[];fs=[]
 def reset():
  nonlocal vs,fs
  vs=[];fs=[]
 def shell(rows):
  start=len(vs);n=len(rows[0])
  fs.append(tuple(range(start+n-1,start-1,-1)))
  for row in rows:
   p=len(vs);vs.extend(row)
   if p!=start:
    for j in range(n):
     k=(j+1)%n;fs.append((p-n+j,p-n+k,p+k,p+j))
  fs.append(tuple(range(p,p+n)))
 def tube(ps,n=10):
  rows=[]
  for j,pt in enumerate(ps):
   p=V(pt[:3]);t=(V(ps[min(j+1,len(ps)-1)][:3])-V(ps[max(0,j-1)][:3])).normalized()
   if not j:u=t.orthogonal()
   u=(u-t.dot(u)*t).normalized();v=t.cross(u)
   rows.append([p+pt[3]*(cos(i*tau/n)*u+sin(i*tau/n)*v) for i in range(n)])
  shell(rows)
 def puddle(x,y,r,z,h,seed):
  def point(i,f,k):
   a=tau*i/64
   w=r*f*(1+.11*sin(5*a+seed)+.083*sin(9*a+seed)+.052*cos(17*a+2*seed))
   return (x+w*cos(a),max(.01,y+w*.81*sin(a)),z+h*k*(1+.12*f*sin(a*7)))
  shell([[point(i,f,k) for i in range(64)] for f,k in [(.72,-.12),(.965,0),(1,.19),(.95,.44),(.66,.8),(.29,1)]])
 def make(name):
  m=b.data.meshes.new(name);m.from_pydata(vs,[],fs);m.update()
  bm=bmesh.new();bm.from_mesh(m);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(m);bm.free()
  o=b.data.objects.new(name,m);sc.collection.objects.link(o);b.context.view_layer.objects.active=o;o.select_set(True)
  return o
 reset()
 candles=[(0,8,4.76,H,lean,.24)]
 tips=[]
 for idx,(x,y,r,h,dx,dy) in enumerate(candles):
  for j in range(3):puddle(x+rand(-1.3,1.3),y+rand(-1,1),r*(2.08-.32*j),.34*j,1.56,rand(0,6))
  ph=rand(0,6)
  def skin(a,t,f=1,dz=0,l=1):
   w=r*f*(1+.033*sin(a*3+ph)+.02*sin(7*a+t*3)+.014*cos(14*a+ph-t)+.014*sin(t*16+2*a))
   rim=(.64*sin(3*a+ph)+.29*sin(7*a)+.17*cos(11*a+ph)+.52*cos(a))*t**6*l
   return (x+dx*t+w*cos(a),y+dy*t+w*sin(a),h*t+rim+dz)
  levels=[(j/20,1+.18*exp(-j/2),-.4,1) for j in range(20)]+[(1,1,-.38,1),(1,.97,0,1),(1,.88,.18,1),(1,.76,-.22,.81),(1,.61,-1.04,.34),(1,.39,-1.31,0),(1,.06,-1.28,0)]
  shell([[skin(i*tau/64,*q) for i in range(64)] for q in levels])
  tips.append((x+dx,y+dy,h-1.02))
  for j in range(23):
   a=j*tau/23+rand(-.07,.07);t0=rand(.74,.993)
   end=R.choice([.065,.11,rand(.19,.62),t0-rand(.14,.37)])
   rad=rand(.37,.91);drift=rand(-.19,.21)
   path=[]
   for i in range(16):
    f=i/15;t=t0+(end-t0)*f
    w=rad*(1-.66*exp(-f*17))*(.74+.24*cos(f*6+ph)+.12*sin(11*f)+.47*f**9)
    path.append((*skin(a+drift*f+.037*sin(f*6),t,1.006-.16*exp(-f*13),-.14),w))
   tube(path)
   u,v,z=path[-1][:3]
   tube([(u,v,z+.24,w*.92),(u,v,z-.15,w),(u,v,z-w,.24)])
 wax=make('PouredWax')
 wax.data.remesh_voxel_size=.145
 b.ops.object.voxel_remesh()
 def apply(kind,**settings):
  m=wax.modifiers.new(kind,kind)
  for k,v in settings.items():setattr(m,k,v)
  b.ops.object.modifier_apply(modifier=m.name)
 apply('SMOOTH',factor=.84,iterations=10)
 apply('DECIMATE',ratio=min(1,5200/len(wax.data.polygons)))
 apply('TRIANGULATE')
 print('Surface triangles',len(wax.data.polygons))
 wax.data.materials.append(b.data.materials['Wax'])
 mesh=wax.data;uv=mesh.uv_layers.new(name='Paint')
 n=len(mesh.vertices);xyz=np.empty((n,3),'f');norm=np.empty_like(xyz)
 mesh.vertices.foreach_get('co',xyz.ravel());mesh.vertices.foreach_get('normal',norm.ravel())
 x,y,z=xyz.T
 heat=np.zeros(n);cavity=np.zeros(n)
 for X,Y,Z in tips:
  d=((x-X)**2+(y-Y)**2+(z-Z-1.7)**2)**.5
  heat=np.maximum(heat,np.exp(-d/5.45)*1.77*(1-.85*np.exp(-((x-X)**2+(y-Y)**2)/2.13)))
  cavity+=.49*np.exp(-((x-X)**2+(y-Y)**2)/3.3-(z-Z)**2/5)
 edges=np.empty((len(mesh.edges),2),'i');mesh.edges.foreach_get('vertices',edges.ravel())
 a,c=edges.T
 curv=np.zeros(n)
 for i,j in [(a,c),(c,a)]:
  delta=xyz[j]-xyz[i]
  np.add.at(curv,i,(delta*norm[i]).sum(1)/(.001+np.linalg.norm(delta,axis=1)))
 shade=.396+.16*norm[:,2]+.086*norm[:,0]-.175*curv+.13*np.clip(z/6,0,1)-cavity
 shade+=.051*np.sin(x*1.11+y*.68+np.sin(.71*y)+z*.21)+.026*np.cos(x*3-y*2+.3*z)+.011*np.sin(x*8+y*7-z)
 paint=np.stack([shade,heat],axis=1).clip(.014,.984)
 li=np.empty(len(mesh.loops),'i');mesh.loops.foreach_get('vertex_index',li)
 uv.data.foreach_set('uv',np.asarray(paint[li],dtype='f').ravel())
 def smooth(o):
  for f in o.data.polygons:f.use_smooth=True
  o.scale=(.01,)*3
 smooth(wax)
 reset()
 for x,y,z in tips:
  tube([(x,y,z-.99,.151),(x,y,z+.62,.118),(x-.19,y,z+.92,.088)],9)
 wick=make('Wicks');wick.data.materials.append(b.data.materials['Wick']);smooth(wick)
 reset()
 for i,(x,y,z) in enumerate(tips):
  H=[3.78,3.12,2.53][i]
  tube([(x-.14+t*t*[.61,-.58,.27][i],y+.23*t,z+.72+t*H,r*H) for t,r in [(0,.039),(.12,.111),(.31,.142),(.49,.12),(.78,.059),(1,.005)]],16)
 flame=make('Flames')
 flame.data.materials.append(b.data.materials['Flame'])
 smooth(flame)
 uv=flame.data.uv_layers.new(name='Flame')
 for j,loop in enumerate(flame.data.loops):
  x,y,z=flame.data.vertices[loop.vertex_index].co
  i=min(range(1),key=lambda i:abs(tips[i][0]-x))
  uv.data[j].uv=(.18+.32*i+.004*x,.02+.94*(z-tips[i][2]-.72)/[3.78,3.12,2.53][i])
 b.context.view_layer.objects.active=wax
 b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 b.ops.object.join()
 wax.name='SM_JS_'+name;wax.data.name=wax.name
 b.ops.export_scene.fbx(filepath=str(out/(wax.name+'.fbx')),use_selection=True,object_types={'MESH'},bake_anim=False,path_mode='STRIP',mesh_smooth_type='FACE')
 wax.select_set(False);library[name]=wax.data;sc.collection.objects.unlink(wax)
single('Pillar',26,1.3)
single('Stub',10,-.6)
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

# The codex. Uneven page signatures, sewn spine, chased corner guards, horned death mask.
begin()
for j in range(32):
 z=.024+j*.00304
 box(R.choice(['Paper','Tea','Paper','Ivory']),rand(-.003,.002),rand(-.002,.002),z,.382+rand(-.004,.005),.517+rand(-.005,.004),.0032,.0007,rand(-.007,.007))
for z in [.013,.134]:
 box('Spine',0,0,z,.428,.559,.024,.01)
 box('Oxblood',0,0,z+.003,.418,.551,.024,.009)
for i in range(6):
 y=-.22+i*.088
 line('Tool',(-.203,y-.044,.074),(-.203,y+.044,.074),.073,24)
for y in [-.246,-.195,-.078,.078,.195,.246]:
 line('Spine',(-.203,y-.009,.074),(-.203,y+.009,.074),.078,24)
 line('Bronze',(-.203,y-.002,.074),(-.203,y+.002,.074),.079,24)
for x in [-.16,.16]:
 for j in range(2):
  line(['Scar','Tool'][j],(x+j*.004,-.242,.149),(x+j*.004,.242,.149),.0019)
for y in [-.24,.24]:
 line('Tool',(-.16,y,.15),(.16,y,.15),.002)
for s in [-1,1]:
 for t in [-1,1]:
  def guard(coords,k,z):
   solid([[(s*x,t*y,a) for x,y in coords] for a in [z,z+.006]],k)
  guard([(.211,.277),(.085,.277),(.136,.25),(.157,.22),(.208,.158)],'Bronze',.148)
  guard([(.202,.267),(.132,.267),(.171,.243),(.203,.2)],'Gold',.155)
  oval('Iron',s*.184,t*.25,.163,.009,.009,.004,10)
  stroke('Bronze',[(s*x,t*y,.151) for x,y in [(.016,.143),(.072,.173),(.136,.208),(.116,.155),(.13,.129),(.142,.147),(.126,.172)]],.0026)
  for j in range(6):
   a=j*.26
   oval('Gold',s*(.146-.046*cos(a)),t*(.209-.027*sin(a)),.154,.0024,.0024,.002,7)
 for j in range(19):
  y=-.221+.024*j
  line('Tea',(s*.183,y,.152),(s*.183,y+.011,.152),.0012,5)
 for j in range(7):
  y=rand(-.211,.211)
  tube('Scar',[(s*.204,y,.15,.0017),(s*.185,y+.003,.15,.0003)],5)
 y=s*.114
 box('Spine',.151,y,.154,.12,.038,.012,.003)
 box('Bronze',.216,y,.079,.014,.042,.154,.004)
 box('Gold',.19,y,.161,.064,.043,.009,.003)
 for x in [.115,.193]:oval('Iron',x,y,.168,.006,.006,.004,8)
# Recessed enamel sun and filigree
turned('Iron',0,0,.148,[(0,.119),(.009,.124),(.013,.113)],48)
for r,k,w in [(.126,'Bronze',.004),(.114,'Gold',.002),(.09,'Bronze',.004)]:circle(k,0,0,.162,r,w,64)
for i in range(24):
 a=i*pi/12;x=cos(a);y=sin(a)
 tube('Gold' if i%3==0 else 'Bronze',[(x*.092,y*.092,.165,.006),(x*.112,y*.112,.166,.0015)],6)
for s in [-1,1]:
 tube('Silver',[(s*.039,.023,.173,.018),(s*.076,.039,.18,.014),(s*.079,.074,.181,.009),(s*.061,.091,.18,.006),(s*.047,.083,.177,.001)],12)
oval('Bone',0,.014,.181,.049,.051,.022)
oval('Bone',0,-.021,.18,.036,.027,.02)
for s in [-1,1]:
 oval('Ink',s*.022,.002,.201,.015,.012,.003)
 oval('Garnet',s*.022,.002,.204,.002,.002,.001,9)
 tube('Bone',[(s*.003,.001,.205,.003),(s*.013,.008,.204,.006),(s*.033,.016,.2,.006),(s*.047,.02,.192,.002)],12)
 tube('Bone',[(s*.019,-.021,.193,.003),(s*.041,-.015,.187,.007),(s*.051,.004,.184,.001)],10)
for i in range(6):box('Bone',(i-2.5)*.009,-.043,.184,.008,.024,.018,.0025)
oval('Ink',0,-.018,.199,.006,.009,.003)
for s in [-1,1]:
 box('Bronze',0,s*.15,.156,.051,.051,.008,.002,pi/4)
 box('Garnet',0,s*.15,.163,.029,.029,.012,.004,pi/4)
for i in range(3):
 x=-.091+.039*i
 tube('Wine',[(x,-.22,.061,.009),(x,-.27,.052,.009),(x+.012,-.289,.022,.008),(x+.022,-.34+i*.013,.005,.006)],5)
finish('Codex')
# Folded green-grey linen. A flat seat for the book, wrinkles concentrated at the hem.
begin()
def cloth(u,v,top=True):
 x=u*.657+.024*sin(6*v+1)*u**6+.014*v
 y=v*.413+.016*sin(7*u)*v**6+.014*sin(3*u)
 t=max(abs(u),abs(v))
 h=(.014*sin(19*u+3*v)+.012*sin(14*v+3*u)+.007*cos(32*v+7*u))*t**4
 z=.078-.027*t**8+h if top else .006+.004*t**4
 return x,y,z
def surface(fn,m,n,k):
 prev=None
 for i in range(m+1):
  a=ring([fn(2*i/m-1,2*j/n-1) for j in range(n+1)])
  if prev:
   for j in range(n):face([prev[j],a[j],a[j+1],prev[j+1]],k)
  prev=a
surface(cloth,66,50,'Sage')
for s in [-1,1]:
 for axis in [0,1]:
  def edge(f,t):return cloth(f,s*t) if axis else cloth(s*t,f)
  path=[edge(i/40-1,1) for i in range(81)]
  stroke('Sage',path,.012)
  stroke('Trim',[edge(i/40-1,.944) for i in range(81)],.0024)
  for j in range(60):
   f=j/30-1
   line('Hem',edge(f,.907),edge(f+.018,.907),.0016,5)
  a=ring(path)
  for i in range(1,5):
   q=ring([(x-.009*i*axis*s,y-.009*i*(1-axis)*s,z*(1-i/4)+.003*i) for x,y,z in path])
   for j in range(80):face([a[j],a[j+1],q[j+1],q[j]],'Hem' if i==2 else 'Sage')
   a=q
finish('Pall')
begin()
for j in range(5):
 y=(j-2)*.215
 board(['Elm','Chestnut','Pine','Elm','Chestnut'][j],0,y,.965,2.944+rand(-.018,.018),.21,.074)
 for s in [-1,1]:
  nail(1.233*s,y,.999)
  for i in range(5):
   x=rand(-1.36,1.36);v=y+rand(-.094,.094)
   tube('Cut' if i%3==0 else 'Bark',[(x,v,1.003,.0004),(x+.046,v+.002,1.003,.0015),(x+.108,v,1.003,.0003)],4)
for s in [-1,1]:
 box('Chestnut',0,s*.41,.846,2.44,.073,.184,.009)
 box('Bark',0,s*.448,.764,2.41,.016,.029,.006)
 box('Elm',1.208*s,0,.833,.12,.94,.198)
 box('Elm',1.208*s,0,.21,.076,.89,.081)
 for t in [-1,1]:
  x=1.214*s;y=.403*t
  turned('Chestnut',x,y,0,[(0,.078),(.053,.081),(.107,.048),(.146,.057),(.186,.068),(.248,.062),(.32,.048),(.64,.066),(.68,.083),(.738,.072),(.77,.085),(.92,.088)],18)
  for z in [.155,.695]:circle('Iron',x,y,z,.069,.009,20)
  stroke('Elm',[(x,y,.45),(.93*s,y,.767)],.04)
box('Bark',0,0,.26,2.47,.067,.088)
finish('Desk')
begin()
for j in range(4):
 t=j*pi/2+.24
 x=cos(t);y=sin(t)
 tube('Elm',[(x*.239,y*.239,0,.026),(x*.227,y*.227,.061,.029),(x*.2,y*.2,.265,.022),(x*.155,y*.155,.56,.035)],12)
 line('Chestnut',(.203*x,.203*y,.237),(-.203*y,.203*x,.237),.018,10)
turned('Pine',0,0,0,[(.538,.21),(.554,.247),(.585,.253),(.612,.236)],40)
circle('Bark',0,0,.565,.248,.007)
for i in [-1,1]:
 line('Bark',(-.213,i*.092,.611),(.213,i*.092,.611),.0028)
 for j in [-1,1]:nail(j*.139,i*.092,.609)
finish('Stool')

begin()
for s in [-1,1]:
 stroke('Elm',[(s*.418,.207,-.05),(s*.418,.2,-.372),(s*.418,.093,-.206),(s*.418,-.018,-.077)],.037)
 box('Iron',s*.418,.12,-.077,.063,.323,.044)
board('Elm',0,.153,-.036,1.22,.328,.072)
finish('Shelf')
begin()
board('Chestnut',0,.137,-.043,1.84,.302,.084)
for x in [-.71,.71]:
 box('Elm',x,.178,-.281,.109,.137,.456)
 stroke('Bark',[(x,.17,-.374),(x,.023,-.082)],.034)
finish('LongShelf')
begin()
for i in range(20):
 y=(i-9.5)*.381
 for j in range(3):
  box(R.choice(['Umber','Floor','Dusky']),3.4*(j-1)+.26*(i%3),y,-.061,3.396,.376,.12,.007)
  for s in [-1,1]:nail(s*1.62+.26*(i%3),y,.001)
box('Bark',0,0,-.17,10,8,.12)
finish('Floor')
begin()
box('Plaster',0,.084,1.82,6,.193,3.64)
box('Bark',0,-.042,.69,6,.141,.129)
for j in range(3):
 for i in range(13):
  box(R.choice(['Rock','Ash','Granite']),.483*(i-6)+.209*(j%2),-.013,.112+j*.21,.48,.22,.209,.029,rand(-.019,.019))
for i in range(55):
 x=rand(-2.87,2.87);z=rand(.77,3)
 tube('Rock',[(x,-.013,z,.002),(x+.012,-.013,z+.056,.004),(x+.002,-.013,z+.136,.001)],5)
for z in [2.91,3.52]:box('Bark',0,-.066,z,6,.21,.176,.025)
for x in [-2.4,-1.6,-.8,0,.8,1.6,2.4]:box('Chestnut',x,-.048,3.22,.064,.109,.56)
finish('Plaster')
begin()
box('Bark',0,0,1.81,.213,.232,3.62,.026)
for i in range(6):
 box(['Rock','Ash','Granite'][i%3],0,0,i*.179+.09,.426,.46,.177,.034,rand(-.044,.044))
box('Ash',0,0,1.11,.501,.522,.116,.026)
for z in [1.32,2.83]:box('Iron',0,0,z,.234,.259,.062,.007)
finish('PillarBase')
begin()
turned('Pot',0,0,0,[(0,.068),(.018,.087),(.038,.081),(.069,.108),(.124,.107),(.17,.072),(.194,.079),(.208,.099),(.219,.093),(.215,.073),(.144,.055)],34)
for z,r in [(.071,.109),(.188,.08),(.214,.096)]:circle('Bronze',0,0,z,r,.004)
turned('Ink',0,0,.194,[(0,.069),(.004,.071)])
for i in range(16):
 a=i*2.39;r=rand(.036,.131)
 p=(r*cos(a)*.23,r*sin(a)*.23,.155);q=(r*cos(a),r*sin(a),rand(.369,.594))
 line('Bark',p,q,.006)
 if i%3==0:oval('Ember',*q,.006,.006,.008,8)
finish('Porcelain')
begin()
turned('Bronze',0,0,0,[(0,.12),(.018,.15),(.031,.153),(.044,.109),(.051,.093),(.087,.132),(.114,.162),(.126,.172),(.13,.162),(.077,.071)])
circle('Gold',0,0,.119,.168,.005)
for i in range(24):
 t=tau*i/24
 oval('Iron',.121*cos(t),.121*sin(t),.097,.011,.011,.011,7)
finish('Bowl')
begin()
for i in range(8):
 r=.085+i*.011
 stroke('Twine',[(r*cos(j*tau/44),-.024*i,.98+r*sin(j*tau/44)*1.25) for j in range(45)],.013)
stroke('Twine',[(-.143,-.126,.95),(-.138,-.157,.81),(-.095,-.165,.643),(-.091,-.15,.496),(-.104,-.159,.27),(-.09,-.153,.086),(-.07,-.24,.031),(.08,-.32,.016),(.28,-.43,.017)],.013)
for j in range(6):
 stroke('Twine',[(.26,-.429,.019),(.31,-.444+j*.007,.013),(.381,-.456+.011*j,.012)],.004)
line('Iron',(0,.061,1.134),(0,-.26,1.134),.023)
finish('Cord')
begin()
def parcel(t,u):
 a=pi*t;sz=sin(pi*(u+1)*.5)**.38
 def f(q):return copysign(abs(q)**.54,q)
 fold=1+.046*cos(12*a+u)+.028*sin(23*a+2*u)-.122*exp(-((u-.38)/.059)**2)-.102*exp(-((u+.42)/.05)**2)
 return .442*u,.269*f(cos(a))*sz*fold,.168+.186*f(sin(a))*sz*fold
surface(parcel,64,76,'Olive')
for x in [.38,-.42]:stroke('Twine',[parcel(i/40-1,x) for i in range(81)],.011)
finish('Satchel')
begin()
turned('Rug',0,0,.005,[(0,1.47),(.015,1.501),(.021,1.48)],96)
for r,k,t in [(1.15,'Hem',.007),(1.2,'Hem',.015),(1.35,'Olive',.011),(1.411,'Hem',.013),(1.44,'Hem',.007)]:circle(k,0,0,.026,r,t,120)
for j in range(80):
 a=tau*j/80
 stroke('Hem',[(r*cos(a+u),r*sin(a+u),.028) for r,u in [(1.24,0),(1.31,.029),(1.38,0),(1.31,-.029),(1.24,0)]],.004,4)
finish('Medallion')
begin()
for i in range(4):
 a=i*1.81
 pts=[]
 for j in range(40):
  t=j/39
  pts.append((.035*sin(a+6*t)+.042*t*sin(t*7+a)+.051*t,.039*cos(7*t+a),.427+.577*t,.002+.006*sin(t*pi)))
 tube('Mist',pts,7)
finish('Vapour')
mist=mats['Mist'];nodes=mist.node_tree.nodes;links=mist.node_tree.links
mix=nodes.new('ShaderNodeMixShader');mix.inputs[0].default_value=.092
links.new(nodes.new('ShaderNodeBsdfTransparent').outputs[0],mix.inputs[1]);links.new(nodes.get('Principled BSDF').outputs[0],mix.inputs[2])
links.new(mix.outputs[0],nodes.get('Material Output').inputs[0])
place('Floor',0,0);place('Plaster',0,1.23);place('Plaster',1.96,0,0,-pi/2)
for x,y in [(-2.02,1.08),(.28,1.1),(1.86,1.11),(1.88,-1.07)]:place('PillarBase',x,y)
place('Desk',0,0);place('Pall',.037,-.046,1.008,-.064);place('Codex',.071,-.06,1.093,.678,1.09)
place('Stool',.097,-.926,.027,.33)
place('Medallion',0,-.51)
place('Satchel',-1.994,.104,.021,.12);place('Satchel',-2.23,-.264,.022,-.36,.77)
place('Cord',-1.63,1.03)
place('Bowl',-.911,.11,1.006,0,.91)
# Each ledge is authored from its front lip.
place('Shelf',-.99,.826,2.273)
place('Shelf',1.574,.297,2.154,-pi/2)
place('LongShelf',.016,.512,1.498)
def wax(n,x,y,z,s,a=0):
 if n=='Votive':x+=.018*sin(a);y-=.018*cos(a)
 place(n,x,y,z,a,s)
 h=dict(Pillar=.283,Stub=.125,Votive=.331)[n]*s
 light(x-.021*s*sin(a),y+.066*s*cos(a),z+h+.036,3.5*s*s*(1.9 if n=='Votive' else 1),.84*s)
wax('Votive',-.783,.826,2.273,1.01)
wax('Pillar',-1.41,.84,2.273,.831);wax('Stub',-1.16,.842,2.273,.866)
wax('Pillar',1.58,.74,2.154,1.16,-pi/2)
wax('Votive',1.574,.249,2.154,.86,-pi/2)
wax('Votive',-.671,.512,1.498,.786)
wax('Stub',-.393,.52,1.498,.93);wax('Stub',-.21,.52,1.498,1.24)
wax('Pillar',.067,.51,1.498,1.18);wax('Votive',.61,.512,1.498,.949)
wax('Pillar',1.134,.164,1.007,1.194)
wax('Votive',-1.213,-.525,1.007,.634)
wax('Stub',-1.241,-.213,1.007,1.1)
wax('Pillar',-1.022,-.177,1.009,.692)
for x,y,z,s in [(-1.32,.297,1.006,1.13),(1.753,-.126,2.154,.97)]:
 for n in ['Porcelain','Vapour']:place(n,x,y,z,0,s)
begin()
for j in range(7):
 x=rand(-.071,.071);length=rand(.056,.217)
 tube('Tea',[(x,.059,.011,.014),(x,.018,.009,.017),(x,-.008,-.004,.012),(x-.006,-.009,-.038,.009),(x-.004,-.009,-length,.003)],9)
finish('Runoff')
place('Runoff',.056,.496,1.5)
place('Runoff',-.709,.497,1.5,0,.74)
light(-.67,-1.23,3.61,185,5,False);light(.21,-.317,1.94,43,1.84)
light(-2,-2.61,1.72,91,5,False)
light(.61,-1.67,1.34,39,3,False)
bounds=[(0,0,3,1.09),(0,1.27,6,.33),(1.98,0,.35,6),(.097,-.926,.45,.45),(-2.01,.12,1,.97),(-3.17,0,.24,7),(0,-3.38,7,.28)]
data=dict(materials=palette,objects=instances,lights=lights,bounds=bounds,start=[-2.71,-2.62])
(out/'JournalStudy.json').write_text(json.dumps(data,indent=1))
for im in maps.values():im.filepath='//'+im.name+'.png'
sc.world=b.data.worlds.new('After hours');sc.world.use_nodes=True
sc.world.node_tree.nodes.get('Background').inputs[0].default_value=(.117,.127,.158,1)
b.ops.object.camera_add();cam=b.context.object;sc.camera=cam
sc.render.engine='CYCLES';sc.cycles.samples=9;sc.cycles.use_denoising=True
sc.render.resolution_x=1160;sc.render.resolution_y=1080;sc.render.resolution_percentage=100
sc.view_settings.exposure=.64
b.context.preferences.filepaths.save_version=0
for name,x,y,z,dist,fov,tilt,pan in [('Study',0,0,1.304,10,27,51,-29),('Binding',.063,-.057,1.152,2,31,34,17),('Vigil',-.37,.476,1.622,3.25,39,68,-38)]:
 cam.data.angle=radians(fov)
 cam.rotation_euler=(radians(tilt),0,radians(pan))
 cam.location=V((x,y,z))+cam.rotation_euler.to_matrix()@V((0,0,dist))
 if name=='Study':b.ops.wm.save_as_mainfile(filepath=str(out/'JournalStudy.blend'),compress=True,relative_remap=True)
 sc.render.filepath=str(root/'SourceArt/Previews'/('JS_'+name+'.png'));b.ops.render.render(write_still=True)
print('COMPLETE',len(instances))
