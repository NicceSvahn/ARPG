"""JournalStudy environment assembly for Unreal Editor 5.8."""
import unreal as u,json
from pathlib import Path
import sys
tool_dir = str(Path(__file__).resolve().parent)
if tool_dir not in sys.path:
 sys.path.insert(0, tool_dir)
from art_lookup import art_load, art_exists, art_create, destination
src=Path(u.Paths.convert_relative_path_to_full(u.Paths.project_dir()))/'SourceArt/Environment/JournalStudy'
data=json.loads((src/'JournalStudy.json').read_text())
dst='/Game/Blueprints/Maps/Environment/JournalStudy'
base_candles='/Game/Blueprints/Maps/Environment/Props/LeahCandles'
level=dst+'/L_JournalStudy'
lib=u.EditorAssetLibrary
tools=u.AssetToolsHelpers.get_asset_tools()
def log(v):u.log('JOURNAL '+str(v))
def load(folder,name):
 return art_load(dst+'/'+folder+'/'+name)
def assets():
 tasks=[]
 for path in sorted(src.iterdir()):
  if path.suffix not in ['.png','.fbx']:continue
  t=u.AssetImportTask()
  t.filename=str(path)
  destination(t,dst+('/Meshes' if path.suffix=='.fbx' else '/Textures'))
  t.automated=True;t.save=True;t.replace_existing=True
  if path.suffix=='.fbx':
   opts=u.FbxImportUI()
   opts.import_materials=False;opts.import_textures=False;opts.import_as_skeletal=False
   opts.static_mesh_import_data.combine_meshes=True
   opts.static_mesh_import_data.auto_generate_collision=False
   opts.static_mesh_import_data.generate_lightmap_u_vs=False
   t.options=opts
  tasks.append(t)
 tools.import_asset_tasks(tasks)
 log('imported '+str(len(tasks)))
 L=u.MaterialEditingLibrary
 mats={}
 for name,(color,rough,metal,tex,emit) in data['materials'].items():
  label='M_JS_'+name;folder=dst+'/Materials'
  mat=load('Materials',label) if art_exists(folder+'/'+label) else art_create(label,folder,u.Material,u.MaterialFactoryNew())
  L.delete_all_material_expressions(mat)
  if name in ['Wine','Sage','Hem','Olive']:mat.set_editor_property('two_sided',True)
  def node(kind,**kwargs):
   obj=L.create_material_expression(mat,getattr(u,'MaterialExpression'+kind))
   for k,v in kwargs.items():obj.set_editor_property(k,v)
   return obj
  def plug(n,p):assert L.connect_material_property(n,'',getattr(u.MaterialProperty,'MP_'+p))
  def col(values):return node('Constant3Vector',constant=u.LinearColor(*values,1))
  if name=='Mist':
   mat.set_editor_property('blend_mode',u.BlendMode.BLEND_ADDITIVE)
   mat.set_editor_property('shading_model',u.MaterialShadingModel.MSM_UNLIT)
   plug(col([.4,.415,.465]),'EMISSIVE_COLOR')
   plug(node('Constant',r=.062),'OPACITY')
   time=node('Time')
   p=node('WorldPosition',world_position_shader_offset=u.WorldPositionIncludedOffsets.WPT_EXCLUDE_ALL_SHADER_OFFSETS)
   ins=[]
   for pin in ['Sec','Coord']:
    i=u.CustomInput();i.set_editor_property('input_name',pin);ins.append(i)
   effect=node('Custom',inputs=ins,code="float f=Coord.z*.093;return float3(1.7*sin(Sec*1.63-f),1.1*cos(Sec*1.21-f),1.3*sin(Sec*1.1-f));",output_type=u.CustomMaterialOutputType.CMOT_FLOAT3)
   for pin,source in [('Sec',time),('Coord',p)]:assert L.connect_material_expressions(source,'',effect,pin)
   plug(effect,'WORLD_POSITION_OFFSET')
  base=col(color)
  if tex:
   im=load('Textures','T_JS_'+tex)
   nm=load('Textures','T_JS_'+tex+'_Normal')
   assert im and nm
   if not nm.get_editor_property('flip_green_channel'):
    nm.set_editor_property('srgb',False)
    nm.set_editor_property('compression_settings',u.TextureCompressionSettings.TC_NORMALMAP)
    nm.set_editor_property('flip_green_channel',True)
    lib.save_loaded_asset(nm,False)
   sample=node('TextureSample',texture=im)
   normal=node('TextureSample',texture=nm,sampler_type=u.MaterialSamplerType.SAMPLERTYPE_NORMAL)
   if name=='Lake':
    pan=node('Panner',speed_x=.015,speed_y=.009)
    for x in [sample,normal]:assert L.connect_material_expressions(pan,'',x,'UVs')
   plug(normal,'NORMAL')
   mix=node('Multiply')
   for k,v in [('A',base),('B',sample)]:assert L.connect_material_expressions(v,'',mix,k)
   base=mix
  if name!='Mist':plug(base,'BASE_COLOR')
  if name!='Mist':plug(node('Constant',r=rough),'ROUGHNESS')
  if name!='Mist':plug(node('Constant',r=metal),'METALLIC')
  if emit and name!='Mist':plug(col([c*emit for c in color]),'EMISSIVE_COLOR')
  L.layout_material_expressions(mat);L.recompile_material(mat)
  assert lib.save_loaded_asset(mat,False)
  mats[name]=mat
 for k in ['Wax','Flame','Wick']:
  mats[k]=art_load(base_candles+'/Materials/M_LC_'+k)
  assert mats[k]
 for path in src.glob('*.fbx'):
  mesh=load('Meshes',path.stem)
  assert mesh,path
  for i,slot in enumerate(mesh.static_materials):
   mesh.set_material(i,mats[str(slot.material_slot_name)])
  assert lib.save_loaded_asset(mesh,False)
  if path.stem.endswith(('Slab0','Boat','Brazier','Wall')):log((path.stem,mesh.get_bounds()))
 log('materials OK')

