import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
pawn = unreal.GameplayStatics.get_player_pawn(w, 0)
cm = pawn.get_editor_property('character_movement')
cm.set_editor_property('max_walk_speed', 200.0)
cm.velocity = unreal.Vector(200.0, 0.0, 0.0)
log('DSH| velocity set %s' % cm.velocity)
unreal.AutomationLibrary.take_high_res_screenshot(1280, 720, 'x_walk2', mask_enabled=False, delay=1.2)
log('DSH| shot queued')

