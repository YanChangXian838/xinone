import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
if not w:
    log('DSH| no PIE world')
else:
    pawn = unreal.GameplayStatics.get_player_pawn(w, 0)
    log('DSH| pawn=%s' % pawn)
    for comp in pawn.get_components_by_class(unreal.SkeletalMeshComponent):
        log('DSH| mesh=%s anim=%s mode=%s' % (comp.get_editor_property('skeletal_mesh_asset'),
                                              comp.get_editor_property('anim_class'),
                                              comp.get_editor_property('animation_mode')))
        log('DSH| loc=%s scale=%s rot=%s' % (comp.get_editor_property('relative_location'),
                                             comp.get_editor_property('relative_scale3d'),
                                             comp.get_editor_property('relative_rotation')))
        log('DSH| animInstance=%s' % comp.get_anim_instance())
