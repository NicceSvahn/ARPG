"""Shared source manifests for drag-and-drop environment packs."""
import json
from pathlib import Path
import unreal as u
root=Path(u.Paths.convert_relative_path_to_full(u.Paths.project_dir()))
src=root/'SourceArt/Environment'
catalog={}
for file in sorted(src.glob('*/catalog.json')):
 for key,entry in json.loads(file.read_text(encoding='utf-8-sig')).items():
  assert key not in catalog,key
  folder=entry['folder']
  assert '..' not in folder and key.startswith('SM_')
  catalog[key]=dict(entry,pack=file.parent.name,path='/Game/Art/Environment/'+folder+'/'+key)

def log(s):u.log('LIB '+str(s))
lib=u.EditorAssetLibrary
tools=u.AssetToolsHelpers.get_asset_tools()
sms=u.get_editor_subsystem(u.StaticMeshEditorSubsystem)
def winter_materials():
 if not any(d['pack']=='Winter' for d in catalog.values()):return {}
 dst='/Game/Art/Textures/Winter'
 mi='/Game/Art/Materials/Instances/Winter'
 L=u.MaterialEditingLibrary
 master=lib.load_asset('/Game/Art/Materials/Masters/M_Surface')
 assert master
 for n in ['T_Powder','T_Powder_Normal']:
  path=dst+'/'+n
  if lib.does_asset_exist(path):continue
  t=u.AssetImportTask();t.automated=True;t.save=False;t.filename=str(src/'Winter'/(n+'.png'));t.destination_path=dst
  tools.import_asset_tasks([t])
  a=lib.load_asset(path)
  assert a,n
  if n.endswith('_Normal'):
   a.set_editor_property('srgb',False)
   a.set_editor_property('compression_settings',u.TextureCompressionSettings.TC_NORMALMAP)
  assert lib.save_loaded_asset(a,False)
 result={}
 for name,tex,c,r in [
  ('Snow','Winter/T_Powder',(.815,.909,1.),.81),
  ('Ice','Winter/T_Powder',(.314,.514,.63),.205),
  ('BogOak','Wood/T_Oak',(.132,.088,.064),.853),
  ('PineGrey','Wood/T_Oak',(.26,.193,.14),.879),
  ('Break','Wood/T_Oak',(.514,.335,.203),.84)]:
  path=mi+'/MI_'+name
  result[name]=path
  if lib.does_asset_exist(path):continue
  inst=tools.create_asset('MI_'+name,mi,u.MaterialInstanceConstant,u.MaterialInstanceConstantFactoryNew())
  L.set_material_instance_parent(inst,master)
  for key,f in [('Albedo',''),('Normal','_Normal')]:
   a=lib.load_asset('/Game/Art/Textures/'+tex+f)
   assert a,tex
   L.set_material_instance_texture_parameter_value(inst,key,a)
   assert L.get_material_instance_texture_parameter_value(inst,key)==a
  L.set_material_instance_vector_parameter_value(inst,'Tint',u.LinearColor(*c,1))
  L.set_material_instance_scalar_parameter_value(inst,'Roughness',r)
  L.update_material_instance(inst)
  assert lib.save_loaded_asset(inst,False)
 return result
def ingest():
 # Without -Pack= this only imports missing assets. A named pack refreshes that collection.
 command=u.SystemLibrary.get_command_line().split()
 pack=next((v[6:] for v in command if v.startswith('-Pack=')),None)
 todo={k:d for k,d in catalog.items() if (pack==d['pack'] if pack else not lib.does_asset_exist(d['path']))}
 if pack:assert todo,pack
 materials={p.split('/')[-1].split('.')[0][2:]:p for p in lib.list_assets('/Game/Art/Materials',True,False) if p.split('/')[-1].startswith('M_')}
 materials.update(winter_materials())
 for i in range(0,len(todo),12):
  batch=list(todo.items())[i:i+12]
  tasks=[]
  for key,d in batch:
   task=u.AssetImportTask()
   task.filename=str(src/d['pack']/(key+'.fbx'))
   task.destination_path=d['path'].rsplit('/',1)[0]
   task.automated=True;task.replace_existing=True;task.save=False
   opt=u.FbxImportUI()
   opt.import_materials=False;opt.import_textures=False;opt.import_as_skeletal=False
   opt.static_mesh_import_data.combine_meshes=True
   opt.static_mesh_import_data.auto_generate_collision=isinstance(d['collision'],list)
   opt.static_mesh_import_data.generate_lightmap_u_vs=False
   task.options=opt;tasks.append(task)
  tools.import_asset_tasks(tasks)
  for key,d in batch:
   m=lib.load_asset(d['path'])
   assert m and m.static_materials,key
   for j,slot in enumerate(m.static_materials):
    k=str(slot.material_slot_name)
    assert k in materials,(key,k)
    mat=lib.load_asset(materials[k])
    assert mat,k
    m.set_material(j,mat)
   if isinstance(d['collision'],list):
    log((key,sms.get_convex_collision_count(m),sms.get_simple_collision_count(m)))
    assert sms.get_convex_collision_count(m)==len(d['collision']),(key,sms.get_convex_collision_count(m))
    assert lib.save_loaded_asset(m,False)
    continue
   if sms.get_simple_collision_count(m)+sms.get_convex_collision_count(m)>0:sms.remove_collisions(m)
   if d['collision']:
    shape=u.ScriptingCollisionShapeType.NDOP10_Z if d['collision']=='round' else u.ScriptingCollisionShapeType.BOX
    assert sms.add_simple_collisions(m,shape)>=0,key
   assert lib.save_loaded_asset(m,False)
  log(('imported',i+len(batch),len(todo)))
def check():
 for k,d in catalog.items():
  m=lib.load_asset(d['path'])
  assert m and m.static_materials and all(s.material_interface for s in m.static_materials),k
  b=m.get_bounds()
  assert abs(b.origin.z-b.box_extent.z)<1.1,(k,b)
  assert all(abs(v*2-e)<1.5 for v,e in zip(b.box_extent.to_tuple(),d['size'])),(k,b,d['size'])
  if isinstance(d['collision'],list):assert sms.get_convex_collision_count(m)==len(d['collision']),k
  assert bool(sms.get_simple_collision_count(m)+sms.get_convex_collision_count(m))==bool(d['collision']),k
 log(('catalog OK',len(catalog)))
if __name__=='__main__':
 ingest()
 check()
