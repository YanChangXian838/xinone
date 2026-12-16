import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
pawn = unreal.GameplayStatics.get_player_pawn(w, 0)
mesh = None
for m in pawn.get_components_by_class(unreal.SkeletalMeshComponent):
    mesh = m
mesh.set_editor_property('relative_rotation', unreal.Rotator(pitch=0.0, yaw=90.0, roll=0.0))
mesh.set_animation_mode(unreal.AnimationMode.ANIMATION_SINGLE_NODE)
anim = unreal.load_asset('/Game/DaoRu/Final3/MF_Unarmed_Walk_Fwd')
mesh.play_animation(anim, True)
mesh.set_position(0.35, False)
log('DSH| facing camera, frozen walk 0.35 (Final3)')
unreal.AutomationLibrary.take_high_res_screenshot(1280, 720, 'x_front_walk3', mask_enabled=False, delay=0.8)
log('DSH| shot queued')

