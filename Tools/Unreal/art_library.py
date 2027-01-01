import unreal as u,json
from pathlib import Path
root=Path(u.Paths.convert_relative_path_to_full(u.Paths.project_dir()))
saved=root/'Saved'
def log(s):u.log('LIB '+str(s))
lib=u.EditorAssetLibrary
reg=u.AssetRegistryHelpers.get_asset_registry()
reg.search_all_assets(True)
opts=u.AssetRegistryDependencyOptions(include_soft_package_references=True,include_hard_package_references=True)
sms=u.get_editor_subsystem(u.StaticMeshEditorSubsystem)
mapping=json.loads((root/'Tools/Unreal/art_paths.json').read_text(encoding='utf-8-sig'))

import math
tools=u.AssetToolsHelpers.get_asset_tools()
L=u.MaterialEditingLibrary
gallery='/Game/Blueprints/Maps/L_AssetGallery'
assets={p.split('/')[-1]:d for p,d in mapping.items() if d.split('/')[-1].startswith('SM_')}
import sys
sys.path.insert(0,str(root/'Tools/Unreal'))
from import_collections import catalog,check
sys.path.pop(0)
assert not set(assets).intersection(catalog)
assets.update({k:v['path'] for k,v in catalog.items()})
traces=sorted(p.split('.')[0] for p in lib.list_assets('/Game/Art/Environment/Decals',True,False) if '/MI_Decal_' in p)
assert traces
extra={}
def add_pack(pack):
 ps=sorted(v['path'] for v in catalog.values() if v['pack']==pack)
 # Keep wide architecture and trees within the floor.
 paths={d['path']:d for d in catalog.values() if d['pack']==pack}
 row=1;width=0
 for p in ps:
  span=max(244,paths[p]['size'][0]+83)
  key=pack+' '+str(row)
  if width+span>6940 or len(extra.get(key,[]))>=12:
   row+=1;width=0;key=pack+' '+str(row)
  extra.setdefault(key,[]).append(p)
  width+=span
packs=sorted({v['pack'] for v in catalog.values()})
original=['Aftermath','Camp','Crypt','Dungeon','Forge','Pantry','Tavern','Timber','Treasury','Vault','Village']
for pack in original:
 if pack in packs:add_pack(pack)
