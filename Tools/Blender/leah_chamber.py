"""Leah's chamber. Metres, north +Y. Run via Blender --background --factory-startup."""
import bpy as b, bmesh, json, random as R
import numpy as np
from math import *
from mathutils import Vector as V
from pathlib import Path
b.ops.wm.read_factory_settings(use_empty=True)
sc=b.context.scene
root=Path(__file__).resolve().parents[2]
out=root/'SourceArt/Environment/LeahChamber'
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
for im in b.data.images:
 if im.name.startswith('T_'):
  p=ref if im.name.startswith('T_JS_') else out.parent/'Props/LeahCandles'
  im.filepath=str(p/(im.name+'.png'))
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
tint('Velvet','Wine','771e2c');tint('Damask','Sage','824434')
tint('Linen','Trim','c6b89a');tint('Wheat','Tea','c28b4d')
tint('Coal','Ember','c62805',1.25);tint('Blaze','Ember','ff5107',2.8);tint('Heart','Ember','ffac30',4.5)
tint('BrassLight','Ember','ff9931',1.72)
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
 ob=b.data.objects.new('SM_CH_'+name,mesh);sc.collection.objects.link(ob)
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
 l=b.context.object;l.data.energy=p*.087;l.data.color=(1,.45,.16) if warm else (.64,.73,.96);l.data.shadow_soft_size=.061 if warm else .84;l.select_set(False)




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
def relief(x,y,z,r):
 for f,k in [(1,'Bronze'),(.88,'Cut')]:
  stroke(k,[(x+f*r*cos(t),y,z+f*r*sin(t)) for t in (i*tau/56 for i in range(57))],.009)
 stroke('Cut',[(x+cos(t)*r*(.55+.24*cos(6*t)),y,z+sin(t)*r*(.55+.24*cos(6*t))) for t in (i*tau/96 for i in range(97))],.011)
# Turned posts and a pegged frame with scalloped crest
begin()
for s in [-1,1]:
 box('Elm',s*.874,0,.406,.122,3.04,.283)
 box('Cut',s*.936,0,.479,.018,2.95,.021,.004)
 for t in [-1,1]:
  x=s*.86;y=t*1.52;h=1.33+.229*t
  turned('Chestnut',x,y,0,[(0,.094),(.083,.103),(.139,.061),(.233,.077),(.282,.101),(.583,.097),(.635,.079),(h-.14,.065),(h-.101,.096),(h-.066,.087),(h-.04,.042),(h,.066),(h+.062,.058),(h+.127,.004)],16)
  for q in [.26,.61,h-.139]:circle('Bronze',x,y,q,.087,.009)
 box('Elm',0,1.52*s,.447,1.77,.116,.277)
for j in range(11):
 x=(j-5)*.148;h=1.3+.227*cos(x*3.71)
 box('Elm' if j%2 else 'Chestnut',x,1.52,(h+.5)/2,.151,.105,h-.5,.013)
for off,k,r in [(0,'Chestnut',.067),(-.093,'Cut',.013)]:
 stroke(k,[(x,1.477,1.302+.227*cos(x*3.71)+off) for x in (i*.032 for i in range(-26,27))],r,12)
relief(0,1.453,1.224,.167)
for s in [-1,1]:relief(s*.427,1.454,1.104,.094)
for j in range(4):box('Chestnut',0,-1.538,.592+j*.096,1.65,.094,.099,.009)
box('Elm',0,-1.538,.979,1.71,.135,.091)
finish('BedFrame')
def cushion(k,x,y,z,w,d,h,lilt):
 def f(a):return copysign(abs(a)**.46,a)
 def pt(t,a):
  X=f(sin(t)*cos(a));Y=f(sin(t)*sin(a))
  wrinkle=(.006*cos(29*a+sin(7*t))+.009*sin(a*15+t*2))*sin(t)**3
  return (x+w*X+wrinkle,y+d*Y+wrinkle,z+h*f(cos(t))+lilt*Y+wrinkle-.034*cos(2*X)*cos(2*Y))
 solid([[pt(t*pi/24,tau*i/80) for i in range(80)] for t in [.05]+list(range(1,24))+[23.95]],k)
 stroke('Hem',[pt(pi/2,tau*i/80) for i in range(81)],.008)
