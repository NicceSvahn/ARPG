# Blender and Unreal assets

Use Codex/<category>/<task> for every branch created or edited by Codex.
Examples include Codex/art/wooden-table and Codex/animation/axe-cleave.
Keep art changes separate from unrelated gameplay edits.

Install Git LFS and run `git lfs install --local` once per clone, then
`git lfs pull`. Check the repository owner's LFS usage and budget before
the first push. Hooks and local filters are shared by linked worktrees.

## Asset layout

Use SourceArt/Environment/Props/Torch/ for Torch.blend, Torch.fbx,
References/ and Textures/. Other roots include Characters, Animations,
Weapons and Materials. Use relative texture paths and lowercase extensions.
Keep previews, caches and temporary exports under SourceArt/Previews,
/Cache and /Temp respectively. These three directories are disposable.

LFS tracks .blend and SourceArt files ending in .fbx, .obj, .glb, .png,
.tga, .exr or .psd. Import approved exports into the matching Content
folder. Unreal packages stay in regular Git. Coordinate binary edits with
other contributors. Review scale, pivot, materials and collision in Unreal.
Before committing, inspect git status, git diff --cached --stat and
git lfs status. Never stage temporary output.

## Local smoke test (PowerShell)

Run from the project root after building TestGameEditor Win64 Development.
Adjust installed paths as needed. The Blender script resets its own session
and overwrites only the test cube in SourceArt/Temp. Use a fresh process.

```powershell
& 'E:/Blender/blender.exe' --background --factory-startup --python-exit-code 1 --python Tools/Blender/test_export.py
if ($LASTEXITCODE) { throw 'Blender export failed' }
& 'E:/Unreal Engine/UE_5.8_Installed/Windows/Engine/Binaries/Win64/UnrealEditor-Cmd.exe' "$PWD/TestGame.uproject" -run=pythonscript "-script=$PWD/Tools/Unreal/test_import.py" -nullrhi -unattended -nosound -nop4 -stdout
if ($LASTEXITCODE) { throw 'Unreal import failed' }
```

Look for PIPELINE PASS and three dimensions of 100 cm in Saved/Logs/TestGame.log.
The import uses a unique temporary folder under /Game and removes it on exit.
Git does not preserve empty directories. Create optional folders when needed.
