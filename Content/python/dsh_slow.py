import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
pawn = unreal.GameplayStatics.get_player_pawn(w, 0)
cm = pawn.get_editor_property('character_movement')
cm.set_editor_property('braking_deceleration', 0.0)
cm.set_editor_property('braking_friction_factor', 0.0)
cm.velocity = unreal.Vector(0.0, -120.0, 0.0)
log('DSH| walking slow 120')
unreal.AutomationLibrary.take_high_res_screenshot(1280, 720, 'x_slow', mask_enabled=False, delay=0.8)
log('DSH| shot queued')
