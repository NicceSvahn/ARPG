"""LeahCandles environment assembly for Unreal Editor 5.8."""
import unreal as u,json
from pathlib import Path
import sys
tool_dir = str(Path(__file__).resolve().parent)
if tool_dir not in sys.path:
 sys.path.insert(0, tool_dir)
from art_lookup import art_load, art_exists, art_create, destination
src=Path(u.Paths.convert_relative_path_to_full(u.Paths.project_dir()))/'SourceArt/Environment/Props/LeahCandles'

dst='/Game/Blueprints/Maps/Environment/Props/LeahCandles'

lib=u.EditorAssetLibrary
tools=u.AssetToolsHelpers.get_asset_tools()
def log(v):u.log('EDSVAD '+str(v))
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
 for name in ['Wax','Flame','Wick']:
  label='M_LC_'+name;folder=dst+'/Materials'
  mat=load('Materials',label) if art_exists(folder+'/'+label) else art_create(label,folder,u.Material,u.MaterialFactoryNew())
  L.delete_all_material_expressions(mat)
  def node(kind,**kwargs):
   obj=L.create_material_expression(mat,getattr(u,'MaterialExpression'+kind))
   for k,v in kwargs.items():obj.set_editor_property(k,v)
   return obj
  def plug(n,p):assert L.connect_material_property(n,'',getattr(u.MaterialProperty,'MP_'+p))
  def col(values):return node('Constant3Vector',constant=u.LinearColor(*values,1))
  def mul(a,b):
   o=node('Multiply')
   for k,v in [('A',a),('B',b)]:assert L.connect_material_expressions(v,'',o,k)
   return o
  if name=='Wax':
   def sample(k):
    tx=load('Textures','T_LC_'+k)
    for prop in ['address_x','address_y']:tx.set_editor_property(prop,u.TextureAddress.TA_CLAMP)
    lib.save_loaded_asset(tx,False)
    return node('TextureSample',texture=tx)
   plug(sample('Wax'),'BASE_COLOR')
   plug(mul(sample('Amber'),node('Constant',r=1.48)),'EMISSIVE_COLOR')
   plug(node('Constant',r=.61),'ROUGHNESS')
   plug(node('Constant',r=.31),'SPECULAR')
  elif name=='Wick':
   plug(col([.018,.009,.005]),'BASE_COLOR')
   plug(node('Constant',r=.86),'ROUGHNESS')
  else:
   clock=node('Time');coord=node('TextureCoordinate')
   def effect(code):
    ins=[]
    for label in ('SecondsNow','PaintUV'):
     i=u.CustomInput();i.set_editor_property('input_name',label);ins.append(i)
    e=node('Custom',inputs=ins,code=code,output_type=u.CustomMaterialOutputType.CMOT_FLOAT3)
    for k,v in [('SecondsNow',clock),('PaintUV',coord)]:assert L.connect_material_expressions(v,'',e,k)
    return e
   ph="""float h=saturate(1.0-PaintUV.y);
float t=SecondsNow;
float k=PaintUV.x*14.1;
float a=sin(6.7*t+k)+0.4*sin(14.1*t-2*k);
float b=sin(9.3*t-2*k)+0.25*cos(21*t+k);
"""
   plug(effect(ph+"return h*h*float3(0.39*a,0.22*b,0.34*b+0.14*a);"),'WORLD_POSITION_OFFSET')
   plug(effect(ph+"return lerp(float3(5,1.25,0.22),float3(18,13,6.8),smoothstep(0.04,0.56,h))*(1.0+0.075*b+0.04*a);"),'EMISSIVE_COLOR')
  L.layout_material_expressions(mat);L.recompile_material(mat)
  assert lib.save_loaded_asset(mat,False)
  mats[name]=mat
 mesh=load('Meshes','SM_LC_Votive')
 for i,slot in enumerate(mesh.static_materials):
  log(slot.material_slot_name)
  mesh.set_material(i,mats[str(slot.material_slot_name)])
 assert lib.save_loaded_asset(mesh,False)
def verify():
 mesh=load('Meshes','SM_LC_Votive')
 names={slot.material_interface.get_name() for slot in mesh.static_materials}
 log((names,mesh.get_bounds()))
 assert names=={'M_Wick','M_Wax','M_Flame'}
 assert 21<mesh.get_bounds().box_extent.z<29
 for k in ['MP_WORLD_POSITION_OFFSET','MP_EMISSIVE_COLOR']:
  assert u.MaterialEditingLibrary.get_material_property_input_node(load('Materials','M_LC_Flame'),getattr(u.MaterialProperty,k))
 log('votive verified')
if '-CheckVotive' not in u.SystemLibrary.get_command_line():assets()
verify()