begin();cushion('Linen',0,0,.643,.835,1.446,.177,0);finish('Mattress')
begin()
cushion('Sage',-.328,1.138,.893,.426,.265,.123,.066)
cushion('Linen',.306,1.055,.949,.431,.32,.146,.055)
finish('Pillows')
begin()
def quilt(u,v):
 x=1.09*u-.112*u**13
 y=1.186*v-.385+.061*sin(3*u+1)*max(v,0)**3
 z=.913-.442*u**12-.206*min(0,v)**14
 z+=.048*sin(8*u-3*v+.7*sin(6*v))*(.32+.68*abs(u))+.022*sin(14*u+6*v)+.052*exp(-((v-.43*u+.09)/.14)**2)
 z+=.054*exp(-((v-.93)/.084)**2)
 return x,y,z
surface(quilt,88,84,'Velvet')
for v in [-.94,-.912,.791,.827,.966]:
 stroke('Trim',[quilt(i*.02-1,v) for i in range(101)],.006)
for s in [-1,1]:
 for t in [.906,.94]:stroke('Trim',[quilt(s*t,j*.02-1) for j in range(101)],.007)
 for j in range(21):
  v=-.84+j*.077
  stroke('Damask',[quilt(s*u,v+delta) for u,delta in [(.83,0),(.866,.032),(.899,0),(.866,-.032),(.83,0)]],.006)
for j in range(67):
 x,y,z=quilt(j/33-1,-1)
 tube('Wine',[(x,y,z,.011),(x,y-.016,z-.053,.012),(x+.012,y-.019,z-rand(.068,.123),.004)])
finish('Quilt')
# Woven runner and individually knotted ends
begin()
box('Damask',0,0,.018,3.426,5.67,.031,.009)
for s in [-1,1]:
 for w,k in [(1.638,'Trim'),(1.528,'Wine'),(1.41,'Trim')]:
  box(k,s*w,0,.037,.023,5.48,.008,.003);box(k,0,s*(w+1.1),.037,w*2,.021,.008,.003)
 for i in range(22):
  y=(i-10.5)*.233
  stroke('Trim',[(s*x,y+t,.042) for x,t in [(1.44,0),(1.524,.092),(1.611,0),(1.524,-.092),(1.44,0)]],.009)
 for t in [-1,1]:
  stroke('Trim',[(s*(.057+1.32*sin(a)),t*(2.44-1.59*cos(a)),.042) for a in (i*pi/80 for i in range(41))],.014)
  ornament('Trim',s*.965,t*2,.041,.231,5)
 for j in range(105):
  x=(j-52)*.0318
  line('Twine',(x,2.818*s,.022),(x+rand(-.026,.028),s*rand(2.886,2.999),.009),.009)
ornament('Trim',0,0,.046,.823);ornament('Wine',0,0,.049,.617)
for s in [-1,1]:ornament('Trim',0,s*1.139,.041,.219,6)
finish('Runner')
begin()
def hanging(u,v):
 return (.553*u+.041*sin(3*v+u),-.145-.061*cos(u*9+v*1.5)-.021*sin(14*u+v),1.299*v+.235*abs(u)**1.6)
surface(hanging,48,38,'Velvet')
for s in [-1,1]:
 for u in [.843,.923]:stroke('Trim',[hanging(s*u,i/20-1) for i in range(41)],.009)
for v in [-.958,-.855,.851]:stroke('Trim',[hanging(i/30-1,v) for i in range(61)],.011)
for j in range(41):
 x,y,z=hanging(j/20-1,-1)
 line('Twine',(x,y,z),(x,y,z-rand(.041,.122)),.009)
line('Bronze',(-.76,-.133,1.38),(.76,-.133,1.38),.048)
finish('Curtain')

def brick(x,y,z,w,d,h):
 box(R.choice(['Ash','Rock','Granite','Rock']),x,y,z,w,d,h,rand(.026,.054),rand(-.026,.026))
# Arched fieldstone hearth
begin()
box('Ink',0,.424,.969,3.073,.155,1.94)
for s in [-1,1]:
 for j in range(7):
  if j%2:
   for i in [-1,1]:brick(s*1.168+i*.18,0,.142+j*.264,.358,1.009,.26)
  else:brick(s*1.168,0,.142+j*.264,.739,1.012,.261)
 box('Granite',s*1.187,0,.133,.94,1.195,.25,.056)
 box('Ash',s*1.17,0,1.872,.941,1.108,.163,.034)
 relief(s*1.167,-.525,1.392,.214)
 for x in [.853,1.48]:
  turned('Granite',s*x,-.511,.226,[(0,.088),(.126,.109),(.188,.071),(1.377,.075),(1.434,.113),(1.553,.104)])
for i in range(13):
 a=pi*(i+.5)/13;t=pi/26-.004
 solid([[(r*cos(v),y,.872+r*.887*sin(v)) for r,v in [(.73,a-t),(1.04,a-t),(1.04,a+t),(.73,a+t)]] for y in [-.556-rand(0,.067),.405]],R.choice(['Ash','Rock','Granite']))
