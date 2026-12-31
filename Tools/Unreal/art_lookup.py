"""Resolve stable source IDs to Content Browser paths."""
import json
from pathlib import Path
import unreal as u
PATHS = json.loads((Path(__file__).with_name('art_paths.json')).read_text(encoding='utf-8-sig'))

def art_load(source):
    return u.EditorAssetLibrary.load_asset(PATHS.get(source, source))

def art_exists(source):
    return u.EditorAssetLibrary.does_asset_exist(PATHS.get(source, source))

def art_create(label, folder, cls, factory):
    target = PATHS[folder + '/' + label]
    directory, name = target.rsplit('/', 1)
    return u.AssetToolsHelpers.get_asset_tools().create_asset(name, directory, cls, factory)

def destination(task, folder):
    target = PATHS[folder + '/' + Path(task.filename).stem]
    directory, name = target.rsplit('/', 1)
    task.destination_path = directory
    task.destination_name = name
