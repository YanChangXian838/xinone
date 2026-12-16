import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
pawn = unreal.GameplayStatics.get_player_pawn(w, 0)
comp = None
for c2 in pawn.get_components_by_class(unreal.SkeletalMeshComponent):
    comp = c2
log('DSH| pawn z=%.1f' % pawn.get_actor_location().z)
n = comp.get_num_bones()
low = None
for i in range(n):
    try:
        name = comp.get_bone_name(i)
        t = comp.get_socket_transform(name, unreal.RelativeTransformSpace.RTS_WORLD)
        z = t.translation.z
        if low is None or z < low[1]:
            low = (name, z)
    except Exception as e:
        continue
if low:
    log('DSH| lowest bone=%s z=%.1f (bones=%d)' % (low[0], low[1], n))
else:
    log('DSH| no bones measured (n=%d)' % n)
