import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
pawn = unreal.GameplayStatics.get_player_pawn(w, 0)
pawn.set_actor_location(unreal.Vector(0.0, 0.0, 302.0), False, False)
cm = pawn.get_editor_property('character_movement')
cm.set_editor_property('braking_deceleration', 0.0)
cm.set_editor_property('braking_friction_factor', 0.0)
cm.velocity = unreal.Vector(0.0, -400.0, 0.0)
log('DSH| teleported, velocity=%s' % cm.velocity)
cm.velocity = unreal.Vector(0.0, -300.0, 0.0)
for i, d in enumerate([0.05, 0.35, 0.75]):
    unreal.AutomationLibrary.take_high_res_screenshot(1280, 720, 'x_seq_%d' % i, mask_enabled=False, delay=d)
log('DSH| 3 shots queued')
