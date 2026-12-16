import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
pawn = unreal.GameplayStatics.get_player_pawn(w, 0)
mesh = None
for m in pawn.get_components_by_class(unreal.SkeletalMeshComponent):
    mesh = m
log('DSH| before anim=%s' % mesh.get_anim_instance())
mesh.set_anim_instance_class(None)
log('DSH| anim cleared')
unreal.AutomationLibrary.take_high_res_screenshot(1280, 720, 'x_refpose', mask_enabled=False)
log('DSH| shot queued')
