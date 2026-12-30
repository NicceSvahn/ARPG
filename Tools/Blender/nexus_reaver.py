import bpy as b, math, random, json, bmesh
from mathutils import Vector as V
from pathlib import Path
from math import sin,cos,pi
b.ops.wm.read_factory_settings(use_empty=True)
root=Path(__file__).resolve().parents[2]
out=root/'SourceArt/Weapons/NexusReaver'
random.seed(27)
palette=[
('Obsidian',(.048,.042,.085),.78,.32,0),
('Titanium',(.24,.205,.37),.82,.26,0),
('Edge',(.72,.79,1),.78,.19,.48),
('Frost',(.75,.57,1),.54,.23,.55),
('Azure',(.028,.115,.52),.62,.24,.42),
('Grip',(.018,.048,.095),.08,.55,0),
('Crystal',(.035,.31,1),.42,.17,1.15),
('Ion',(.34,.82,1),.1,.2,3),
('Storm',(.23,.52,1),0,.3,6)]
mats=[]
for name,rgb,m,r,e in palette:
 a=b.data.materials.new(name);a.use_nodes=True
 p=a.node_tree.nodes.get('Principled BSDF').inputs
 for k,v in [('Base Color',(*rgb,1)),('Metallic',m),('Roughness',r),('Emission Color',(*rgb,1)),('Emission Strength',e)]:p[k].default_value=v
 mats.append(a)
verts=[];faces=[];ids=[];ph=[]
def point(x,y,d):return ((x-1040)*.001,-d*.001,(405-y)*.001)
def ring(coords):
 i=len(verts);verts.extend(point(*v) for v in coords);return list(range(i,len(verts)))
def face(f,k):
 faces.append(f);ids.append(k if type(k)==int else k[0]);ph.append(phase if k==8 else 0)
def bridge(a,c,k):
 for i in range(len(a)):face([a[i-1],a[i],c[i],c[i-1]],k if type(k)==int else k[i%len(k)])
def inset(poly,w):
 q=list(map(V,poly));res=[]
 for i,p in enumerate(q):
  a=(p-q[i-1]).normalized();c=(q[(i+1)%len(q)]-p).normalized()
  t=(a+c).normalized();res.append(p+V((-t.y,t.x))*w/max(.38,t.dot(a)))
 return res
def plate(poly,layers,fill):
 if sum(x*v-y*u for (x,y),(u,v) in zip(poly,poly[1:]+poly[:1]))<0:poly=poly[::-1]
 for side in (-1,1):
  for j,(w,d,k) in enumerate(layers):
   a=ring([(x,y,side*d) for x,y in inset(poly,w)])
   if j:bridge(prev,a,k)
   elif side==1:bridge(back,a,k)
   else:back=a
   prev=a
  face(a,fill)
blade=[(96,536),(156,596),(204,612),(252,605),(294,574),(303,544),(274,496),(328,456),(349,393),(410,390),(441,483),(493,526),(536,546),(580,550),(674,541),(599,585),(566,625),(553,680),(497,672),(431,694),(373,736),(315,768),(259,784),(198,779),(151,752),(118,704),(99,646)]
top=[(206,166),(275,119),(346,93),(417,96),(475,120),(551,176),(620,202),(500,253),(477,202),(452,182),(430,187),(421,207),(430,230),(458,236),(492,294),(417,266),(292,318),(288,264),(272,223)]
plate(blade,[(0,1,1),(14,10,1),(20,13,2),(24,14,3),(27,14,2),(30,14,3)],3)
plate(top,[(0,1,1),(10,9,1),(15,12,2),(19,13,3)],2)
plate([(292,306),(301,252),(288,205),(255,169),(317,138),(377,130),(415,149),(397,177),(388,212),(396,247),(439,261),(465,293),(405,267)],[(0,14,1),(6,15,3),(14,16,6)],4)
plate([(323,466),(362,420),(398,442),(431,503),(472,542),(508,560),(443,555),(407,528),(380,536),(361,507)],[(0,15,4),(7,16,3)],2)
plate([(275,393),(294,308),(406,263),(474,291),(526,349),(608,383),(607,431),(497,445),(475,414),(461,471),(427,454),(378,432),(301,457)],[(0,17,0),(9,28,1),(16,31,0)],0)
def lathe(seq,n=12,y=405):
 for j,(x,r,k) in enumerate(seq):
  a=ring([(x,y+r*cos(2*pi*i/n),r*sin(2*pi*i/n)) for i in range(n)])
  if j:bridge(prev,a,k)
  else:face(a,k)
  prev=a
 face(a,k)
lathe([(486,35,0),(545,32,1),(602,25,0),(645,24,4),(655,24,1),(915,23,0),(935,25,1),(1160,28,5),(1220,30,0),(1340,42,1),(1380,22,0),(1410,26,1)])
for x,r in [(600,29),(637,27),(916,27),(1155,31),(1210,34),(1334,44),(1370,27)]:
 lathe([(x-7,r-3,0),(x-4,r,1),(x+4,r,0),(x+6,r-3,2)])
for j in range(13):
 x=928+17*j;r=26+j*.24
 lathe([(x,r-2,5),(x+2,r,4 if j%3==0 else 0),(x+14,r+1,5),(x+17,r-2,0)],16)
for j in range(7):
 x=1220+j*16;r=32+j*1.6
 lathe([(x,r,0),(x+2,r+2,1),(x+14,r+3,1),(x+16,r,0)])
def gem(x,y,seq,n=10):
 for side in [-1,1]:
  for j,(r,d,k) in enumerate(seq):
   a=ring([(x+r*sin(i*2*pi/n),y-r*cos(i*2*pi/n),side*d) for i in range(n)])
   if j:bridge(prev,a,k)
   else:face(a,0)
   prev=a
  face(a,k if type(k)==int else 6)
