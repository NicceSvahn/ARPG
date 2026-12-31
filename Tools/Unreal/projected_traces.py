"""Create reusable projected traces. Safe to rerun on this library."""
import unreal as u
from pathlib import Path
src=Path(u.Paths.convert_relative_path_to_full(u.Paths.project_dir()))/'SourceArt/Environment/BattleMarks'
lib=u.EditorAssetLibrary
tools=u.AssetToolsHelpers.get_asset_tools()
mel=u.MaterialEditingLibrary
tex='/Game/Art/Textures/Decals'
dst='/Game/Art/Environment/Decals'
base='/Game/Art/Materials/Decals'
def asset(folder,n,cls,factory):
 p=folder+'/'+n
 return lib.load_asset(p) if lib.does_asset_exist(p) else tools.create_asset(n,folder,cls,factory())
def import_masks():
 tasks=[]
 for f in sorted(src.glob('T_*_Mask_01.png')):
  if lib.does_asset_exist(tex+'/'+f.stem):continue
  t=u.AssetImportTask();t.filename=str(f);t.destination_path=tex;t.automated=True;t.save=False
  tasks.append(t)
 if tasks:tools.import_asset_tasks(tasks)
 masks={}
 for f in sorted(src.glob('T_*_Mask_01.png')):
  a=lib.load_asset(tex+'/'+f.stem)
  assert a,f
  a.set_editor_property('srgb',False)
  a.set_editor_property('compression_settings',u.TextureCompressionSettings.TC_MASKS)
  assert lib.save_loaded_asset(a,False)
  masks[f.stem[2:-8]]=a
 return masks
def build():
 masks=import_masks()
 m=asset(base,'M_ProjectedTrace',u.Material,u.MaterialFactoryNew)
 m.set_editor_property('material_domain',u.MaterialDomain.MD_DEFERRED_DECAL)
 m.set_editor_property('blend_mode',u.BlendMode.BLEND_TRANSLUCENT)
 mel.delete_all_material_expressions(m)
 def param(c,n,y):
  e=mel.create_material_expression(m,c,-500,y)
  e.set_editor_property('parameter_name',n)
  return e
 e=param(u.MaterialExpressionTextureSampleParameter2D,'Mask',230)
 e.set_editor_property('texture',masks['Blood_Pool'])
 e.set_editor_property('sampler_type',u.MaterialSamplerType.SAMPLERTYPE_MASKS)
 assert mel.connect_material_property(e,'R',u.MaterialProperty.MP_OPACITY)
 v=param(u.MaterialExpressionVectorParameter,'Tint',-260)
 v.set_editor_property('default_value',u.LinearColor(.12,.004,.002,1))
 assert mel.connect_material_property(v,'',u.MaterialProperty.MP_BASE_COLOR)
 r=param(u.MaterialExpressionScalarParameter,'Roughness',0)
 r.set_editor_property('default_value',.26)
 assert mel.connect_material_property(r,'',u.MaterialProperty.MP_ROUGHNESS)
 mel.recompile_material(m)
 assert lib.save_loaded_asset(m,False)
 styles={'Fresh':(.144,.003,.0015,.22),'Dried':(.043,.008,.004,.87),'Mud':(.051,.026,.014,.72),'Soot':(.005,.004,.003,.99)}
 for k,t in masks.items():
  group=k.split('_')[0]
  for style in (['Fresh','Dried'] if group=='Blood' else [group]):
   name='MI_Decal_'+k+('_'+style if style!=group else '')+'_01'
   mi=asset(dst+'/'+group,name,u.MaterialInstanceConstant,u.MaterialInstanceConstantFactoryNew)
   mel.set_material_instance_parent(mi,m)
   a,c,d,r=styles[style]
   mel.set_material_instance_texture_parameter_value(mi,'Mask',t)
   mel.set_material_instance_vector_parameter_value(mi,'Tint',u.LinearColor(a,c,d,1))
   mel.set_material_instance_scalar_parameter_value(mi,'Roughness',r)
   mel.update_material_instance(mi)
   assert lib.save_loaded_asset(mi,False)
   assert mel.get_material_instance_texture_parameter_value(mi,'Mask')==t,name
   assert abs(mel.get_material_instance_scalar_parameter_value(mi,'Roughness')-r)<.01,name
   assert abs(mel.get_material_instance_vector_parameter_value(mi,'Tint').r-a)<.001,name
 u.log('LIB projected traces '+str(len(lib.list_assets(dst,True,False))))
if __name__=='__main__':build()
