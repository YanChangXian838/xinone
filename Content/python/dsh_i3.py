import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
pawn = unreal.GameplayStatics.get_player_pawn(w, 0)
mesh = None
for m in pawn.get_components_by_class(unreal.SkeletalMeshComponent):
    mesh = m
char = unreal.load_asset('/Game/DaoRu/model/8k。短发mixamo_')
mesh.set_editor_property('skeletal_mesh_asset', char)
anim = unreal.load_asset('/Game/DaoRu/Retargeted3/MM_Idle')
mesh.set_animation_mode(unreal.AnimationMode.ANIMATION_SINGLE_NODE)
mesh.play_animation(anim, True)
log('DSH| Retargeted3 idle single node: %s' % anim)
unreal.AutomationLibrary.take_high_res_screenshot(1280, 720, 'x_idle3', mask_enabled=False)
log('DSH| shot queued')
