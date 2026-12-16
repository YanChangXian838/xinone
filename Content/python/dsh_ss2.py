import unreal

log = unreal.log
unreal.AutomationLibrary.take_high_res_screenshot(1280, 720, 'zhafa_state', mask_enabled=False, delay=1.0)
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
pawn = unreal.GameplayStatics.get_player_pawn(w, 0)
log('DSH| pawn loc=%s' % pawn.get_actor_location())
for comp in pawn.get_components_by_class(unreal.SkeletalMeshComponent):
    log('DSH| mesh=%s mode=%s' % (comp.get_editor_property('skeletal_mesh_asset'), comp.get_editor_property('animation_mode')))
    log('DSH| rel loc=%s rot=%s scale=%s' % (comp.get_editor_property('relative_location'),
                                             comp.get_editor_property('relative_rotation'),
                                             comp.get_editor_property('relative_scale3d')))
    try:
        b = comp.bounds
        log('DSH| bounds org=%s ext=%s' % (b.origin, b.box_extent))
    except Exception as e:
        log('DSH| bounds err %s' % str(e)[:80])
log('DSH| shot queued')
