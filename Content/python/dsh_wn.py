import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
pawn = unreal.GameplayStatics.get_player_pawn(w, 0)
mesh = None
for m in pawn.get_components_by_class(unreal.SkeletalMeshComponent):
    mesh = m
mesh.set_animation_mode(unreal.AnimationMode.ANIMATION_SINGLE_NODE)
anim = unreal.load_asset('/Game/DaoRu/Final/MF_Unarmed_Walk_Fwd')
mesh.play_animation(anim, True)
log('DSH| single node walk (profile view follows)')