def gameplay(world):
 mode=u.EditorAssetLibrary.load_blueprint_class('/Game/Blueprints/BP_TestGameGameMode')
 assert mode
 world.get_world_settings().set_editor_property('default_game_mode',mode)
 for a in u.get_editor_subsystem(u.EditorActorSubsystem).get_all_level_actors():
  if a.get_actor_label().startswith('JS_Floor_'):
   a.static_mesh_component.set_collision_response_to_channel(u.CollisionChannel.ECC_MOVEMENT_GROUND,u.CollisionResponseType.ECR_BLOCK)

def pos(x,y,z):return u.Vector(x*100,-y*100,z*100)
def build():

 world=u.EditorLoadingAndSavingUtils.new_blank_map(False)
 actors=u.get_editor_subsystem(u.EditorActorSubsystem)
 counts={}
 def spawn(cls,name,folder,p,yaw=0,pitch=0):
  a=actors.spawn_actor_from_class(cls,p,u.Rotator(0,pitch,yaw))
  counts[name]=counts.get(name,0)+1
  a.set_actor_label('JS_%s_%03d'%(name,counts[name]))
  a.set_folder_path('JournalStudy/'+folder)
  return a
 meshes={n:art_load(base_candles+'/Meshes/SM_LC_Votive') if n=='Votive' else load('Meshes','SM_JS_'+n) for n in {row[0] for row in data['objects']}}
 for n,x,y,z,yaw,s in data['objects']:
  assert meshes[n],n
  a=spawn(u.StaticMeshActor,n,'Art/'+n,pos(x,y,z),yaw)
  c=a.static_mesh_component
  c.set_static_mesh(meshes[n])
  c.set_collision_profile_name('NoCollision')
  a.set_actor_scale3d(u.Vector(s,s,s))
 log('art placed')
 cube=art_load('/Engine/BasicShapes/Cube')
 def block(n,x,y,z,w,d,h):
  a=spawn(u.StaticMeshActor,n,'Collision/'+n,pos(x,y,z))
  c=a.static_mesh_component
  c.set_static_mesh(cube)
  c.set_collision_profile_name('BlockAll')
  if n=='Edge' and hasattr(getattr(u,'CollisionResponseType',None),'ECR_IGNORE'):c.set_collision_response_to_channel(u.CollisionChannel.ECC_CAMERA,u.CollisionResponseType.ECR_IGNORE)
  c.set_visibility(False);c.set_hidden_in_game(True);c.set_cast_shadow(False)
  a.set_actor_scale3d(u.Vector(w,d,h))
 block('Floor',0,0,-.15,7,7,.3)
 for x,y,w,d in data['bounds']:block('Edge',x,y,1.25,w,d,2.5)
 spawn(u.PlayerStart,'Entry','Gameplay',pos(*data['start'],1.1),-90)
 log('collision placed')
 def setup(obj,**kw):
  for k,v in kw.items():obj.set_editor_property(k,v)
 for x,y,z,p,r,warm in data['lights']:
  a=spawn(u.PointLight,'Fire' if warm else 'Ice','Lighting',pos(x,y,z))
  c=a.get_component_by_class(u.PointLightComponent)
  c.set_mobility(u.ComponentMobility.MOVABLE)
  setup(c,cast_shadows=bool(p>18 or p>5.5 and warm),intensity_units=u.LightUnits.LUMENS,intensity=float(p),light_color=u.Color(255,171,91,255) if warm else u.Color(179,173,187,255),attenuation_radius=r*100,source_radius=4.5 if warm else 26.)
 sun=spawn(u.DirectionalLight,'Moon','Lighting',pos(0,0,14),35,-54)
 c=sun.get_component_by_class(u.DirectionalLightComponent)
 c.set_mobility(u.ComponentMobility.MOVABLE)
 setup(c,intensity=1.05,light_color=u.Color(143,141,175,255),light_source_angle=4.)
 fog=spawn(u.ExponentialHeightFog,'Mist','Lighting',pos(0,0,-1))
 setup(fog.get_component_by_class(u.ExponentialHeightFogComponent),fog_density=.008,fog_height_falloff=.42,fog_inscattering_luminance=u.LinearColor(.066,.046,.078,1))
 pp=spawn(u.PostProcessVolume,'Exposure','Lighting',pos(0,0,7))
 cfg=pp.get_editor_property('settings')
 for key,val in dict(auto_exposure_min_brightness=.65,auto_exposure_max_brightness=1.65,auto_exposure_bias=-.34,bloom_intensity=.47,vignette_intensity=.46).items():
  cfg.set_editor_property('override_'+key,True)
  cfg.set_editor_property(key,val)
 setup(pp,unbound=True,settings=cfg)
 import math
 d=10*math.cos(math.radians(39))
 cam=spawn(u.CameraActor,'LeahReference','Camera',pos(d*math.sin(math.radians(-29)),-d*math.cos(math.radians(-29)),1.304+10*math.sin(math.radians(39))),-61,-39)
 setup(cam.get_component_by_class(u.CameraComponent),field_of_view=27.,aspect_ratio=1160/1080,constrain_aspect_ratio=True)
 setup(cam,auto_activate_for_player=u.AutoReceiveInput.PLAYER0)
 log(counts)
 gameplay(world)
 assert u.EditorLoadingAndSavingUtils.save_map(world,level)
 log('level saved')

