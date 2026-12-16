import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
pawn = unreal.GameplayStatics.get_player_pawn(w, 0) if w else None
log('DSH| pawn=%s loc=%s' % (pawn, pawn.get_actor_location() if pawn else None))
if pawn:
    for comp in pawn.get_components_by_class(unreal.CameraComponent):
        log('DSH| cam %s world=%s rot=%s fov=%s' % (comp.get_name(), comp.get_world_location(),
                                                     comp.get_world_rotation(), comp.get_editor_property('field_of_view')))
    for comp in pawn.get_components_by_class(unreal.SpringArmComponent):
        log('DSH| arm %s world=%s len=%s' % (comp.get_name(), comp.get_world_location(),
                                             comp.get_editor_property('target_arm_length')))
    for m in pawn.get_components_by_class(unreal.SkeletalMeshComponent):
        log('DSH| mesh world=%s scale=%s' % (m.get_world_location(), m.get_world_scale()))
        log('DSH| mesh anim=%s visible=%s' % (m.get_editor_property('anim_class'), m.is_visible()))
