import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
pawn = unreal.GameplayStatics.get_player_pawn(w, 0)
mesh = None
for m in pawn.get_components_by_class(unreal.SkeletalMeshComponent):
    mesh = m
anim = unreal.load_asset('/Game/DaoRu/Retargeted3/MF_Unarmed_Walk_Fwd')
log('DSH| anim=%s len=%.2f' % (anim, anim.get_play_length()))
mesh.set_animation_mode(unreal.AnimationMode.ANIMATION_SINGLE_NODE)
mesh.play_animation(anim, True)
log('DSH| playing walk single node')
unreal.AutomationLibrary.take_high_res_screenshot(1280, 720, 'x_walk_single', mask_enabled=False)
log('DSH| shot queued')
