import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
pawn = unreal.GameplayStatics.get_player_pawn(w, 0)
mesh = None
for m in pawn.get_components_by_class(unreal.SkeletalMeshComponent):
    mesh = m
user_anim = unreal.load_asset('/Game/DaoRu/8k。短发mixamo__Anim')
log('DSH| user anim=%s length=%s' % (user_anim, user_anim.get_play_length()))
mesh.set_animation_mode(unreal.AnimationMode.ANIMATION_SINGLE_NODE)
mesh.play_animation(user_anim, True)
log('DSH| playing user anim')
unreal.AutomationLibrary.take_high_res_screenshot(1280, 720, 'x_useranim', mask_enabled=False)
log('DSH| shot queued')
