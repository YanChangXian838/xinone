import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
pawn = unreal.GameplayStatics.get_player_pawn(w, 0)
try:
    pawn.add_movement_input(unreal.Vector(1.0, 0.0, 0.0), 1.0)
    log('DSH| moved')
except Exception as e:
    log('DSH| move err %s' % str(e)[:120])
mv = pawn.get_character_movement()
log('DSH| velocity=%s' % mv.velocity)
unreal.AutomationLibrary.take_high_res_screenshot(1280, 720, 'zhafa_walk', mask_enabled=False, delay=0.5)
log('DSH| shot queued')
