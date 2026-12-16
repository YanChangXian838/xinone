import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
pawn = unreal.GameplayStatics.get_player_pawn(w, 0)
cm = pawn.get_editor_property('character_movement')
cm.set_editor_property('braking_deceleration', 0.0)
cm.set_editor_property('braking_friction_factor', 0.0)
cm.set_editor_property('max_acceleration', 20000.0)
cm.velocity = unreal.Vector(0.0, -300.0, 0.0)
log('DSH| walk vel=%s loc=%s' % (cm.velocity, pawn.get_actor_location()))
unreal.AutomationLibrary.take_high_res_screenshot(1280, 720, 'x_feet_walk', mask_enabled=False, delay=0.6)
log('DSH| shot queued')