for i in range(5):brick((i-2)*.616,-.574,.061,.612,1.074,.136)
board('Bark',0,0,2.003,3.542,1.298,.156)
board('Elm',0,-.024,2.124,3.746,1.351,.086)
for i in range(10):
 x=rand(-.524,.46)
 start=(x,-.868,.212)
 end=(x+rand(-.21,.2),.1,rand(.32,.68))
 line('Bark',start,end,.084,11)
 line('Cut',(x,-.876,.212),start,.069,11)
 for j in range(3):lump('Coal',x,rand(-.689,-.284),rand(.29,.571),.119,.097,.076)
for s in [-1,1]:
 line('Iron',(s*.58,-.751,.179),(s*.58,-.751,.546),.037)
 oval('Iron',s*.58,-.751,.551,.066,.066,.072)
for z in [.21,.347]:line('Iron',(-.598,-.756,z),(.598,-.756,z),.021)
finish('Fireplace')
begin()
for i in range(41):
 x=rand(-.447,.447);y=rand(-.636,-.281)
 h=rand(.423,.932)*(1.12-.72*abs(x));r=rand(.051,.125)
 tube('Heart' if i%4==0 else 'Blaze',[(x*(1-.66*t)+.079*sin(t*7+i)*t,y+.068*t,.4+h*t,.76*r*(1-t**1.3)+.0007) for t in (l/12 for l in range(13))],9)
for i in range(44):
 lump('Ember',rand(-.323,.323),rand(-.486,-.186),rand(.86,1.489),.005,.006,.014)
finish('Flames')
begin()
for x in [-.437,.428]:box('Elm',x,0,.255,.091,.66,.437)
for i in range(8):
 x=.139*(i-3.5);z=.181+.174*(i%3)
 line('Bark',(x,-.312,z),(x+.035,.316,z),.099,10)
 line('Umber',(x,-.326,z),(x,-.311,z),.081,10)
finish('Logs')
# Archive shelves, rows of aged vellum, stitched leather, loose letters
def folio(x,y,z,h,k,w=.113):
 box(k,x,y,z+h*.5,w,.346,h,.013)
 box('Paper',x,y+.025,z+h-.012,w*.77,.279,.016,.005)
 for j in [.148,.214,.79,.866]:
  box('Bronze' if j in [.148,.866] else 'Tool',x,y-.171,z+h*j,w*.98,.018,.014,.003)
 if R.random()<.54:box('Tea',x,y-.183,z+h*.56,w*.49,.009,h*.169,.003)
def tome(x,y,z,a,k):
 for dz in [.016,.124]:box(k,x,y,z+dz,.47,.334,.032,.009,a)
 box('Paper',x,y,z+.071,.434,.312,.08,.008,a)
 box(k,x+.154*sin(a),y-.154*cos(a),z+.069,.471,.046,.13,.016,a)
def letter(x,y,z,a):
 box('Linen',x,y,z,.312,.413,.004,.001,a)
 for j in range(9):
  t=.141-j*.034
  box('Ink',x-t*sin(a),y+t*cos(a),z+.003,rand(.139,.252),.005,.002,.001,a)
def row(x,y,z,n):
 for i in range(n):
  folio(x+.113*i,y,z,rand(.344,.51),R.choice(['Tool','Spine','Olive','Bark','Wine','Hem']))
begin()
for i in range(10):box('Bark',.182*(i-4.5),.227,1.314,.181,.074,2.523)
for s in [-1,1]:
 box('Elm',s*.931,0,1.331,.122,.627,2.658)
 box('Bark',s*.934,-.294,1.31,.068,.134,2.66)
 for h in [.161,2.566]:box('Chestnut',s*.928,0,h,.195,.717,.242)
for j in range(5):
 z=.123+j*.619
 board('Chestnut',0,0,z,2.044,.708,.098)
 if j==4:continue
 if j in [0,2]:
  row(-.792,-.056,z+.051,8)
  for q in range(3):tome(.504,-.102,z+.051+q*.14,rand(-.094,.13),['Wine','Olive','Spine'][q])
 else:
  row(-.151,-.061,z+.051,9)
  for q in range(j):tome(-.551,-.094,z+.051+q*.14,-.085*q,'Tool')
