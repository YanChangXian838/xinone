import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
pawn = unreal.GameplayStatics.get_player_pawn(w, 0)
mesh = None
for m in pawn.get_components_by_class(unreal.SkeletalMeshComponent):
    mesh = m
for bone in ['Hips', 'Head', 'LeftFoot', 'RightFoot', 'LeftHand']:
    try:
        t = mesh.get_socket_transform(bone, unreal.RelativeTransformSpace.RTS_WORLD)
        log('DSH| %s -> %s' % (bone, t.translation))
    except Exception as e:
        log('DSH| %s err %s' % (bone, str(e)[:100]))
log('DSH| any anim=%s' % mesh.get_anim_instance())
