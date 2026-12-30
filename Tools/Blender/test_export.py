"""Run in a fresh background Blender process with factory settings."""
from pathlib import Path
import bpy

folder = Path(__file__).resolve().parents[2] / "SourceArt/Temp"
folder.mkdir(parents=True, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0.5))
cube = bpy.context.object
cube.name = "SM_PipelineMeter"
bpy.ops.object.transform_apply(location=True, rotation=False, scale=False)
bpy.ops.wm.save_as_mainfile(filepath=str(folder / "SM_PipelineMeter.blend"))
bpy.ops.export_scene.fbx(filepath=str(folder / "SM_PipelineMeter.fbx"),
                         object_types={"MESH"}, mesh_smooth_type='FACE', bake_anim=False)
