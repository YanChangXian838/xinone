import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
pc = unreal.GameplayStatics.get_player_controller(w, 0)
old = unreal.GameplayStatics.get_player_pawn(w, 0)
loc = old.get_actor_location()
rot = old.get_actor_rotation()
cls = unreal.load_class(None, '/Game/DaoRu/BP_Player_Nan.BP_Player_Nan_C')
eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
new = eas.spawn_actor_from_class(cls, loc, rot)
log('DSH| spawned=%s' % new)
if new:
    pc.possess(new)
    log('DSH| possessed=%s' % pc.get_pawn())
    old.destroy_actor()
    log('DSH| pawn now=%s' % pc.get_pawn())
    for comp in new.get_components_by_class(unreal.SkeletalMeshComponent):
        log('DSH| mesh=%s anim=%s' % (comp.get_editor_property('skeletal_mesh_asset'), comp.get_editor_property('anim_class')))
    mv = new.get_character_movement()
    log('DSH| movement=%s' % mv)
