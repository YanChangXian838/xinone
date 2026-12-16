import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
pawn = unreal.GameplayStatics.get_player_pawn(w, 0)
mesh = None
for m in pawn.get_components_by_class(unreal.SkeletalMeshComponent):
    mesh = m
anim = unreal.load_asset('/Game/DaoRu/Retargeted5/MF_Unarmed_Walk_Fwd')
mesh.set_animation_mode(unreal.AnimationMode.ANIMATION_SINGLE_NODE)
mesh.play_animation(anim, True)
log('DSH| walk single node, component scale=%s' % mesh.get_world_scale())
unreal.AutomationLibrary.take_high_res_screenshot(1280, 720, 'x_size_walk', mask_enabled=False, delay=0.8)
log('DSH| shot queued')
