import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
pawn = unreal.GameplayStatics.get_player_pawn(w, 0)
cm = pawn.get_editor_property('character_movement')
try:
    cm.set_editor_property('braking_deceleration', 0.0)
    cm.set_editor_property('braking_friction_factor', 0.0)
    log('DSH| braking disabled')
except Exception as e:
    log('DSH| braking err %s' % str(e)[:120])
cm.velocity = unreal.Vector(200.0, 0.0, 0.0)
log('DSH| velocity=%s' % cm.velocity)
unreal.AutomationLibrary.take_high_res_screenshot(1280, 720, 'x_walk_abp', mask_enabled=False, delay=0.9)
log('DSH| shot queued')
