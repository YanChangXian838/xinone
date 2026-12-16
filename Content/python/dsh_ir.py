import unreal, time

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
pawn = unreal.GameplayStatics.get_player_pawn(w, 0)
mesh = None
for m in pawn.get_components_by_class(unreal.SkeletalMeshComponent):
    mesh = m
mesh.set_animation_mode(unreal.AnimationMode.ANIMATION_SINGLE_NODE)
time.sleep(0.1)
anim = unreal.load_asset('/Game/DaoRu/Retargeted5/MM_Idle')
mesh.play_animation(anim, True)
log('DSH| playing MM_Idle single node, mode=%s' % mesh.get_editor_property('animation_mode'))
unreal.AutomationLibrary.take_high_res_screenshot(1280, 720, 'x_idle_retry', mask_enabled=False, delay=1.5)
log('DSH| shot queued')
