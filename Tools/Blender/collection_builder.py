"""Shared toolkit for the village, inn and dungeon collections. Metres, north +Y. Run via Blender --background --factory-startup."""
import bpy as b, bmesh, json, random as R
import numpy as np
from math import *
from mathutils import Vector as V
from pathlib import Path
b.ops.wm.read_factory_settings(use_empty=True)
sc=b.context.scene
root=Path(__file__).resolve().parents[2]
import sys
pack=sys.argv[sys.argv.index('--')+1]
assert pack.isidentifier()
out=root/'SourceArt/Environment'/pack
out.mkdir(parents=True,exist_ok=True)

R.seed(pack)
rand=R.uniform
ref=out.parent/'JournalStudy'
study=json.loads((ref/'JournalStudy.json').read_text())
palette=study['materials']
with b.data.libraries.load(str(ref/'JournalStudy.blend')) as (src,asset):
 asset.meshes=list(src.meshes)
 asset.materials=list(src.materials)
library={m.name.replace('SM_JS_','').replace('SM_LC_',''):m for m in asset.meshes if m}
mats={m.name:m for m in asset.materials if m}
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
flat_uv={}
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
ledger={}
def done(name,folder,collision='',ground=True):
 global verts
 name='SM_'+name
 assert name not in ledger,name
 if ground:
  z0=min(v[2] for v in verts)
  verts=[(x,y,z-z0) for x,y,z in verts]
 span=[round(100*(max(v[j] for v in verts)-min(v[j] for v in verts)),2) for j in range(3)]
 ledger[name]=dict(folder=folder,collision=collision,size=span)
 mesh=b.data.meshes.new(name);mesh.from_pydata(verts,[],faces);mesh.update()
 ob=b.data.objects.new(name,mesh);sc.collection.objects.link(ob)
 keys=list(dict.fromkeys(ids))
 for k in keys:mesh.materials.append(mats[k])
 uv=mesh.uv_layers.new(name='Surface')
 for p,k in zip(mesh.polygons,ids):
  p.material_index=keys.index(k)
  if k=='Snow':p.use_smooth=True
  a,c,d=map(abs,p.normal)
  grain=None
  if k in ('PineGrey','BogOak','Break'):
   points=[V(verts[mesh.loops[i].vertex_index]) for i in p.loop_indices]
   grain=max([pt-points[j-1] for j,pt in enumerate(points)],key=lambda e:e.length)
   if grain.length<.05:grain=V((0,0,1))
   grain.normalize()
   across=grain.cross(p.normal).normalized()
  for i in p.loop_indices:
   x,y,z=verts[mesh.loops[i].vertex_index]
   u,v=(x,y) if d>=max(a,c) else ((y,z) if a>c else (x,z))
   size=dict(Oak=1.21,Weave=.94,Hide=.42).get(palette[k][3],1.38)
   if palette[k][3]=='Oak' and d>=max(a,c) and k not in ('Floor','Umber','Flax'):u,v=v,u
   if grain is not None:
    pos=V((x,y,z))
    u,v=across.dot(pos),grain.dot(pos)
   u+=.127;v+=.346
   if k in flat_uv:
    origin,width,height,vertical,*offset=flat_uv[k]
    if offset:x-=offset[0]
    uv.data[i].uv=(.5+x/width,((z-origin) if vertical else y)/height+.5)
   else:uv.data[i].uv=(u/size,v/size)
 bm=bmesh.new();bm.from_mesh(mesh);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bmesh.ops.triangulate(bm,faces=list(bm.faces));bm.to_mesh(mesh);bm.free()
 b.context.view_layer.objects.active=ob;ob.select_set(True)
 # Explicit FBX hulls keep doorways passable. Input bounds use metres.
 hulls=[]
 if isinstance(collision,list):
  for j,(x,y,z,w,d,h) in enumerate(collision):
   f=b.data.meshes.new('Collider')
   f.from_pydata([(x+i*w/2,y+t*d/2,z+k*h/2) for k in [-1,1] for i,t in [(-1,-1),(1,-1),(1,1),(-1,1)]],[],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
   f.update()
   a=b.data.objects.new('UCX_'+name+'_%02d'%j,f);sc.collection.objects.link(a);a.select_set(True);hulls.append(a)
 b.ops.export_scene.fbx(filepath=str(out/(ob.name+'.fbx')),use_selection=True,object_types={'MESH'},bake_anim=False,mesh_smooth_type='FACE',path_mode='STRIP')
 for a in hulls:b.data.objects.remove(a,do_unlink=True)
 ob.select_set(False)
 i=len(ledger)-1
 ob.location=((i%6-2.5)*5,(i//6)*5,0)
 begin()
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

wood=['Elm','Chestnut','Pine','Umber']
def post(x,y,z,h,r=.067,k='Elm'):
 turned(k,x,y,z,[(t*h,w*r) for t,w in [(0,.83),(.046,1.08),(.127,1.05),(.17,.79),(.28,.65),(.64,.92),(.72,1.18),(.77,.96),(.81,.8),(.83,1.08),(1,1.03)]],14)
def beam(k,p,q,w,d=None):
 p=V(p);q=V(q);delta=q-p
 i=len(verts)
 box(k,0,0,0,w,d or w,delta.length,.009)
 rot=delta.to_track_quat('Z','Y')
 verts[i:]=[tuple((p+q)/2+rot@V(v)) for v in verts[i:]]
def disk(k,p,q,r,n=24):line(k,p,q,r,n)
def hoop(k,x,y,z,r,w=.015,n=30,side=False):
 stroke(k,[(x+r*cos(a),y if not side else y+r*cos(a),z+r*sin(a)) if not side else (x,y+r*cos(a),z+r*sin(a)) for a in (i*tau/n for i in range(n+1))],w)
def arc(k,p,r,rise,w,plane='xz',ang=pi,off=0,n=22):
 x,y,z=p
 pts=[]
 for j in range(n+1):
  a=off+ang*j/n
  u=r*cos(a);v=rise*sin(a)
  pts.append((x+u,y,z+v) if plane=='xz' else ((x,y+u,z+v) if plane=='yz' else (x+u,y+v,z)))
 stroke(k,pts,w,9)
def rivets(x,y,z,n,pitch,k='Iron'):
 for i in range(n):disk(k,(x+i*pitch,y,z),(x+i*pitch,y-.011,z),.015,9)
def planktop(x,y,z,w,d,n):
 for i in range(n):
  t=y+d*((i+.5)/n-.5)
  board(wood[i%3],x,t,z,w+rand(-.018,.017),d/n-.005,.072)
  for s in [-1,1]:nail(x+s*w*.41,t,z+.036)
def vessel(k,x,y,z,r,h,profile,n=28):
 turned(k,x,y,z,[(v*h,u*r) for v,u in profile],n)
def spokes(radius,hub,w,n,center=(0,0,0),side=False):
 x,y,z=center
 for j in range(n):
  t=j*tau/n
  def pt(r):return (x if side else x+r*cos(t),y+r*cos(t) if side else y,z+r*sin(t))
  beam('Elm',pt(hub),pt(radius),w)
def relocate(i,p=(0,0,0),rx=0,ry=0,rz=0,s=1):
 from mathutils import Euler
 mat=Euler((rx,ry,rz)).to_matrix()
 verts[i:]=[tuple(V(p)+mat@V(v)*s) for v in verts[i:]]
def wheel(x,y,z,r,side=True):
 hoop('Elm',x,y,z,r,.067,46,side);hoop('Iron',x,y,z,r+.058,.021,46,side)
 spokes(r-.025,.04,.055,10,(x,y,z),side)
 dx=.125 if side else 0;dy=0 if side else .125
 disk('Umber',(x-dx,y-dy,z),(x+dx,y+dy,z),.116)
 disk('Iron',(x-dx*1.11,y-dy*1.11,z),(x+dx*1.11,y+dy*1.11,z),.068)
def chain(p,q,n,w=.061):
 a=V(p);v=(V(q)-a)/n
 for j in range(n):
  i=len(verts);arc('Iron',(0,0,0),w*.54,v.length*.68,.011,'xz' if j%2 else 'yz',tau,n=14)
  mat=v.to_track_quat('Z','Y').to_matrix()
  verts[i:]=[tuple(a+v*(j+.5)+mat@V(t)) for t in verts[i:]]
def legset(w,d,h):
 for s in [-1,1]:
  for t in [-1,1]:post(s*w,t*d,0,h)
  box('Umber',s*w,0,h-.091,.092,d*2,.128)
  box('Chestnut',0,s*d,h-.091,w*2,.085,.134)
def signboard(w,h,z):
 for j in range(4):box(['Chestnut','Elm'][j%2],0,0,z+(j-1.5)*h/4,w,.086,h/4-.005)
 for x in [-w*.42,w*.42]:
  box('Iron',x,0,z,.074,.109,h+.01)
  for s in [-1,1]:rivets(x,-.055,z+s*h*.39,1,0,'Bronze')
begin()
part=Path(__file__).with_name(pack.lower()+'.py')
exec(compile(part.read_text(encoding='utf-8-sig'),str(part),'exec'))
assert len(verts)==0
(out/'catalog.json').write_text(json.dumps(ledger,indent=1))
sc.world=b.data.worlds.new('Studio');sc.world.use_nodes=True
sc.world.node_tree.nodes.get('Background').inputs[0].default_value=(.11,.115,.132,1)
sc.render.engine='CYCLES';sc.cycles.samples=4;sc.cycles.use_denoising=True
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(out/(pack+'.blend')),compress=True,relative_remap=True)
print('CATALOG',pack,len(ledger),flush=True)
# A separate review plate normalizes each silhouette for inspection only.
if '--preview' in sys.argv:
 for i,ob in enumerate([sc.objects[n] for n in ledger]):
  x,y,z=[v/100 for v in ledger[ob.name]['size']]
  scale=min(2.5/max(x,y),2.33/max(z,.01))
  center=sum((V(p) for p in ob.bound_box),V())/8
  ob.scale=(scale,)*3;ob.rotation_euler.z=-.42
  from mathutils import Euler
  ob.location=V(((i%6-2.5)*3.25,-(i//6)*4.65,0))-(Euler((0,0,-.42)).to_matrix()@V((center.x,center.y,0)))*scale
 b.ops.mesh.primitive_plane_add(size=190,location=(0,0,-.004))
 b.context.object.data.materials.append(mats['Granite'])
 for power,orientation in [(3.54,(.52,-.22,-.6)),(1.11,(-.63,.713,.52))]:
  b.ops.object.light_add(type='SUN',rotation=orientation)
  b.context.object.data.energy=power;b.context.object.data.angle=.36
 rows=ceil(len(ledger)/6)
 b.ops.object.camera_add()
 cam=b.context.object;sc.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=20.1
 cam.rotation_euler=(radians(47),0,0)
 cam.location=V((0,-(rows-1)*2.325,1))+cam.rotation_euler.to_matrix()@V((0,0,54))
 sc.render.resolution_x=1440;sc.render.resolution_y=236*rows;sc.render.resolution_percentage=100
 sc.view_settings.exposure=.57
 sc.render.filepath=str(out.parent.parent/'Previews'/(pack+'_Sheet.png'))
 b.ops.render.render(write_still=True)
