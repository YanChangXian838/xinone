import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
pawn = unreal.GameplayStatics.get_player_pawn(w, 0)
mesh = None
for m in pawn.get_components_by_class(unreal.SkeletalMeshComponent):
    mesh = m
anim = unreal.load_asset('/Game/DaoRu/Retargeted5/MM_Idle')
mesh.set_editor_property('skeletal_mesh_asset', unreal.load_asset('/Game/DaoRu/model/8k。短发mixamo_'))
mesh.set_animation_mode(unreal.AnimationMode.ANIMATION_SINGLE_NODE)
mesh.play_animation(anim, True)
log('DSH| Retargeted5 idle single node len=%.2f' % anim.get_play_length())
unreal.AutomationLibrary.take_high_res_screenshot(1280, 720, 'x_idle5', mask_enabled=False, delay=1.0)
log('DSH| shot queued')
