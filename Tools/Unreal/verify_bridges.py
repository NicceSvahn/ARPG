"""Launch in a fresh UnrealEditor-Cmd process with -unattended -ExecutePythonScript.
Creates a temporary elevated bridge in memory. Never save the test world.
Require the 'LIB PIE passed' log marker in addition to checking the exit code.
"""
import unreal as u
import time,traceback
if '-unattended' not in u.SystemLibrary.get_command_line().lower():
 raise RuntimeError('Run unattended in a separate editor process')
def log(s):u.log('LIB '+str(s))
lib=u.EditorAssetLibrary
u.AssetRegistryHelpers.get_asset_registry().search_all_assets(True)
sub=u.get_editor_subsystem(u.LevelEditorSubsystem)
editor=u.get_editor_subsystem(u.UnrealEditorSubsystem)
util=u.EditorLoadingAndSavingUtils
state='start'
t=time.monotonic()
def stop():
 u.unregister_slate_post_tick_callback(handle)
 u.EditorPythonScripting.set_keep_python_script_alive(False)
def tick(dt):
 global state,t,origin
 try:
  now=time.monotonic()
  if now-t>55:raise RuntimeError('timeout '+state)
  if state=='start':
   w=util.load_map('/Game/Blueprints/Maps/L_AssetGallery')
   ed=u.get_editor_subsystem(u.EditorActorSubsystem)
   names=sorted(a.get_actor_label() for a in ed.get_all_level_actors() if a.get_actor_label().startswith('BP_Floor_Bridge_'))
   assert len(names)==8
   for i,n in enumerate(names):
    p=u.Vector(i*400,0,1200)
    a=ed.spawn_actor_from_class(lib.load_blueprint_class('/Game/Art/Environment/Assemblies/'+n),p)
    for x in [-199,0,199]:
     for y in [-98,0,98]:
      h=u.SystemLibrary.line_trace_single(w,p+u.Vector(x,y,510),p+u.Vector(x,y,-44),u.TraceTypeQuery.ECC_MOVEMENT_GROUND,False,[],u.DrawDebugTrace.NONE)
      assert h and a in h.to_tuple() and abs(h.to_tuple()[4].z-1200)<1,(n,x,y,h)
   log('72 deck traces passed')
   sub.editor_request_begin_play()
   state='play'
   t=now
  elif state=='play':
   w=editor.get_game_world()
   if not w:return
   p=u.GameplayStatics.get_player_pawn(w,0)
   if not p:return
   p.set_actor_location(u.Vector(-104,0,1293),False,True)
   origin=p.get_actor_location()
   log((p.get_name(),origin))
   state='move'
   t=now
  elif state=='move':
   p=u.GameplayStatics.get_player_pawn(editor.get_game_world(),0)
   p.add_movement_input(u.Vector(1,0,0),1.)
   q=p.get_actor_location()
   assert abs(origin.z-q.z)<12,q
   if q.x-origin.x>3000 or now-t>35:
    log(('movement',q))
    assert q.x-origin.x>3000 and abs(origin.z-q.z)<12
    sub.editor_request_end_play()
    state='end'
    t=now
  elif state=='end' and not sub.is_in_play_in_editor() and now-t>1:
   log('PIE passed')
   stop()
 except Exception:
  u.log_error(traceback.format_exc())
  if sub.is_in_play_in_editor():sub.editor_request_end_play()
  stop()
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle=u.register_slate_post_tick_callback(tick)
