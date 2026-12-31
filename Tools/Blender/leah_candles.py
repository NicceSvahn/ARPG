"""A shelf-edge offering. Local origin on the front lip, wax lies on +Y in Blender."""
import bpy as b,bmesh,numpy as np,random
from math import *
from mathutils import Vector as V
from pathlib import Path
b.ops.wm.read_factory_settings(use_empty=True)
sc=b.context.scene
root=Path(__file__).resolve().parents[2]
out=root/'SourceArt/Environment/Props/LeahCandles'
out.mkdir(parents=True,exist_ok=True)
preview=root/'SourceArt/Previews'
preview.mkdir(parents=True,exist_ok=True)
R=random.Random(274)
rand=R.uniform
# Sculpt in centimetres for the voxel pass.
def reset():
 global vs,fs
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
candles=[(-6.2,12.1,5.27,32.6,-1.25,.26),(6.4,10.4,4.23,21.5,.9,-.42),(-.35,4.92,3.8,11.38,.22,-.23)]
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
for i in range(28):
 a=rand(0,tau);x=14*cos(a);y=10+8*sin(a)
 puddle(x,y,rand(.75,3.48),.035,rand(.29,.98),a)
# Wax follows the ledge, then narrows into suspended drops.
for x,length,r in [(-9,2.4,.51),(-1.9,4.9,.63),(.7,12.7,.76),(1.6,6.6,.59),(3.1,3.4,.42),(6.4,8.35,.61),(7.22,5.72,.47),(8.3,1.6,.55)]:
 path=[(x-.52,4.2,1.08,r*1.54),(x+.23,1.35,.68,r*1.71),(x,.16,.41,r*1.36),(x,-.55,-.25,r*1.24)]
 for j in range(1,11):
  f=j/10
  path.append((x+.16*sin(6*f+x),-.52-.13*cos(4*f),-.25-length*f,r*(1.07-.69*f+.07*sin(8*f))))
 u,v,z=path[-1][:3]
 tube(path+[(u,v,z-.26,.62*r),(u,v,z-.48,.55*r),(u,v,z-.69,.18)])
wax=make('PouredWax')
wax.data.remesh_voxel_size=.145
b.ops.object.voxel_remesh()
def apply(kind,**settings):
 m=wax.modifiers.new(kind,kind)
 for k,v in settings.items():setattr(m,k,v)
 b.ops.object.modifier_apply(modifier=m.name)
apply('SMOOTH',factor=.84,iterations=10)
apply('DECIMATE',ratio=min(1,14600/len(wax.data.polygons)))
apply('TRIANGULATE')
print('Surface triangles',len(wax.data.polygons))
def material(k,c,rough,emit=0):
 m=b.data.materials.new(k);m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF').inputs
 p['Base Color'].default_value=(*c,1);p['Roughness'].default_value=rough
 p['Emission Color'].default_value=(*c,1);p['Emission Strength'].default_value=emit
 return m,p
# Brush-tone ramp. U stores sculpted shadows and streaks, V stores heat.
h,w=np.indices((256,256))/255
rgb=np.array([.093,.037,.012])+w[:,:,None]**1.48*np.array([.79,.477,.17])
rgb=rgb*(1-h[:,:,None]*.87)+h[:,:,None]*np.array([.94,.37,.045])
def ramp(name,colors):
 im=b.data.images.new(name,256,256)
 rgba=np.ones((256,256,4),dtype='f');rgba[:,:,:3]=np.clip(colors,0,1)**(1/2.2)
 im.pixels.foreach_set(rgba.ravel());im.filepath_raw=str(out/(name+'.png'));im.file_format='PNG';im.save()
 return im
albedo=ramp('T_LC_Wax',rgb)
glow=ramp('T_LC_Amber',h[:,:,None]**2.5*np.array([1,.405,.058]))
m,p=material('Wax',(.6,.32,.11),.59,.78)
p['Subsurface Weight'].default_value=.06
p['Subsurface Scale'].default_value=.005
for im,socket in [(albedo,'Base Color'),(glow,'Emission Color')]:
 t=m.node_tree.nodes.new('ShaderNodeTexImage');t.image=im;t.extension='EXTEND'
 m.node_tree.links.new(t.outputs[0],p[socket])
