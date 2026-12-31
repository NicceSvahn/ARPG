import bpy as b, math, random, json, bmesh
from mathutils import Vector as V
from pathlib import Path
from math import sin,cos,pi
b.ops.wm.read_factory_settings(use_empty=True)
root=Path(__file__).resolve().parents[2]
out=root/'SourceArt/Weapons/Betrayer'
random.seed(27)
palette=[
('Gunmetal',(.39,.396,.38),.78,.37,0),
('Steel',(.72,.589,.572),.82,.32,0),
('Hone',(.88,.77,.71),.8,.22,.115),
('Antique',(.29,.292,.148),.73,.39,0),
('Brass',(.69,.635,.289),.68,.29,0),
('Jade',(.117,.228,.057),.52,.32,.085),
('Walnut',(.25,.099,.022),.08,.46,0),
('Hide',(.071,.024,.013),.06,.54,0),
('Sun',(.99,.78,.28),.28,.34,2.1)]
import numpy as np
rng=np.random.default_rng(42)
# Shared atlas. Upper half follows the blade grind, lower half carries
# patina, leather and longitudinal wood grain. The mirrored faces share UVs.
N=2048
def noise(n,m):
 a=rng.standard_normal((n,m)).astype('f')
 def interp(a,n):
  v=np.arange(N,dtype='f')*n/N
  i=v.astype(int)
  w=(v-i).astype('f')
  return a[:,i]*(1-w)+a[:,(i+1)%n]*w
 return interp(interp(a,m).T,n).T
x,y=np.meshgrid(np.arange(N,dtype='f')/N,np.arange(N,dtype='f')/N)
macro=noise(13,16)
cloud=noise(47,64)
fine=noise(450,530)
dust=noise(N,N)
pits=np.maximum(0,-fine+.26*dust-1.42)
a=.67+.083*macro+.064*cloud+.055*fine+.027*dust-.27*pits
rgb=np.stack([a-.09*cloud,a+.015*cloud,a+.04*cloud],axis=2)
rough=.44-.13*cloud+.09*fine+.16*pits
height=.14*fine+.08*dust-.6*pits
# Walnut fibres bent around knots
w=y+.002*macro+.0008*cloud+.007*np.sin(29*x)
for u,v in [(.2,.084),(.52,.125),(.75,.064)]:
 d=((x-u)*9)**2+((y-v)*23)**2
 w+=.03*np.exp(-d*2)
wood=.67+.11*macro+.11*np.sin(w*1190)+.07*np.sin(w*3320)+.10*noise(1078,28)+.035*dust
mask=y<.18
rgb[mask]=wood[mask,None]*[1,.9,.78]
height[mask]=wood[mask]*1.3
# Leather pores and creasing
mask=(y>=.18)&(y<.32)
leather=.56+.085*macro+.058*cloud+.085*fine+.09*dust
rgb[mask]=leather[mask,None]*[1,.87,.79]
height[mask]=leather[mask]*2
# Grind marks run perpendicular to the honed silver line
t=(y-.55)/.43
scratch=np.maximum(0,noise(65,1800)-.7)
streak=noise(13,1600)*.05
ridge=np.exp(-((t-.495)*100)**2)
edge=np.exp(-((t-.992)*32)**2)
polish=.38*ridge+.36*edge
steel=.76+.049*macro+.042*cloud+.024*dust+streak+polish+.28*scratch*np.exp(-abs(t-.49)*13)-.19*pits-.39*np.exp(-abs(t)*9)
etch=np.zeros_like(x)
for i in range(310):
 u=rng.uniform(.01,.99);v=rng.choice([.49,.98,.12])
 length=rng.uniform(.018,.19);slope=rng.normal(0,.085)
 band=np.exp(-((t[:,:1]-v)/length)**2)
 # narrow slices keep the scratch pass inexpensive
 col=slice(max(0,int(u*N)-90),int(u*N)+90)
 dx=(x[:,col]-u-slope*(t[:,col]-v))*N
 etch[:,col]+=band*(np.exp(-dx**2)-.58*np.exp(-(dx-1.4)**2))
mask=y>.515
steel-=etch*.39
rgb[mask]=np.stack([steel+.042*macro,steel-.02*cloud,steel-.04*macro],axis=2)[mask]
rough[mask]=(.42+.056*cloud+.04*dust-.28*polish-.16*scratch)[mask]
height[mask]=(.055*dust+.09*fine-.48*etch-.27*pits+.44*streak)[mask]
def image(name,values,data=False):
 im=b.data.images.new(name,width=N,height=N,is_data=data)
 px=np.ones((N,N,4),dtype='f')
 px[:,:,:3]=np.clip(values,0,1)
 im.pixels.foreach_set(px.ravel())
 im.filepath_raw=str(out/(name+'.png'));im.file_format='PNG';im.save()
 return im
