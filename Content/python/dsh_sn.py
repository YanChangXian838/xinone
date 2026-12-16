import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
pawn = unreal.GameplayStatics.get_player_pawn(w, 0)
mesh = None
for m in pawn.get_components_by_class(unreal.SkeletalMeshComponent):
    mesh = m
anim = unreal.load_asset('/Game/DaoRu/Retargeted/MM_Idle')
log('DSH| anim=%s len=%s' % (anim, anim.get_play_length()))
mesh.set_animation_mode(unreal.AnimationMode.ANIMATION_SINGLE_NODE)
try:
    mesh.play_animation(anim, True)
    log('DSH| playing single node')
except Exception as e:
    log('DSH| play err %s' % str(e)[:150])
for b in ['Hips', 'Head', 'LeftFoot']:
    t = mesh.get_socket_transform(b, unreal.RelativeTransformSpace.RTS_WORLD)
    log('DSH| %s = %s' % (b, t.translation))
unreal.AutomationLibrary.take_high_res_screenshot(1280, 720, 'x_single', mask_enabled=False)
log('DSH| shot queued')
