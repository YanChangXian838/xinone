import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
pawn = unreal.GameplayStatics.get_player_pawn(w, 0)
mesh = None
for m in pawn.get_components_by_class(unreal.SkeletalMeshComponent):
    mesh = m
manny = unreal.load_asset('/Game/Characters/Mannequins/Meshes/SKM_Manny_Simple')
anim = unreal.load_asset('/Game/Characters/Mannequins/Anims/Unarmed/MF_Unarmed_Walk_Fwd')
mesh.set_editor_property('skeletal_mesh_asset', manny)
mesh.set_animation_mode(unreal.AnimationMode.ANIMATION_SINGLE_NODE)
mesh.play_animation(anim, True)
mesh.set_position(0.35, False)
log('DSH| mannequin frozen source walk 0.35')
unreal.AutomationLibrary.take_high_res_screenshot(1280, 720, 'x_manny_walk2', mask_enabled=False, delay=0.6)
log('DSH| shot queued')