tex=image('T_BetrayerWear',np.maximum(.022,rgb)**(1/2.2))
dy,dx=np.gradient(height)
normal=np.stack([-dx,-dy,np.ones_like(dx)],axis=2)
normal/=np.linalg.norm(normal,axis=2,keepdims=True)
norm=image('T_Betrayer_Normal',normal*.5+.5,True)
gloss=image('T_Betrayer_Roughness',np.clip(rough+.33,.42,1)[:,:,None],True)

mats=[]
for name,rgb,m,r,e in palette:
 a=b.data.materials.new(name);a.use_nodes=True
 p=a.node_tree.nodes.get('Principled BSDF').inputs
 for k,v in [('Base Color',(*rgb,1)),('Metallic',m),('Roughness',r),('Emission Color',(*rgb,1)),('Emission Strength',e)]:p[k].default_value=v
 nodes=a.node_tree.nodes
 img=nodes.new("ShaderNodeTexImage");img.image=tex;img.location=(-700,200)
 mix=nodes.new("ShaderNodeMixRGB");mix.blend_type='MULTIPLY';mix.inputs[0].default_value=1;mix.inputs[1].default_value=(*rgb,1);mix.location=(-360,200)
 a.node_tree.links.new(img.outputs[0],mix.inputs[2]);a.node_tree.links.new(mix.outputs[0],p['Base Color'])
 def node(kind,x,y):
  o=nodes.new('ShaderNode'+kind);o.location=(x,y);return o
 link=a.node_tree.links.new
 n=node('TexImage',-720,-180);n.image=norm
 nm=node('NormalMap',-315,-170)
 link(n.outputs[0],nm.inputs['Color']);link(nm.outputs[0],p['Normal'])
 g=node('TexImage',-720,-530);g.image=gloss
 scale=node('Math',-300,-470);scale.operation='MULTIPLY';scale.inputs[1].default_value=r*1.35
 link(g.outputs[0],scale.inputs[0]);link(scale.outputs[0],p['Roughness'])
 mats.append(a)
verts=[];faces=[];ids=[];ph=[]
def point(x,y,d):return ((x-1370)*.001,-d*.001,(355-y)*.001)
def ring(coords):
 i=len(verts);verts.extend(point(*v) for v in coords);return list(range(i,len(verts)))
def face(f,k):
 faces.append(f);ids.append(k if type(k)==int else k[0]);ph.append(0)
def bridge(a,c,k):
 for i in range(len(a)):face([a[i-1],a[i],c[i],c[i-1]],k if type(k)==int else k[i%len(k)])

# Radial profiles, with a drifting centre through the haft
def turn(prof,n=24):
 for j,(x,r,k,*shift) in enumerate(prof):
  y=shift[0] if shift else 355
  a=ring([(x,y+r*cos(i*2*pi/n),r*sin(i*2*pi/n)) for i in range(n)])
  if j:bridge(prev,a,k)
  else:face(a,k)
  prev=a
 face(a,k)
def rail(path,depth=0,k=3,h=4,rot=0):
 for j,(x,y,r,*z) in enumerate(path):
  v=(V(path[min(j+1,len(path)-1)][:2])-V(path[max(0,j-1)][:2])).normalized()
  def section(a):
   t=r*cos(a);u=(z[0] if z else depth)+r*sin(a)
   q=y-355+v.x*t
   return x-v.y*t,355+q*cos(rot)-u*sin(rot),q*sin(rot)+u*cos(rot)
  a=ring([section(i*pi/6) for i in range(12)])
  if j:bridge(prev,a,[k,k,k,h,h,k,k,k,k,h,h,k])
  else:face(a,k)
  prev=a
 face(a,k)
# Paired rails enclose the light well. A separate sharpened bevel runs along each cutting edge.
blade_uv={}
def grind(root,edge,thick):
 lower=thick==35
 arc=[(402,638),(435,660),(473,681),(502,694),(533,704),(584,716),(612,719),(622,719),(648,718),(675,715),(755,694),(805,671),(825,655),(863,618),(915,548)] if lower else [(455,207),(468,197),(485,185),(492,181),(614,103),(642,119),(650,124),(673,138),(772,211)]
 for j,((x,y),(X,Y)) in enumerate(zip(root,edge)):
  cx,cy=arc[j]
  def p(t,d):
   f=2*t
   if f<=1:return x+(cx-x)*f,y+(cy-y)*f,d
   return cx+(X-cx)*(f-1),cy+(Y-cy)*(f-1),d
  profile=[(0,thick),(.487,thick*.72),(.504,thick*.71),(.978,1.55),(1,.5)]
  profile+= [(t,-d) for t,d in reversed(profile)]
  a=ring([p(t,d) for t,d in profile])
  for idx,(t,d) in zip(a,profile):
   blade_uv[idx]=(.03+.94*(cx-402)/513,.55+t*.43)
  if j:bridge(prev,a,[0,0,2,1,2,2,2,1,2,0])
  else:face(a,1)
  prev=a
 face(a,1)
