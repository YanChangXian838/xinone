import unreal

log = unreal.log
abp = unreal.load_asset('/Game/DaoRu/Final/ABP_Unarmed')
log('DSH| abp save=%s' % unreal.EditorAssetLibrary.save_loaded_asset(abp, False))
bp = unreal.load_asset('/Game/DaoRu/BP_Player')
log('DSH| bp save=%s' % unreal.EditorAssetLibrary.save_loaded_asset(bp, False))

sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
pawn = unreal.GameplayStatics.get_player_pawn(w, 0)
cm = pawn.get_editor_property('character_movement')
cm.set_editor_property('braking_deceleration', 0.0)
cm.set_editor_property('braking_friction_factor', 0.0)
cm.velocity = unreal.Vector(0.0, -300.0, 0.0)
log('DSH| walking at 300, vel=%s' % cm.velocity)
unreal.AutomationLibrary.take_high_res_screenshot(1280, 720, 'x_walk300', mask_enabled=False, delay=0.7)
log('DSH| shot queued')
