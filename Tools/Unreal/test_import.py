"""Import a disposable one-metre cube using Unreal Python."""
from pathlib import Path
import uuid
import unreal as ue

source = Path(ue.Paths.convert_relative_path_to_full(ue.Paths.project_dir())) / "SourceArt/Temp/SM_PipelineMeter.fbx"
assert source.is_file(), source
folder = "/Game/PipelineTest_" + uuid.uuid4().hex
assets = ue.EditorAssetLibrary
assert not assets.does_directory_exist(folder)
task = ue.AssetImportTask()
task.filename = str(source)
task.destination_path = folder
task.automated = True
task.save = True
opts = ue.FbxImportUI()
opts.import_materials = False
opts.import_textures = False
opts.import_as_skeletal = False
task.options = opts
try:
    ue.AssetToolsHelpers.get_asset_tools().import_asset_tasks([task])
    mesh, = [a for a in task.get_objects() if isinstance(a, ue.StaticMesh)]
    assert assets.does_asset_exist(mesh.get_path_name())
    extent = mesh.get_bounds().box_extent
    sizes = [2 * v for v in (extent.x, extent.y, extent.z)]
    assert all(abs(n - 100) < 0.1 for n in sizes), sizes
    ue.log(f"PIPELINE PASS {mesh.get_path_name()} {sizes} cm")
finally:
    if assets.does_directory_exist(folder):
        assert assets.delete_directory(folder), folder