grind([(425,527),(442,543),(468,566),(508,596),(536,600),(570,605),(607,611),(617,611),(628,610),(651,605),(700,589),(750,572),(766,562),(800,534),(844,493)],
 [(299,687),(375,710),(451,783),(503,862),(511,810),(616,853),(629,811),(636,861),(713,891),(690,829),(800,835),(936,732),(883,706),(949,661),(1030,543)],35)
grind([(466,233),(479,226),(495,217),(502,213),(614,151),(647,168),(660,174),(681,185),(763,236)],
 [(425,210),(448,169),(472,175),(469,152),(615,29),(652,74),(647,105),(672,99),(798,202)],30)
turn([(226,2,0),(305,57,0),(338,77,3),(360,76,5),(370,88,4),(381,94,3),(389,81,4),(430,81,3),(446,96,4),(459,82,0),(473,99,4),(489,78,5),(538,73,3),(562,71,4),(588,72,8),(621,73,8),(680,76,4),(741,81,3),(767,99,5),(783,85,4),(796,94,3),(818,87,0),(847,96,3),(857,91,4),(865,80,0)])
turn([(851,78,6),(872,81,6),(896,61,6),(937,48,6),(1100,43,6),(1180,36,6),(1370,29,6),(1560,40,6,347)])
for side in [-1,1]:
 def pair(path,k=3,h=4):rail([(x,y,r,side*d) for x,y,r,d in path],0,k,h)
 pair([(570,349,1,78),(505,296,19,71),(487,238,25,48),(613,169,26,45),(742,239,25,48),(724,297,18,70),(625,349,1,78)])
 pair([(503,276,12,43),(515,246,14,43),(613,195,14,42),(714,250,14,43),(714,286,10,43)],5,3)
 pair([(570,365,1,79),(497,418,21,66),(439,535,22,39),(513,594,23,34),(627,610,23,34),(741,575,23,34),(842,493,22,32),(778,500,18,39),(726,474,18,45),(728,412,17,67),(625,362,1,79)])
 pair([(590,357,2,82),(626,454,16,59),(674,515,16,47),(734,542,1,39)])
 pair([(615,425,12,56),(593,478,16,48),(550,512,14,43)])
 pair([(477,461,15,51),(551,513,16,43),(619,541,13,39),(706,556,1,35)])
 pair([(457,495,12,44),(521,539,11,39),(602,564,1,35)])
 for x,t in [(469,1),(769,-1)]:
  for a in [-1,1]:
   pair([(x,355+a*34,16,78),(x+111*t,355,1,83)],5,4)
  pair([(x,355,13,90),(x+83*t,355,1,88)],3,4)
for i in range(4):
 rail([(351,290,21),(318,254,22),(278,270,13),(214,313,1)],0,0,1,i*pi/2)

 rail([(122,355,1),(291,327,19),(353,304,1)],0,0,1,i*pi/2)
 rail([(1132,310,21),(1110,268,16),(1079,250,10),(1040,260,1)],0,6,3,i*pi/2)
turn([(1100,43,3),(1112,61,4),(1140,65,3),(1151,43,0),(1163,52,1),(1208,50,0),(1215,41,1)])
for i in range(12):
 x=1213+i*28;r=33+abs(i-5)*1.25
 for j,(t,w) in enumerate([(0,-3),(3,0),(26,1),(28,-3)]):
  a=ring([(x+t+17*cos(q),355-i*.65+(r+w)*cos(q),(r+w)*sin(q)) for q in [k*pi/10 for k in range(20)]])
  if j:bridge(prev,a,7 if j!=1 else 0)
  prev=a
turn([(1540,43,0,347),(1548,52,1,347),(1562,55,0,347),(1590,67,3,347),(1610,43,0,347),(1675,24,7,355),(1714,4,7,333)])
rail([(1590,369,29),(1587,456,19),(1575,501,13),(1539,560,1)],0,0,3)
for i in range(10):
 q=i*pi/5+pi/2
 rail([(407,280,17),(407,270,14),(407,263,5)],0,3,4,q)
# Turned ferrules, binding wire and small peened pins
for x,r in [(390,82),(429,82),(797,94),(842,96),(1159,51),(1201,50),(1559,56)]:
 turn([(x-3,r-2,0),(x-2,r+1,3),(x+1,r+1,4),(x+3,r-2,0)])