board('Elm',0,0,2.711,2.16,.779,.137)
finish('Books')
begin()
row(-.517,0,0,5)
for i in range(2):tome(.287,-.061,.144*i,.08+i*.18,['Wine','Olive'][i])
finish('Stack')
begin()
for i in range(5):letter(-.17+rand(-.19,.25),rand(-.113,.09),.009+i*.007,rand(-.82,.38))
tome(.707,.011,.011,-.163,'Spine')
letter(.624,.029,.161,.167)
for j in range(3):
 y=.245-.077*j
 line('Ivory',(-.766,y,.049),(-.398,y,.049),.046,17)
 line('Wine',(-.635,y,.049),(-.609,y,.049),.05,15)
finish('Letters')
begin()
box('Elm',0,0,0,1.726,.066,1.392)
box('Tea',0,-.045,0,1.573,.042,1.222)
for j in range(7):
 x=rand(-.55,.55);z=rand(-.37,.37)
 stroke('Umber',[(x+(.17+.023*sin(t*7))*cos(t),-.071,z+(.128+.02*sin(t*9))*sin(t)) for t in (i*tau/63 for i in range(64))],.006)
 for i in range(3):
  u=x+i*.055
  stroke('Bark',[(u,-.072,z),(u+.032,-.072,z+.055),(u+.059,-.072,z)],.005)
for i in range(8):
 a=i*pi/4
 line('Bark',(.511,-.073,-.372),(.511+.173*cos(a),-.073,-.372+.173*sin(a)),.005)
finish('Map')
begin()
turned('Pot',0,0,0,[(0,.118),(.04,.152),(.112,.19),(.201,.203),(.299,.146),(.337,.086),(.457,.081),(.467,.104),(.487,.105),(.495,.071),(.412,.066)],36)
for z,r in [(.15,.199),(.176,.206),(.333,.097),(.466,.108)]:circle('Bronze',0,0,z,r,.008)
stroke('Pot',[(.08,0,.406),(.176,0,.425),(.244,0,.395),(.267,0,.336),(.225,0,.26),(.17,0,.222)],.023,12)
finish('Decanter')
begin()
for i in range(15):
 t=i*tau/15
 box('Elm' if i%3 else 'Chestnut',.331*cos(t),.331*sin(t),.412,.145,.05,.824,.012,t+pi/2)
for z in [.098,.197,.681,.771]:circle('Iron',0,0,z,.362,.019)
turned('Bark',0,0,.062,[(0,.319),(.061,.32)])
stroke('Iron',[(.36*cos(t),0,.668+.478*sin(t)) for t in (i*pi/32 for i in range(33))],.014)
finish('Pail')
begin()
turned('Sage',0,0,0,[(0,.225),(.155,.344),(.419,.355),(.602,.306),(.685,.32),(.719,.28),(.67,.261)],36)
circle('Twine',0,0,.667,.311,.018)
for i in range(131):
 a=i*2.39;r=.245*sqrt(i/131)
 oval('Wheat',r*cos(a),r*sin(a),.734-.88*r*r,.025,.018,.014,7)
finish('Grain')
begin()
for i in range(3):
 x=-.228+i*.218
 oval('Wheat',x,0,.104,.125,.253,.107)
 for j in range(3):
  y=(j-1)*.101
  stroke('Paper',[(x+t,y+t*.48,.213-.17*y*y-4*t*t) for t in (.013*(l-5) for l in range(11))],.009)
