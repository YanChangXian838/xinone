import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
pc = unreal.GameplayStatics.get_player_controller(w, 0)
old = unreal.GameplayStatics.get_player_pawn(w, 0)
loc = old.get_actor_location()
rot = old.get_actor_rotation()
cls = unreal.load_class(None, '/Game/DaoRu/BP_Player_Nan.BP_Player_Nan_C')
new = None
try:
    new = unreal.GameplayStatics.begin_spawn_actor_from_class(w, cls, loc, rot)
except Exception as e:
    log('DSH| spawn err %s' % str(e)[:200])
log('DSH| spawned=%s' % new)
if new:
    pc.possess(new)
    log('DSH| possessed=%s' % pc.get_pawn())
    old.destroy()
    log('DSH| old destroyed, pawn now=%s' % pc.get_pawn())
    mesh = None
    for comp in new.get_components_by_class(unreal.SkeletalMeshComponent):
        mesh = comp
    log('DSH| mesh=%s anim=%s' % (mesh.get_editor_property('skeletal_mesh_asset'), mesh.get_editor_property('anim_class')))
    log('DSH| move comp=%s' % new.get_character_movement())