for side in [-1,1]:
 for x,y,z,r in [(488,240,68,9),(742,240,68,9),(513,594,53,8),(627,610,53,9),(741,575,53,8),(442,533,57,9),(602,355,74,22)]:
  for i,(radius,depth,k) in enumerate([(r,0,0),(r,5,3),(.77*r,8,4),(.56*r,9,0),(.39*r,12,8 if r>15 else 2)]):
   a=ring([(x+radius*cos(q*pi/6),y+radius*sin(q*pi/6),side*(z+depth)) for q in range(12)])
   if i:bridge(prev,a,k)
   else:face(a,0)
   prev=a
  face(a,k)
mesh=b.data.meshes.new('Betrayer');mesh.from_pydata(verts,[],faces);mesh.update()
obj=b.data.objects.new('SM_Betrayer',mesh);b.context.collection.objects.link(obj)
for a in mats:mesh.materials.append(a)
uv=mesh.uv_layers.new(name='Surface')
for p,k,h in zip(mesh.polygons,ids,ph):
 p.material_index=k
 for i in p.loop_indices:
  x,y,z=verts[mesh.loops[i].vertex_index]
  u=(x+1.3)/1.7
  v=z+.36*y
  # Box projection on small hardware keeps marks round on end caps.
  nx,ny,nz=map(abs,p.normal)
  u2=.5+y if nx>max(ny,nz) else u
  v2=y if nz>max(nx,ny) else z
  centre=round(p.center.z/.15)*.15 if nz<=max(nx,ny) else 0
  coord=(u2,.417+.58*max(-.15,min(.15,v2-centre)))
  if k==6:coord=(u,.087+v*.78)
  if k==7:coord=(u,.25+v*.94)
  uv.data[i].uv=blade_uv.get(mesh.loops[i].vertex_index,coord)
bm=bmesh.new();bm.from_mesh(mesh);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(mesh);bm.free()
b.context.view_layer.objects.active=obj;obj.select_set(True)
b.ops.object.shade_smooth_by_angle(angle=math.radians(42))
bevel=obj.modifiers.new('Hand finished edges','BEVEL')
bevel.width=.0012;bevel.segments=1;bevel.angle_limit=.88;bevel.harden_normals=True
b.ops.object.modifier_apply(modifier=bevel.name)
tri=obj.modifiers.new('Triangles','TRIANGULATE');tri.keep_custom_normals=True
b.ops.object.modifier_apply(modifier=tri.name)
print('TRIS',len(obj.data.polygons))
b.context.preferences.filepaths.save_version=0
for im in (tex,norm,gloss):im.filepath='//'+im.name+'.png'
b.ops.wm.save_as_mainfile(filepath=str(out/'Betrayer.blend'),relative_remap=False,compress=True)
b.ops.export_scene.fbx(filepath=str(out/'SM_Betrayer.fbx'),use_selection=True,mesh_smooth_type='FACE',bake_anim=False)
(out/'palette.json').write_text(json.dumps(palette,indent=2))
sc=b.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=10;sc.cycles.use_denoising=True
sc.world=b.data.worlds.new('Midnight');sc.world.use_nodes=True;sc.world.node_tree.nodes.get('Background').inputs[0].default_value=(.012,.018,.04,1)
sc.render.resolution_x=1600;sc.render.resolution_y=900;sc.render.resolution_percentage=100
def aim(o,t):o.rotation_euler=(V(t)-o.location).to_track_quat('-Z','Y').to_euler()
for pos,col,pow in [((0,-1,2),(1,.85,.73),100),((-.8,1,.4),(.65,.83,1),100),((.6,-.6,-1),(1,.82,.65),38)]:
 b.ops.object.light_add(type='AREA',location=pos);o=b.context.object;o.data.energy=pow;o.data.color=col;o.data.size=1.2;aim(o,(-.25,0,0))
b.ops.object.camera_add();cam=sc.camera;cam=b.context.object;sc.camera=cam;cam.data.type='ORTHO'

for side in [-1,1]:
 b.ops.object.light_add(type='POINT',location=(-.77,.092*side,-.066))
 lamp=b.context.object.data;lamp.energy=2.3;lamp.color=(.91,1,.48);lamp.shadow_soft_size=.046
for n,pos,t,scale in [('Side',(-.45,-3,.03),(-.45,0,-.106),1.88),('Detail',(-1.22,-1.7,-.66),(-.78,0,-.107),1.68),('Angle',(-2.41,-2,.92),(-.45,0,-.1),1.91),('End',(-3,-.012,-.095),(-.77,0,-.1),1.83)]:
 cam.location=pos;aim(cam,t);cam.data.ortho_scale=scale
 sc.render.filepath=str(root/('SourceArt/Previews/Betrayer'+n+'.png'));b.ops.render.render(write_still=True)