wax.data.materials.append(m)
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
wick=make('Wicks');wick.data.materials.append(material('Wick',(.024,.012,.007),.82)[0]);smooth(wick)
reset()
for i,(x,y,z) in enumerate(tips):
 H=[3.78,3.12,2.53][i]
 tube([(x-.14+t*t*[.61,-.58,.27][i],y+.23*t,z+.72+t*H,r*H) for t,r in [(0,.039),(.12,.111),(.31,.142),(.49,.12),(.78,.059),(1,.005)]],16)
flame=make('Flames')
flame.data.materials.append(material('Flame',(1,.64,.26),.65,13)[0])
smooth(flame)
uv=flame.data.uv_layers.new(name='Flame')
for j,loop in enumerate(flame.data.loops):
 x,y,z=flame.data.vertices[loop.vertex_index].co
 i=min(range(3),key=lambda i:abs(tips[i][0]-x))
 uv.data[j].uv=(.18+.32*i+.004*x,.02+.94*(z-tips[i][2]-.72)/[3.78,3.12,2.53][i])
b.context.view_layer.objects.active=wax
b.ops.object.transform_apply(location=False,rotation=False,scale=True)
b.ops.object.join()
wax.name='SM_LC_Votive';wax.data.name=wax.name
b.ops.export_scene.fbx(filepath=str(out/'SM_LC_Votive.fbx'),use_selection=True,object_types={'MESH'},bake_anim=False,path_mode='STRIP',mesh_smooth_type='FACE')
for im in [albedo,glow]:im.filepath='//'+im.name+'.png'
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(out/'LeahCandles.blend'),compress=True,relative_remap=False)

# Preview set only. No shelf or lamps in the export.
def board(p,s,c):
 b.ops.mesh.primitive_cube_add(size=1,location=p)
 o=b.context.object;o.dimensions=s;b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 m,k=material('Backdrop',c,.86);o.data.materials.append(m)
 mod=o.modifiers.new('Edges','BEVEL');mod.width=.003;mod.segments=4
 t=m.node_tree.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=9
 bump=m.node_tree.nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.32;bump.inputs['Distance'].default_value=.007
 m.node_tree.links.new(t.outputs[0],bump.inputs['Height']);m.node_tree.links.new(bump.outputs[0],k['Normal'])
board((0,.149,-.024),(1.6,.295,.048),(.075,.042,.026))
board((0,.32,0),(2,.05,2),(.091,.077,.068))
for x,y,z in tips:
 b.ops.object.light_add(type='POINT',location=(x*.01,y*.01,z*.01+.024))
 l=b.context.object.data;l.energy=.157;l.color=(1,.47,.121);l.shadow_soft_size=.024
b.ops.object.light_add(type='AREA',location=(-.42,-.42,.84))
l=b.context.object.data;l.energy=6;l.shape='DISK';l.size=.89;l.color=(.64,.77,1)
sc.world=b.data.worlds.new('Dusk');sc.world.use_nodes=True
sc.world.node_tree.nodes.get('Background').inputs[0].default_value=(.04,.046,.069,1)
sc.render.engine='CYCLES';sc.cycles.samples=12;sc.cycles.use_denoising=True
sc.render.resolution_x=1024;sc.render.resolution_y=904;sc.render.resolution_percentage=100
b.ops.object.camera_add();cam=b.context.object;sc.camera=cam;cam.data.type='ORTHO';cam.data.clip_start=.01
for name,a,t,w in [('Detail',-21,74,.68),('Game',-43,54,.78)]:
 cam.rotation_euler=(radians(t),0,radians(a));cam.data.ortho_scale=w
 cam.location=V((0,.091,.121))+cam.rotation_euler.to_matrix()@V((0,0,2))
 sc.render.filepath=str(preview/('LC_'+name+'.png'));b.ops.render.render(write_still=True)