finish('Bread')
begin()
for i in range(6):
 x=.095*cos(i*2.39);y=.095*sin(i*2.39);z=.125+.092*(i//3)
 oval('Oxblood' if i%2 else 'Wheat',x,y,z,.074,.071,.074)
 line('Bark',(x,y,z+.063),(x+.022,y,z+.108),.006)
finish('Fruit')
begin()
turned('Iron',0,0,0,[(0,.279),(.051,.274),(.095,.183),(.174,.121),(.223,.144),(.262,.069),(.417,.038),(1.192,.042),(1.221,.11),(1.305,.146),(1.359,.098),(1.531,.052)])
for j in range(4):
 t=j*pi/2
 stroke('Bronze',[(r*cos(t),r*sin(t),z) for r,z in [(.043,1.213),(.231,1.336),(.31,1.48),(.305,1.572)]],.027,11)
 turned('Iron',.305*cos(t),.305*sin(t),1.565,[(0,.054),(.068,.131),(.083,.136)])
finish('Candelabrum')

# A centered 20m WFC footprint. Near walls are cut down for the room camera.
begin()
box('Bark',0,0,-.165,4,4,.162)
for i in range(10):
 x=(i-4.5)*.4
 cuts=[-2,rand(-1.32,1.33),2] if i%4 else [-2,2]
 for l,r in zip(cuts,cuts[1:]):
  box(R.choice(['Umber','Floor','Dusky','Floor']),x,(l+r)/2,-.051,.395,r-l-.006,.098,.009)
  for y in [l+.073,r-.073]:
   for s in [-1,1]:nail(x+s*.128,y,-.004)
  u=x+rand(-.16,.16)
  tube('Bark',[(u,l,.001,.005),(u+.014,l+.093,.001,.004),(u-.004,l+.313,.001,.001)])
finish('Boards')
begin()
box('Bark',0,0,.323,4,.363,.614)
for j in range(3):
 for i in range(7):brick((i-3)*.569,0,.112+j*.217,.564,.473,.214)
box('Elm',0,0,.689,4,.485,.109)
finish('Low')
begin()
box('Bark',0,0,1.492,.313,.376,2.978,.036)
box('Chestnut',0,-.761,2.939,.316,1.955,.263,.033)
stroke('Elm',[(0,-.16,2.067),(0,-.39,2.501),(0,-.791,2.777),(0,-1.03,2.886)],.112)
for j in range(5):brick(0,0,.115+j*.212,.519,.567,.211)
box('Ash',0,0,1.11,.612,.612,.145,.045)
for z in [1.341,2.739]:box('Iron',0,0,z,.354,.416,.089)
finish('Truss')
begin()
for j in range(11):box('Chestnut' if j%3 else 'Elm',.199*(j-5),0,1.46,.195,.142,2.92)
for s in [-1,1]:
 for j in range(10):brick(s*1.319,0,.151+.295*j,.434,.634,.293)
 for z in [.49,2.342]:
  box('Iron',0,-.094,z,2.149,.058,.103)
  for i in range(7):line('Bronze',((i-3)*.313,-.117,z),((i-3)*.313,-.146,z),.026)
box('Bark',0,0,2.956,3.376,.706,.296)
box('BrassLight',0,-.089,.046,2.198,.029,.084)
box('BrassLight',1.092,-.088,1.397,.047,.034,2.732)
stroke('Bronze',[(.619+.111*cos(i*pi/16),-.163,1.344+.111*sin(i*pi/16)) for i in range(33)],.021)
finish('Door')
for x in range(-8,9,4):
 for y in range(-8,9,4):place('Boards',x,y,0,R.choice([0,pi]))
for t in [-7.36,-2.445,2.445,7.36]:
 place('Plaster',-9.75,t,0,pi/2,.819)
 place('Plaster',t,9.75,0,0,.819)
for x in [-8,-4,0,4,8]:
 place('Low',9.75,x,0,pi/2)
 if x:place('Low',x,-9.75)
for t in [-9.61,-4.91,0,4.91,9.61]:
 place('Truss',-9.58,t,0,pi/2)
 if t>-9:place('Truss',t,9.58)
bounds.extend([(-9.75,0,.57,20),(9.75,0,.57,20),(0,9.75,20,.57),(0,-9.75,20,.57)])
prop('Door',4.071,9.288,2.96,.68)
light(5.15,8.86,1.097,267,3.79)
place('Low',0,-7.649,0,pi/2)
bounds.append([0,-7.649,.52,4.1])
place('LongShelf',.147,-7.364,1.164,pi/2,1.46)
place('Stack',.01,-7.82,1.173,pi/2,.88)
wax('Votive',.162,-6.76,1.165,1.33,pi/2)
light(.299,-6.61,1.679,58,2.36)
# Place the approved study intact, with its back wall along the partition.
def transform(x,y):return 1.48-1.11*y,5.723+1.11*x
for n,x,y,z,yaw,s in study['objects']:
 if n in ('Floor','Plaster','PillarBase'):continue
 place(n,*transform(x,y),1.11*z,pi/2-radians(yaw),1.11*s)
for x,y,z,p,r,w in study['lights']:
 light(*transform(x,y),1.11*z,p*1.42,r*1.09,w)
for x,y,w,d in study['bounds'][:5]:bounds.append([*transform(x,y),d*1.11,w*1.11])
place('Plaster',.115,5.674,0,pi/2,1.148)
place('Plaster',1.841,7.921,0,0,.576)
for y in [2.26,5.91,9.19]:place('Truss',0,y,0,pi/2,1.06)
place('Truss',3.31,7.878)
place('Curtain',.222,2.894,1.822,pi/2,.877)
bounds.extend([[0,5.69,.448,7.211],[1.776,7.933,3.516,.324]])
# Sleeping quarters
for n in ['BedFrame','Mattress','Pillows','Quilt']:place(n,-5.474,-6.216,0,pi/2,1.19)
bounds.append([-5.474,-6.216,3.82,2.24])
place('Runner',-5.648,-2.093,0,.017)
place('Runner',5.39,.31,0,-.04,1.133)
for n in ['Fireplace','Flames']:place(n,-8.769,-.704,0,pi/2,1.127)
bounds.append([-8.59,-.704,1.861,3.71])
prop('Logs',-8.8,-3.017,1.04,.73,pi/2)
light(-5.81,-6.27,3.37,110,4.0,False)
light(-7.515,-.71,1.041,649,5.3)
light(-7.864,-.61,2.221,115,3.341)
place('Stack',-8.656,-1.715,2.451,pi/2)
wax('Votive',-7.992,.273,2.449,1.24,pi/2)
place('Curtain',-9.42,1.869,1.96,pi/2,.998)
for x,y,a in [(-9.091,-7.842,pi/2),(-9.091,4.943,pi/2),(-2.44,9.07,0),(7.61,9.092,0)]:
 prop('Books',x,y,2.058,.723,a)
 place('Decanter',x,y,2.786,0,1.134)
place('Map',-7.437,9.574,1.799)
place('LongShelf',-8.99,-5.683,1.781,pi/2)
wax('Votive',-8.983,-5.41,1.781,1.092,pi/2)
place('Stack',-9.143,-5.99,1.781,pi/2,.758)
place('Curtain',-1.134,9.353,1.74,0,.884)
for x,y,a in [(-5.455,8.123,0),(5.397,-6.327,.581)]:
 prop('Desk',x,y,2.84,1.04,a,1.164)
 prop('Stool',x+sin(a)*1.103,y-cos(a)*1.103,.451,.451,a,1.159)
 def at(u,v,x=x,y=y,a=a):return x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a)
 wax('Votive',*at(-1.319,-.62),1.17,1.06,a)
 light(*at(-1.312,-.739),1.769,98,3.161)
 place('Decanter',*at(1.377,.288),1.17,a,.857)
 if not a:
  place('Medallion',x,y-.414,0,0,1.33)
  place('Letters',x,y,1.17,.102,1.151)
  place('Porcelain',x-.812,y+.341,1.17)
  place('Vapour',x-.812,y+.341,1.17)
  light(-5.454,7.48,2.746,102,3.61,False)
 else:
  place('Bread',*at(.36,-.04),1.17,a,1.167)
  for n in ['Bowl','Fruit']:place(n,*at(-.529,.154),1.17,a,1.399)
  prop('Stool',*at(-.95,1.05),.47,.47,0,1.07)
  place('Bowl',*at(1.037,-.281),1.17,0,1.128)
