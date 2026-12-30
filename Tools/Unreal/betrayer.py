import unreal as u,json
from pathlib import Path
src=Path(u.Paths.convert_relative_path_to_full(u.Paths.project_dir()))/'SourceArt/Weapons/Betrayer'
dst='/Game/Weapons/Betrayer'
tools=u.AssetToolsHelpers.get_asset_tools()
lib=u.EditorAssetLibrary
L=u.MaterialEditingLibrary
meshpath=dst+'/SM_Betrayer'
if not lib.does_asset_exist(meshpath):
 t=u.AssetImportTask()
 t.filename=str(src/'SM_Betrayer.fbx')
 t.destination_path=dst
 t.automated=True
 t.save=True
 f=u.FbxImportUI()
 f.import_materials=False
 f.import_textures=False
 f.import_as_skeletal=False
 f.static_mesh_import_data.combine_meshes=True
 t.options=f
 tools.import_asset_tasks([t])
mesh=lib.load_asset(meshpath)
slots=[str(x.material_slot_name) for x in mesh.static_materials]
u.log('BETRAYER '+str(slots)+' '+str(mesh.get_bounds()))
def expr(kind,**args):
 n=L.create_material_expression(mat,getattr(u,'MaterialExpression'+kind))
 for key,val in args.items():n.set_editor_property(key,val)
 return n
def wire(a,c,p=''):
 assert L.connect_material_expressions(a,'',c,p),str(c)
def plug(a,p):
 assert L.connect_material_property(a,'',getattr(u.MaterialProperty,'MP_'+p)),p
if not lib.does_asset_exist(dst+'/T_BetrayerWear'):
 t=u.AssetImportTask()
 t.filename=str(src/'T_BetrayerWear.png')
 t.destination_path=dst
 t.automated=True
 t.save=True
 tools.import_asset_tasks([t])
tex=lib.load_asset(dst+'/T_BetrayerWear')
assert tex
for name,color,metal,rough,glow in json.loads((src/'palette.json').read_text()):
 label='M_BH_'+name
 path=dst+'/'+label
 mat=lib.load_asset(path) if lib.does_asset_exist(path) else tools.create_asset(label,dst,u.Material,u.MaterialFactoryNew())
 L.delete_all_material_expressions(mat)
 mul=expr('Multiply')
 wire(expr('Constant3Vector',constant=u.LinearColor(*color,1)),mul,'A')
 wire(expr('TextureSample',texture=tex),mul,'B')
 plug(mul,'BASE_COLOR')
 plug(expr('Constant',r=metal),'METALLIC')
 plug(expr('Constant',r=rough),'ROUGHNESS')
 if glow:
  plug(expr('Constant3Vector',constant=u.LinearColor(*[x*glow for x in color],1)),'EMISSIVE_COLOR')
 L.layout_material_expressions(mat)
 L.recompile_material(mat)
 assert lib.save_loaded_asset(mat,False)
 idx=slots.index(name)
 mesh.set_material(idx,mat)
assert lib.save_loaded_asset(mesh,False)
u.log('BETRAYER PASS '+str([mesh.get_material(i).get_name() for i in range(len(slots))]))



u.log('BETRAYER collision '+str(len(mesh.get_editor_property('body_setup').get_editor_property('agg_geom').get_editor_property('convex_elems'))))
factory=u.BlueprintFactory()
factory.set_editor_property('parent_class',u.Actor)
label='BP_Betrayer'
if not lib.does_asset_exist(dst+'/'+label):
 bp=tools.create_asset(label,dst,u.Blueprint,factory)
 sub=u.get_engine_subsystem(u.SubobjectDataSubsystem)
 funcs=u.SubobjectDataBlueprintFunctionLibrary
 root=sub.k2_gather_subobject_data_for_blueprint(bp)[0]
 def component(parent,cls,name):
  handle,reason=sub.add_new_subobject(u.AddNewSubobjectParams(parent_handle=parent,new_class=cls,blueprint_context=bp))
  sub.rename_subobject(handle,u.Text(name))
  return handle,funcs.get_object_for_blueprint(funcs.get_data(handle),bp)
 h,m=component(root,u.StaticMeshComponent,'Axe')
 m.set_static_mesh(mesh)
 m.set_editor_property('mobility',u.ComponentMobility.MOVABLE)
 for sign in [-1,1]:
  _,light=component(h,u.PointLightComponent,'GlowFront' if sign==1 else 'GlowBack')
  light.set_editor_property('relative_location',u.Vector(-77,sign*9,-6))
  light.set_editor_property('mobility',u.ComponentMobility.MOVABLE)
  light.set_editor_property('cast_shadows',False)
  light.set_editor_property('intensity_units',u.LightUnits.LUMENS)
  light.set_editor_property('intensity',4.0)
  light.set_editor_property('light_color',u.Color(245,255,170,255))
  light.set_editor_property('attenuation_radius',29.)
  light.set_editor_property('source_radius',3.)
  light.set_editor_property('volumetric_scattering_intensity',1.8)
 u.BlueprintEditorLibrary.compile_blueprint(bp)
 assert lib.save_loaded_asset(bp,False)
u.log('BETRAYER BP saved')