def verify():
 assert u.EditorLoadingAndSavingUtils.load_map(level)
 actors=u.get_editor_subsystem(u.EditorActorSubsystem).get_all_level_actors()
 starts=[a for a in actors if isinstance(a,u.PlayerStart)]
 assert len(starts)==1 and not any(isinstance(a,u.Pawn) for a in actors)
 log((len(actors),starts[0].get_actor_location(),starts[0].get_actor_rotation()))
 art=blocks=0
 for a in actors:
  if not isinstance(a,u.StaticMeshActor):continue
  c=a.static_mesh_component
  assert c.static_mesh
  if c.static_mesh.get_name()=='Cube':
   assert not c.is_visible() and c.get_collision_enabled()!=u.CollisionEnabled.NO_COLLISION
   blocks+=1
  else:
   assert c.get_num_materials() and all(m and m.get_path_name().startswith('/Game/Art/Materials/') for m in c.get_materials()),a.get_actor_label()
   assert c.get_collision_enabled()==u.CollisionEnabled.NO_COLLISION
   art+=1
 assert art==len(data['objects']) and blocks>len(data['bounds'])
 log(('verified',art,blocks))
if not art_exists(level) or '-RebuildJournalStudy' in u.SystemLibrary.get_command_line():
 assets()
 build()
verify()