for x,y in [(-7.825,-4.663),(8.191,-3.354)]:
 prop('Candelabrum',x,y,.551,.551)
 for j in range(4):
  t=j*pi/2
  wax('Pillar' if j%2 else 'Stub',x+.305*cos(t),y+.305*sin(t)-.069,1.65,.823)
 light(x,y,2.084,162,3.933)
for x,y in [(1.26,-8.132),(1.796,-8.916),(1.456,-7.031),(8.51,.021),(-8.118,8.48),(8.861,7.666)]:
 prop('Satchel',x,y,.82,.412,rand(-.17,.17),1.374)
 prop(R.choice(['Grain','Pail']),x-.867,y-.493,.62,.62,rand(-.31,.31),rand(.745,1.09))
for x,y in [(-2,-1),(-4.3,-5.36),(-5.6,5),(5.1,1),(4.6,-5.1)]:
 light(x,y,4.84,542,9,False)
# Cooperage. Slightly unequal staves with chamfered ends, inset head and peened hoops.
begin()
def radius(z):return .425+.091*sin(pi*z/1.26)
for i in range(18):
 a=i*tau/18;offset=rand(-.004,.004)
 rows=[]
 for z in [0,.013,.15,.32,.51,.69,.92,1.1,1.24,1.26]:
  r=radius(z)+offset
  if z in (0,1.26):r-=.009
  rows.append([(d*cos(a+t),d*sin(a+t),z) for d,t in [(r-.047,-.169),(r-.006,-.169),(r,-.152),(r,.152),(r-.006,.169),(r-.047,.169)]])
 solid(rows,R.choice(['Elm','Chestnut','Pine','Elm']))
turned('Bark',0,0,0,[(.012,.393),(.6,.483),(1.191,.401)])
for j in range(-3,4):
 y=j*.108
 solid([[(sqrt(.386**2-(y+t)**2)*s,y+t,z) for s,t in [(1,-w),(1,w),(-1,w),(-1,-w)]] for z,w in [(1.18,.053),(1.212,.053),(1.218,.049)]],['Elm','Chestnut'][j%2])
