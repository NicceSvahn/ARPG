import unreal as u,json
from pathlib import Path
import sys
tool_dir = str(Path(__file__).resolve().parent)
if tool_dir not in sys.path:
 sys.path.insert(0, tool_dir)
from art_lookup import art_load, art_exists, art_create, destination
src=Path(u.Paths.convert_relative_path_to_full(u.Paths.project_dir()))/'SourceArt/Weapons/NexusReaver'
dst='/Game/Weapons/NexusReaver'
tools=u.AssetToolsHelpers.get_asset_tools()
lib=u.EditorAssetLibrary
L=u.MaterialEditingLibrary
meshpath=dst+'/SM_NexusReaver'
if not art_exists(meshpath):
 t=u.AssetImportTask()
 t.filename=str(src/'SM_NexusReaver.fbx')
 destination(t,dst)
 t.automated=True
 t.save=True
 f=u.FbxImportUI()
 f.import_materials=False
 f.import_textures=False
 f.import_as_skeletal=False
 f.static_mesh_import_data.combine_meshes=True
 t.options=f
 tools.import_asset_tasks([t])
mesh=art_load(meshpath)
slots=[str(x.material_slot_name) for x in mesh.static_materials]
u.log('REAVER '+str(slots)+' '+str(mesh.get_bounds()))
def expr(kind,**args):
 n=L.create_material_expression(mat,getattr(u,'MaterialExpression'+kind))
 for key,val in args.items():n.set_editor_property(key,val)
 return n
def wire(a,c,p=''):
 assert L.connect_material_expressions(a,'',c,p),str(c)
def plug(a,p):
 assert L.connect_material_property(a,'',getattr(u.MaterialProperty,'MP_'+p)),p
for name,color,metal,rough,glow in json.loads((src/'palette.json').read_text()):
 label='M_NR_'+name
 path=dst+'/'+label
 mat=art_load(path) if art_exists(path) else art_create(label,dst,u.Material,u.MaterialFactoryNew())
 L.delete_all_material_expressions(mat)
 plug(expr('Constant3Vector',constant=u.LinearColor(*color,1)),'BASE_COLOR')
 plug(expr('Constant',r=metal),'METALLIC')
 plug(expr('Constant',r=rough),'ROUGHNESS')
 if glow:
  plug(expr('Constant3Vector',constant=u.LinearColor(*[x*glow for x in color],1)),'EMISSIVE_COLOR')
 if name=='Storm':
  mat.set_editor_property('blend_mode',u.BlendMode.BLEND_MASKED)
  mat.set_editor_property('two_sided',True)
  mat.set_editor_property('opacity_mask_clip_value',.77)
  mask=expr('ComponentMask',r=True,g=False,b=False,a=False)
  wire(expr('TextureCoordinate'),mask)
  speed=expr('Multiply',const_b=4.15)
  wire(expr('Time'),speed,'A')
  plus=expr('Add')
  wire(speed,plus,'A')
  wire(mask,plus,'B')
  wave=expr('Sine',period=1.)
  wire(plus,wave)
  plug(wave,'OPACITY_MASK')
 L.layout_material_expressions(mat)
 L.recompile_material(mat)
 assert lib.save_loaded_asset(mat,False)
 idx=slots.index(name)
 mesh.set_material(idx,mat)
assert lib.save_loaded_asset(mesh,False)
u.log('REAVER PASS '+str([mesh.get_material(i).get_name() for i in range(len(slots))]))