for i in range(0,len(traces),10):
 extra['Decals '+str(i//10+1)]=traces[i:i+10]
floor_kits={'Floor_'+k[3:-3]:k for k,d in catalog.items() if d['pack']=='Frostland'}
order=['Winter','Croft','Taiga','March','Hearthside','Frostland','Steading','Strand','Weavery','Boreal','Bakehouse','Crossing','Herbalist','Bathhouse','Homestead','Joinery','Brewhouse']
cabins={}
bridges={}
for pack in order+sorted(set(packs)-set(order+original)):
 if pack in packs:add_pack(pack)
 if pack=='Frostland' and floor_kits:
  extra['Walkable']=['/Game/Art/Environment/Assemblies/BP_'+name+'_01' for name in floor_kits]
 if pack=='Strand' and pack in packs:
  docks={'Floor_'+k[3:-3]:k for k in sorted(catalog) if k.startswith('SM_Jetty_') and k.endswith('_400_01')}
  floor_kits.update(docks)
  extra['Jetties']=['/Game/Art/Environment/Assemblies/BP_'+name+'_01' for name in docks]
 if pack=='Crossing' and pack in packs:
  bridges={'Floor_'+k[3:-3]:k for k in sorted(catalog) if k.startswith('SM_Bridge_') and k.endswith('_400_01')}
  floor_kits.update(bridges)
  extra['Bridges']=['/Game/Art/Environment/Assemblies/BP_'+name+'_01' for name in bridges]
 if pack=='Homestead' and pack in packs:
  cabins={'Cabin_Turf':'','Cabin_Turf_Snow':'_Snow'}
  extra['Cabins']=['/Game/Art/Environment/Assemblies/BP_'+name+'_01' for name in cabins]
def get(p):
 a=lib.load_asset(p)
 assert a,p
 return a
def create(p,cls,factory):
 if lib.does_asset_exist(p):return get(p)
 folder,name=p.rsplit('/',1)
 ob=tools.create_asset(name,folder,cls,factory)
 assert ob,p
 return ob
def setp(o,**kw):
 for k,v in kw.items():o.set_editor_property(k,v)
 return o
def save(o):
 assert lib.save_loaded_asset(o,False),o.get_name()
def surface_library():
 path='/Game/Art/Materials/'
 master=create(path+'Masters/M_Surface',u.Material,u.MaterialFactoryNew())
 L.delete_all_material_expressions(master)
 def node(k,**kw):return setp(L.create_material_expression(master,getattr(u,'MaterialExpression'+k)),**kw)
 def wire(n,p):assert L.connect_material_property(n,'',getattr(u.MaterialProperty,'MP_'+p))
 def texture(name,tex,normal=False):
  sam=u.MaterialSamplerType.SAMPLERTYPE_NORMAL if normal else u.MaterialSamplerType.SAMPLERTYPE_COLOR
  return node('TextureSampleParameter2D',parameter_name=name,texture=get('/Game/Art/Textures/'+tex),sampler_type=sam)
 tint=node('VectorParameter',parameter_name='Tint',default_value=u.LinearColor(.32,.23,.17,1))
 blend=node('Multiply')
 for k,n in [('A',tint),('B',texture('Albedo','Stone/T_Stone'))]:assert L.connect_material_expressions(n,'',blend,k)
 wire(blend,'BASE_COLOR')
 wire(texture('Normal','Stone/T_Stone_Normal',True),'NORMAL')
 for pn,key,v in [('Roughness','ROUGHNESS',.72),('Metallic','METALLIC',0.)]:
  wire(node('ScalarParameter',parameter_name=pn,default_value=v),key)
 L.layout_material_expressions(master)
 L.recompile_material(master)
 save(master)
 result={}
 for name,tex,c,r,m in [
 ('Slate','Stone/T_Stone',(.095,.111,.133),.88,0),('Limestone','Stone/T_Stone',(.29,.26,.23),.82,0),
 ('Oak','Wood/T_Oak',(.236,.089,.033),.66,0),('Linen','Fabric/T_Weave',(.61,.5,.34),.9,0),
 ('Oxide','Organic/T_Hide',(.138,.034,.018),.72,0),('Brass','Stone/T_Stone',(.62,.343,.103),.43,.67)]:
  mi=create(path+'Instances/'+tex.split('/')[0]+'/MI_'+name,u.MaterialInstanceConstant,u.MaterialInstanceConstantFactoryNew())
  L.set_material_instance_parent(mi,master)
  for key,suffix in [('Albedo',''),('Normal','_Normal')]:
   L.set_material_instance_texture_parameter_value(mi,key,get('/Game/Art/Textures/'+tex+suffix))
  L.set_material_instance_vector_parameter_value(mi,'Tint',u.LinearColor(*c,1))
  for k,v in [('Roughness',r),('Metallic',m)]:L.set_material_instance_scalar_parameter_value(mi,k,float(v))
  L.update_material_instance(mi)
  save(mi)
  result[name]=mi
 return result
rounds={'SM_EV_Pier','SM_JS_Stool','SM_CH_Cask','SM_CH_Grain','SM_CH_Harvest','SM_CH_Pail','SM_CH_Candelabrum','Barrel'}
blocks={'SM_EV_Bay','SM_EV_Gate','SM_EV_Bier','SM_EV_Longship','SM_EV_Spears','SM_EV_Bench','SM_CH_BedFrame','SM_CH_Door','SM_CH_Books','SM_CH_Fireplace','SM_CH_Coffer','SM_CH_Low','SM_JS_Desk','SM_JS_Plaster','SM_JS_PillarBase','SM_JS_Satchel','SM_JS_Floor','SM_CH_Boards','SM_EV_Flags0','SM_EV_Flags1','SM_EV_Flags2','Dungeon_Full_Wall_1'}
def legacy_sources():
 for k in ['Torch','Barrel','Dungeon_Full_Wall_1']:
  mesh=get(assets[k])
  src=root/'SourceArt'/(assets[k].split('/Game/Art/')[1]+'.fbx')
  assert src.exists(),src
  data=mesh.get_editor_property('asset_import_data')
  if Path(data.get_first_filename()).resolve()!=src.resolve():
   data.scripted_add_filename(str(src),0,'')
   assert Path(data.get_first_filename()).resolve()==src.resolve(),k
   save(mesh)
 axe=get(assets['axeRune_low'])
 for i,s in enumerate(axe.static_materials):
  if not s.material_interface:
   axe.set_material(i,get('/Game/Art/Materials/Metal/M_Iron'))
   save(axe)
rounds.update(k for k,v in catalog.items() if v['collision']=='round')
blocks.update(k for k,v in catalog.items() if v['collision']=='box' or isinstance(v['collision'],list))
def collisions():
 assert sms
 for key in sorted(blocks|rounds):
  m=get(assets[key])
  if sms.get_simple_collision_count(m)+sms.get_convex_collision_count(m)>0:continue
  kind=u.ScriptingCollisionShapeType.NDOP10_Z if key in rounds else u.ScriptingCollisionShapeType.BOX
  assert sms.add_simple_collisions(m,kind)>=0,key
  save(m)
 log('collision complete')
lighting={
 'Lantern_Amber':[(0,0,20)],'Lantern_Mist':[(0,0,20)],'Lantern_Bracket':[(0,-27,20)],
 'LampPost_Single':[(74,0,184)],'LampPost_Double':[(-74,0,184),(74,0,184)],
 'Brazier_Low':[(0,0,76)],'Brazier_Watch':[(0,0,138)],'Campfire_Embers':[(0,0,44)],
 'Forge_Canopy':[(0,0,127)]}
def mounts():
 sub=u.get_engine_subsystem(u.SubobjectDataSubsystem)
 funcs=u.SubobjectDataBlueprintFunctionLibrary
 folder='/Game/Art/Environment/Assemblies/'
 groups={
 'Bed_Dressed':[('SM_CH_'+k,0,0,0) for k in ['BedFrame','Mattress','Quilt','Pillows']],
 'Fireplace_Lit':[('SM_CH_Fireplace',0,0,0),('SM_CH_Flames',0,0,0),('Light',0,-32,102)],
 'WritingDesk':[('SM_JS_Desk',0,0,0),('SM_CH_Letters',-2,0,100.5),('SM_CH_Stack',104,-21,100.5),('SM_LC_Votive',-113,53,100.5),('Light',-113,52,136)],
 'CandleStand':[('SM_CH_Candelabrum',0,0,0)]+[('SM_JS_Stub',31*math.cos(i*math.pi/2),31*math.sin(i*math.pi/2)+9,165) for i in range(4)]+[('Light',0,0,196)],
 'ArchedGate':[('SM_EV_Bay',0,0,0),('SM_EV_Gate',0,0,0)],
 'RoseWindow':[('SM_EV_Bay',0,0,0),('SM_EV_Wheel',0,0,0)],
 'Barrel_Grounded':[('Barrel',0,0,48.5)],'Wall_Grounded':[('Dungeon_Full_Wall_1',-160.6,0,28)],
 'Torch_Mounted':[('Torch',-48.4,-20.4,46.4)]}
 for name,points in lighting.items():
  groups[name+'_Lit']=[('SM_'+name+'_01',0,0,0)]+[('Light',*p) for p in points]
 for name,key in floor_kits.items():groups[name]=[(key,0,0,-200 if name in bridges else 0)]
 for name,suffix in cabins.items():
  def part(key,wide=True):return 'SM_'+key+suffix+('_400' if wide else '')+'_01'
  # Resolve imported handedness from the projecting sill and the cut ends.
  front=1 if get(assets[part('LogBay_Window')]).get_bounds().origin.y>0 else -1
  joint=part('LogJoint_Cross',False)
  o=get(assets[joint]).get_bounds().origin
  first=math.degrees(math.atan2(1 if o.y>0 else -1,1 if o.x>0 else -1))
  pieces=[(part('LogBay_Entry'),0,200*front,0,0),(part('LogBay_Blind'),0,-200*front,0,180),
          (part('Porch_LogBay',False),0,268*front,0,0),(part('Roof_Turf'),0,0,250,0)]
  for side in (-1,1):
   pieces.append((part('LogBay_Window'),200*side,0,0,-front*side*90))
   pieces.append((part('LogGable_Sun'),0,200*side,300,0 if side==front else 180))
   for end in (-1,1):
    pieces.append((joint,200*side,200*end,0,math.degrees(math.atan2(end,side))-first))
  groups[name]=pieces
 for name,parts in groups.items():
  p=folder+'BP_'+name+'_01'
  if lib.does_asset_exist(p):continue
  fac=u.BlueprintFactory()
  setp(fac,parent_class=u.Actor)
  bp=create(p,u.Blueprint,fac)
  h=sub.k2_gather_subobject_data_for_blueprint(bp)[0]
  def component(parent,cls,title):
   handle,reason=sub.add_new_subobject(u.AddNewSubobjectParams(parent_handle=parent,new_class=cls,blueprint_context=bp))
   sub.rename_subobject(handle,u.Text(title))
   return handle,funcs.get_object_for_blueprint(funcs.get_data(handle),bp)
  pivot,_=component(h,u.SceneComponent,'Anchor')
  for i,(k,x,y,z,*angles) in enumerate(parts):
   lit=k=='Light'
   _,comp=component(pivot,u.PointLightComponent if lit else u.StaticMeshComponent,'Part_'+str(i))
   setp(comp,relative_location=u.Vector(x,y,z),mobility=u.ComponentMobility.MOVABLE)
   if angles:setp(comp,relative_rotation=u.Rotator(0,0,angles[0]))
   if lit and name[:-4] in lighting:
    cool=name.startswith('Lantern_Mist')
    power=97. if name.startswith('Lantern') else 310.
    color=u.Color(126,199,255,255) if cool else u.Color(255,168,83,255)
    setp(comp,intensity_units=u.LightUnits.LUMENS,intensity=power,light_color=color,attenuation_radius=399.,source_radius=13.,cast_shadows=False)
   elif lit:setp(comp,intensity_units=u.LightUnits.LUMENS,intensity=310. if name=='Fireplace_Lit' else 28.,cast_shadows=False,light_color=u.Color(255,176,93,255),attenuation_radius=370.)
   else:
    comp.set_static_mesh(get(assets[k]))
    comp.set_collision_profile_name('BlockAllDynamic' if k in blocks|rounds else 'NoCollision')
    if name in bridges:
     comp.set_collision_response_to_channel(u.CollisionChannel.ECC_MOVEMENT_GROUND,u.CollisionResponseType.ECR_IGNORE)
     _,walk=component(pivot,u.BoxComponent,'WalkSurface')
     setp(walk,relative_location=u.Vector(0,0,-4),mobility=u.ComponentMobility.MOVABLE,generate_overlap_events=False)
     walk.set_box_extent(u.Vector(200,121,4))
     walk.set_collision_enabled(u.CollisionEnabled.QUERY_ONLY)
     walk.set_collision_response_to_all_channels(u.CollisionResponseType.ECR_IGNORE)
     walk.set_collision_response_to_channel(u.CollisionChannel.ECC_MOVEMENT_GROUND,u.CollisionResponseType.ECR_BLOCK)
    elif name in floor_kits:comp.set_collision_response_to_channel(u.CollisionChannel.ECC_MOVEMENT_GROUND,u.CollisionResponseType.ECR_BLOCK)
  u.BlueprintEditorLibrary.compile_blueprint(bp)
  save(bp)
  log(name)
 return [folder+'BP_'+name+'_01' for name in groups]

def build():
 legacy_sources()
 if '-RebuildSurfaces' in u.SystemLibrary.get_command_line():surfaces=surface_library()
 else:surfaces={k:get('/Game/Art/Materials/Instances/'+v+'/MI_'+k) for k,v in [('Slate','Stone'),('Limestone','Stone'),('Brass','Stone')]}
 collisions()
 groups=mounts()
 if cabins:groups=groups[:-len(cabins)]
 if floor_kits:groups=groups[:-len(floor_kits)]
 world=u.EditorLoadingAndSavingUtils.new_blank_map(False)
 actors=u.get_editor_subsystem(u.EditorActorSubsystem)
 cube=get('/Engine/BasicShapes/Cube')
 manny=get('/Game/Characters/Mannequins/Meshes/SKM_Manny_Simple')
 def spawn(cls,label,x,y,z,yaw=0,pitch=0):
  a=actors.spawn_actor_from_class(cls,u.Vector(x,y,z),u.Rotator(0,pitch,yaw))
  assert a,label
  a.set_actor_label(label);a.set_folder_path(folder)
  return a
 def plinth(x,y,z,dx,dy,dz,mat,collide=False):
  a=spawn(u.StaticMeshActor,'Gallery_'+mat,x,y,z)
  c=a.static_mesh_component;c.set_static_mesh(cube);c.set_material(0,surfaces[mat])
  a.set_actor_scale3d(u.Vector(dx/100,dy/100,dz/100))
  c.set_collision_profile_name('BlockAll' if collide else 'NoCollision')
  if collide:c.set_collision_response_to_channel(u.CollisionChannel.ECC_MOVEMENT_GROUND,u.CollisionResponseType.ECR_BLOCK)
 def title(label,x,y,z,size):
  a=spawn(u.TextRenderActor,'Label '+label,x,y,z,180)
  c=a.get_component_by_class(u.TextRenderComponent)
  c.set_text(u.Text(label))
  c.set_world_size(float(size))
  c.set_horizontal_alignment(u.HorizTextAligment.EHTA_CENTER)
  c.set_text_render_color(u.Color(255,230,182,255))
 rows={}
 for old,p in assets.items():
  if old in catalog:continue
  cat=p.split('/')[4] if '/Environment/' in p else 'Weapons'
  if cat=='Architecture':cat='Floors' if '/Floors/' in p else 'Architecture'
  if cat=='Debris':cat='Decorations'
  if '/Ritual/' in p:cat='Ritual'
  if cat=='Props' and any(x in p for x in ['/Tableware/','/Food/','/Pottery/','/Books/']):cat='Tabletop'
  rows.setdefault(cat,[]).append(p)
 rows['Light kits']=groups[-len(lighting):]
 rows['Assemblies']=groups[:-len(lighting)]+[p for p in mapping.values() if '/BP_' in p]
 rows.update(extra)
 x=0
 for ix,cat in enumerate(['Tabletop','Props','Furniture','Lighting','Decorations','Weapons','Ritual','Floors','Architecture','Assemblies','Light kits']+list(extra)):
  ps=sorted(rows[cat])
  folder='Exhibits/%02d %s'%(ix+1,cat)
  items=[]
  for p in ps:
   n=p.split('/')[-1]
   if p in traces:
    a=spawn(u.DecalActor,n,0,0,0,0,-90)
    c=a.get_component_by_class(u.DecalComponent)
    c.set_decal_material(get(p))
    setp(c,decal_size=u.Vector(9,99,99),fade_screen_size=0.)
    items.append((a,n,u.Vector(),u.Vector(99,99,0),272))
    continue
   if n.startswith('BP_'):
    a=spawn(get(p).generated_class(),n,0,0,0,90)
    models=[comp for comp in a.get_components_by_class(u.StaticMeshComponent) if comp.static_mesh]
    log((n,len(models)))
    assert models,n
   else:
    a=spawn(u.StaticMeshActor,n,0,0,0,90)
    c=a.static_mesh_component;c.set_static_mesh(get(p))
    c.set_collision_profile_name('BlockAll' if p in {assets[k] for k in blocks|rounds} else 'NoCollision')
   o,e=a.get_actor_bounds(False)
   items.append((a,n,o,e,max(244,2*e.y+83)))
  dep=max(220,max(2*i[3].x for i in items)+94)
  x+=dep/2+332
  y=-sum(i[4] for i in items)*.5
  log((cat,x,y,dep))
  assert y>-3600,(cat,y)
  plinth(x,-y+144,5,158,158,10,'Limestone')
  actor=spawn(u.SkeletalMeshActor,'Manny '+cat,x,-y+144,11,180)
  actor.skeletal_mesh_component.set_skeletal_mesh_asset(manny)
  title('Manny',x-82,-y+144,12,17)
  plinth(x,-abs(y)-142,114,31,266,228,'Slate')
  title('%02d'%(ix+1),x-17,y-142,121,68)
  title(cat.upper(),x-17,y-142,65,min(26,350/len(cat)))
  plinth(x-17,y-142,108,3,179,3,'Brass')
  for j,(a,n,o,e,width) in enumerate(items):
   h=74 if e.z<42 and e.x<110 and e.y<106 else 18
   yy=y+width/2
   a.set_actor_location(u.Vector(x-o.x,yy-o.y,h+e.z-o.z+.2),False,True)
   dx=max(132,2*e.x+38)
   plinth(x,yy,h*.5,dx,width-16,h,'Limestone' if j%2==0 or isinstance(a,u.DecalActor) else 'Slate')
   plinth(x-dx/2-5,yy,22,10,width-18,44,'Slate')
   plinth(x-dx/2-11,yy,42,2,width-18,3,'Brass')
   title(n,x-dx/2-12,yy,14,min(21,(width-38)/(len(n)*.66)))
   y+=width
  for yy in range(-3200,3201,800):
   if abs(yy)>y+720:continue
   a=spawn(u.PointLight,'Soft fill',x-263,yy,540)
   c=a.get_component_by_class(u.PointLightComponent);c.set_mobility(u.ComponentMobility.MOVABLE)
   setp(c,intensity_units=u.LightUnits.LUMENS,intensity=3250.,attenuation_radius=1110.,source_radius=118.,cast_shadows=False)
  x+=dep/2
 folder='Studio'
 plinth(x*.5,0,-12,x+1500,7900,24,'Slate',True)
 for yaw,pitch,lux in [(21,-56,3.8),(212,-39,1.3)]:
  c=spawn(u.DirectionalLight,'Studio sun',0,0,900,yaw,pitch).get_component_by_class(u.DirectionalLightComponent)
  c.set_mobility(u.ComponentMobility.MOVABLE)
  setp(c,intensity=lux,light_source_angle=5.,cast_shadows=lux>2)
 spawn(u.PlayerStart,'Gallery entry',-312,0,110)
 world.get_world_settings().set_editor_property('default_game_mode',lib.load_blueprint_class('/Game/Blueprints/BP_TestGameGameMode'))
 assert u.EditorLoadingAndSavingUtils.save_map(world,gallery)
 log('gallery saved')
def verify():
 assert u.EditorLoadingAndSavingUtils.load_map(gallery)
 actors=u.get_editor_subsystem(u.EditorActorSubsystem).get_all_level_actors()
 labels={a.get_actor_label() for a in actors}
 assert {p.split('/')[-1] for p in assets.values()}<=labels
 assert len([a for a in actors if isinstance(a,u.SkeletalMeshActor)])==11+len(extra)
 check()
 projected={a.get_actor_label():a.get_component_by_class(u.DecalComponent) for a in actors if isinstance(a,u.DecalActor)}
 assert len(projected)==len(traces)
 for path in traces:
  mi=get(path)
  assert projected[mi.get_name()].get_decal_material()==mi,path
  assert L.get_material_instance_texture_parameter_value(mi,'Mask').get_name().startswith('T_'+mi.get_name()[9:].split('_Fresh')[0].split('_Dried')[0].removesuffix('_01')+'_Mask'),path
 assert len([n for n in labels if n.startswith('BP_')])==14+len(lighting)+len(floor_kits)+len(cabins)
 for name in floor_kits:
  a=next(a for a in actors if a.get_actor_label()=='BP_'+name+'_01')
  assert a.get_component_by_class(u.BoxComponent if name in bridges else u.StaticMeshComponent).get_collision_response_to_channel(u.CollisionChannel.ECC_MOVEMENT_GROUND)==u.CollisionResponseType.ECR_BLOCK,name
 for name,pts in lighting.items():
  a=next(a for a in actors if a.get_actor_label()=='BP_'+name+'_Lit_01')
  lights=a.get_components_by_class(u.PointLightComponent)
  assert len(lights)==len(pts) and all(c.get_editor_property('intensity')>0 for c in lights),name
 for a in actors:
  if a.get_actor_label().startswith(('SM_','BP_')):
   o,e=a.get_actor_bounds(False)
   assert abs(o.z-e.z-18.2)<1 or abs(o.z-e.z-74.2)<1,(a.get_actor_label(),o,e)
 for k in blocks|rounds:
  m=get(assets[k])
  assert sms.get_simple_collision_count(m)+sms.get_convex_collision_count(m)>0,k
 log(('gallery verified',len(assets),len(actors)))
if __name__=='__main__':
 if '-VerifyGallery' not in u.SystemLibrary.get_command_line():build()
 verify()