for j,z in enumerate([.088,.346,.928,1.167]):
 r=radius(z)
 turned('Iron',0,0,z,[(h,radius(z+h)+e) for h,e in [(-.042,.009),(-.035,.021),(.035,.021),(.042,.009),(.042,-.018),(-.042,-.018)]],54)
 for i in range(9):
  a=i*tau/9+.31*j
  lump('Bronze',(r+.022)*cos(a),(r+.022)*sin(a),z,.015,.015,.016)
turned('Cut',.21,0,1.216,[(0,.054),(.02,.049)])
finish('Cask')
# Handwoven market basket with two bound loop handles.
begin()
turned('Umber',0,0,0,[(0,.26),(.034,.274)])
for i in range(24):
 t=tau*i/24
 stroke('Twine',[(r*cos(t),r*sin(t),z) for z,r in [(0,.25),(.17,.34),(.38,.384),(.442,.39)]],.013)
for i in range(15):
 z=.034+i*.028
 def weave(t):
  r=.25+.145*sin(z*3.47)+.014*cos(t*12+pi*i)
  return (r*cos(t),r*sin(t),z)
 stroke(['Trim','Twine','Twine'][i%3],[weave(j*tau/96) for j in range(97)],.016,6)
for i in range(2):
 circle('Twine',0,0,.427+i*.026,.392,.018,56)
 stroke('Twine',[((1-2*i)*(.366+.055*sin(t)),.124*cos(t),.419+.134*sin(t)) for t in (j*pi/18 for j in range(19))],.022)
turned('Bark',0,0,0,[(.24,.311),(.343,.361)])
for j in range(26):
 a=j*2.4;r=.297*sqrt(j/26)
 x=r*cos(a);y=r*sin(a);z=.515-1.42*r*r
 oval(R.choice(['Garnet','Olive','Wheat','Oxblood']),x,y,z,.076,.073,.071,12)
 line('Bark',(x,y,z+.055),(x+.012,y,z+.092),.006)
finish('Harvest')
# Linen chest with raised curved lid and brass-bound leather straps.
begin()
for s in [-1,1]:
 for t in [-1,1]:box('Bark',s*.743,t*.327,.087,.162,.151,.174)
for j in range(4):box(['Chestnut','Elm'][j%2],0,0,.19+j*.159,1.711,.827,.158,.012)
for z in [.157,.755]:box('Umber',0,0,z,1.774,.88,.083)
for j in range(-4,5):
 a=j*.259
 line('Elm',(-.861,.428*sin(a),.584+.433*cos(a)),(.861,.428*sin(a),.584+.433*cos(a)),.067,8)
for s in [-1,1]:
 x=.862*s
 solid([[(x+dx,.444*cos(a),.604+.443*sin(a)) for a in (pi*(.118+.764*j/24) for j in range(25))] for dx in [-.018,.018]],'Chestnut')
 for y in [-.426,.426]:
  box('Iron',s*.61,y,.476,.106,.039,.614,.009)
  for z in [.238,.449,.71]:lump('Bronze',s*.61,y*1.05,z,.022,.015,.022)
 for dx in [-.047,0,.047]:
  stroke('Iron',[(s*.61+dx,.46*cos(t),.586+.476*sin(t)) for t in (pi*(.114+.772*i/32) for i in range(33))],.028)
 stroke('Bronze',[(s*.886,.117*cos(t),.539-.099*sin(t)) for t in (i*pi/22 for i in range(23))],.021)
box('Bronze',0,-.459,.719,.191,.047,.236)
box('Iron',0,-.49,.713,.081,.03,.107)
lump('Bronze',0,-.521,.717,.038,.024,.036)
finish('Coffer')
# Indigo green rush mat with trellis, hand tied fringe and ochre borders.
begin()
box('Sage',0,0,.016,2.77,1.702,.028,.009)
for s in [-1,1]:
 for i,k in enumerate(['Trim','Wine','Twine']):
  box(k,0,s*(.791-i*.053),.034,2.66-i*.102,.032,.009,.002)
  box(k,s*(1.319-i*.053),0,.034,.032,1.59-i*.103,.009,.002)
 for j in range(58):
  y=(j-29)*.028
  line('Twine',(1.37*s,y,.027),(rand(1.42,1.51)*s,y+rand(-.013,.013),.011),.009)
 for j in range(9):
  x=(j-4)*.249
  stroke('Trim',[(x+u,s*(.524+v),.034) for u,v in [(-.122,0),(0,.109),(.122,0),(0,-.109),(-.122,0)]],.012)
