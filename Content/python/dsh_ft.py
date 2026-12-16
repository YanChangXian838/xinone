import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
pawn = unreal.GameplayStatics.get_player_pawn(w, 0)
comp = None
for c2 in pawn.get_components_by_class(unreal.SkeletalMeshComponent):
    comp = c2
log('DSH| pawn z=%.1f' % pawn.get_actor_location().z)
names = comp.get_editor_property('skeletal_mesh_asset').get_editor_property('skeleton').get_editor_property('bone_tree')
bn = [b.get_editor_property('name') for b in names]
log('DSH| bones=%s' % bn[:12])
low = None
for name in bn:
    try:
        t = comp.get_socket_transform(name, unreal.RelativeTransformSpace.RTS_WORLD)
        z = t.translation.z
        if low is None or z < low[1]:
            low = (name, z)
    except Exception:
        pass
log('DSH| lowest bone=%s z=%.1f' % (low[0], low[1]) if low else 'DSH| none')
log('DSH| mesh world loc=%s' % comp.get_component_location())
unreal.AutomationLibrary.take_high_res_screenshot(1280, 720, 'zhafa_feet', mask_enabled=False, delay=0.5)
log('DSH| shot queued')