gem(378,401,[(102,22,0),(94,34,1),(82,41,1),(77,43,2),(72,38,0),(65,40,4),(60,45,6),(44,58,[4,6,6,4,6]),(22,66,[6,6,7,6,4]),(4,69,7)],8)
lathe([(1373,12,1),(1410,46,4),(1424,42,6),(1529,1,[4,6,4,4,6,4])],6,382)
for s in [-1,1]:
 y=382
 plate([(x,y+s*h) for x,h in [(1252,59),(1340,69),(1420,30),(1466,53),(1421,82),(1340,78)]],[(0,3,1),(5,13,2),(8,16,3)],2)
def bolt(path,r):
 for j,(x,y,d) in enumerate(path):
  a=ring([(x+r*cos(i*pi/2),y-r*cos(i*pi/2),d+r*sin(i*pi/2)) for i in range(4)])
  if j:bridge(prev,a,8)
  else:face(a,8)
  prev=a
 face(a,8)
for side in [-1,1]:
 for j in range(6):
  phase=random.random()
  ang=-1.42+j*.56
  path=[]
  for i in range(11):
   t=ang+random.uniform(-.13,.13);r=46+i*9
   path.append((378+r*cos(t),401+r*sin(t),side*(63-i*2+random.uniform(-4,4))))
  bolt(path,1.45)
  x,y,d=path[5];bolt([(x+i*6,y-i*5+random.uniform(-4,4),d+i) for i in range(6)],.76)
  for i in range(4):
   x,y,d=random.choice(path);x+=random.uniform(-25,25);y+=random.uniform(-25,25)
   bolt([(x,y,d),(x+2,y-3,d+1)],1.2)
# Raised silver filigree and storm glyph
def trim(path,d,k):
 for side in (-1,1):
  for i,(x,y,w) in enumerate(path):
   tangent=(V(path[min(i+1,len(path)-1)][:2])-V(path[max(i-1,0)][:2])).normalized()
   dx,dy=tangent.y*w,-tangent.x*w
   a=ring([(x-dx,y-dy,side*d),(x,y,side*(d+2)),(x+dx,y+dy,side*d),(x,y,side*(d-1))])
   if i:bridge(prev,a,k)
   else:face(a,k)
   prev=a
  face(a,k)
trim([(134,609,.2),(159,661,4),(199,698,7),(250,706,8),(306,685,6),(375,646,4),(431,625,3),(502,626,.3)],14.5,2)
trim([(151,631,.2),(195,670,3),(244,681,4),(295,669,2),(353,641,.2)],14.4,2)
trim([(193,718,.2),(252,735,3),(314,718,4),(379,674,2),(430,650,.2)],14.4,2)
trim([(334,561,.2),(364,528,5),(358,572,7),(396,550,6),(329,635,.2),(368,573,3)],15,2)
trim([(319,177,.2),(357,154,3),(345,192,4),(369,181,4),(326,248,.2)],16.5,6)
for i in range(6):
 x=948+34*i
 trim([(x-6,405,.3),(x,405,5),(x+6,405,.3)],27+i*.47,1)
mesh=b.data.meshes.new('NexusReaver');mesh.from_pydata(verts,[],faces)
obj=b.data.objects.new('SM_NexusReaver',mesh);b.context.collection.objects.link(obj)
for a in mats:mesh.materials.append(a)
uv=mesh.uv_layers.new(name='Surface')
for p,k,h in zip(mesh.polygons,ids,ph):
 p.material_index=k
 for i in p.loop_indices:
  x,y,z=verts[mesh.loops[i].vertex_index]
  uv.data[i].uv=(h if k==8 else (x+1)/1.6,z+.5)
bm=bmesh.new();bm.from_mesh(mesh);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bmesh.ops.triangulate(bm,faces=list(bm.faces));bm.to_mesh(mesh);bm.free()
b.context.view_layer.objects.active=obj;obj.select_set(True)
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(out/'NexusReaver.blend'))
b.ops.export_scene.fbx(filepath=str(out/'SM_NexusReaver.fbx'),use_selection=True,mesh_smooth_type='FACE',bake_anim=False)
(out/'palette.json').write_text(json.dumps(palette,indent=2))
sc=b.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=6;sc.cycles.use_denoising=True
sc.world=b.data.worlds.new('Midnight');sc.world.use_nodes=True;sc.world.node_tree.nodes.get('Background').inputs[0].default_value=(.012,.018,.04,1)
sc.render.resolution_x=1280;sc.render.resolution_y=720;sc.render.resolution_percentage=100
def aim(o,t):o.rotation_euler=(V(t)-o.location).to_track_quat('-Z','Y').to_euler()
for pos,col,pow in [((0,-1,2),(.85,.89,1),90),((-.8,1,.4),(.38,.51,1),55),((.6,-.6,-1),(.72,.45,1),38)]:
 b.ops.object.light_add(type='AREA',location=pos);o=b.context.object;o.data.energy=pow;o.data.color=col;o.data.size=1.2;aim(o,(-.25,0,0))
b.ops.object.camera_add();cam=sc.camera;cam=b.context.object;sc.camera=cam;cam.data.type='ORTHO'
for n,pos,t,scale in [('Side',(-.23,-3,.03),(-.23,0,-.035),1.68),('Detail',(-1.35,-1.7,.66),(-.65,0,-.03),1.29),('Angle',(.97,-2,.79),(-.23,0,-.035),1.61)]:
 cam.location=pos;aim(cam,t);cam.data.ortho_scale=scale
 sc.render.filepath=str(root/('SourceArt/Previews/Reaver'+n+'.png'));b.ops.render.render(write_still=True)