for j in range(-1,2):ornament('Trim',j*.687,0,.036,.311 if not j else .23,6)
finish('HearthMat')
# Place settings
begin()
for x,y in [(-.079,0),(.106,.066)]:
 turned('Pot',x,y,0,[(0,.061),(.013,.072),(.144,.088),(.16,.085),(.16,.071),(.035,.054)])
 circle('Bronze',x,y,.144,.085,.005)
 stroke('Pot',[(x,y-.068-.069*sin(a),.089+.048*cos(a)) for a in (pi*i/16 for i in range(17))],.012)
turned('Ivory',-.041,.297,0,[(0,.105),(.041,.177),(.048,.179),(.052,.168),(.022,.114)])
circle('Olive',-.041,.297,.047,.155,.006)
finish('Cups')
place('HearthMat',5.03,8.067,0,.024,1.082)
place('HearthMat',5.456,-6.308,0,.581,1.502)
place('HearthMat',-2.484,-6.216,0,pi/2,.936)
prop('Coffer',-2.483,-6.16,1.76,.875,pi/2,.926,.032)
prop('Harvest',-2.327,-7.647,.796,.791,.046,.846)
prop('Coffer',-6.121,-8.936,1.765,.881,.034,1.068)
prop('Pail',-4.697,-8.78,.74,.74,.664,.822)
prop('Cask',-8.706,2.978,1.012,1.012,0,1.151)
place('Decanter',-8.831,3.027,1.402,.18,.79)
prop('Harvest',-8.007,2.336,.74,.74,0,1.039)
prop('Stool',-7.502,3.293,.49,.49,.234,1.22)
prop('Cask',2.465,-7.917,1.016,1.016,0,1.027)
prop('Cask',3.391,-8.652,1.016,1.016,0,.775)
place('Bowl',2.535,-7.971,1.251,.25,1.043)
prop('Harvest',2.613,-6.858,.76,.76,.755,1.22)
prop('Cask',8.728,5.751,1.016,1.016,0,1.259)
prop('Cask',7.634,5.297,1.016,1.016,0,.975)
prop('Cask',8.881,4.582,1.016,1.016,0,.764)
place('Stack',8.68,5.776,1.534,.456,.861)
place('Decanter',7.684,5.342,1.187,.34,.886)
prop('Harvest',7.885,4.237,.78,.78,.669,.939)
prop('Coffer',8.86,2.42,1.759,.88,-pi/2,.981)
prop('Pail',8.613,1.189,.726,.726,.34,1.134)
prop('Stool',*at(1.086,1.096),.47,.47,.681,1.117)
place('Cups',*at(-.211,-.428),1.17,.581,1.014)
place('Cups',*at(.856,.106),1.17,.471,.831)
prop('Harvest',7.43,-5.347,.78,.78,.31,1.04)
prop('Cask',8.831,-6.517,1.017,1.017,0,.913)
prop('Satchel',8.723,-7.439,.826,.42,-.104,1.244)
prop('Cask',-1.139,-8.643,1.027,1.027,0,1.029)
prop('Pail',-1.196,-7.686,.74,.74,.393,.81)

prop('Coffer',-1.993,7.532,1.767,.871,.044,.917)
light(7.294,4.289,3.61,188,5.42,False)
light(2.69,-7.313,2.83,98,4.42)
light(-3.865,-7.61,3.33,135,4.7,False)
data=dict(materials=extra,objects=instances,lights=lights,bounds=bounds,start=[0,-3.51],shared=sorted({n for n,*_ in instances if not (out/('SM_CH_'+n+'.fbx')).exists()}))
(out/'LeahChamber.json').write_text(json.dumps(data,indent=1))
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
for name,x,y,z,dist,fov,tilt,pan in [('Room',0,0,.55,62,30,54,47),('Pantry',2.48,-7.602,.841,6.51,48,59,39),('Bed',-5.99,-5.421,.898,8,46,55,49),('Hearth',-8.55,-.591,1.28,7,52,66,73),('Reading',-5.96,8.16,1.377,6.31,53,56,36),('Supper',5.397,-6.31,1.1,5,55,49,43)]:
 if '--quick' in __import__('sys').argv and name not in ('Room','Supper'):continue
 cam.data.angle=radians(fov)
 cam.rotation_euler=(radians(tilt),0,radians(pan))
 cam.location=V((x,y,z))+cam.rotation_euler.to_matrix()@V((0,0,dist))
 if name=='Room':b.ops.wm.save_as_mainfile(filepath=str(out/'LeahChamber.blend'),compress=True,relative_remap=True)
 sc.render.filepath=str(preview/('CH_'+name+'.png'));b.ops.render.render(write_still=True)
print('COMPLETE',len(instances))
