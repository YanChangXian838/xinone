import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
pawn = unreal.GameplayStatics.get_player_pawn(w, 0)
log('DSH| pawn=%s loc=%s' % (pawn, pawn.get_actor_location()))
comp = None
for c2 in pawn.get_components_by_class(unreal.SkeletalMeshComponent):
    comp = c2
log('DSH| mesh=%s' % comp.get_editor_property('skeletal_mesh_asset'))
ai = comp.get_anim_instance()
log('DSH| animinst=%s' % ai)
if ai:
    for i in range(0, 3):
        try:
            log('DSH| state[%d]=%s' % (i, ai.get_current_state_name(i)))
        except Exception as e:
            log('DSH| state[%d] err %s' % (i, str(e)[:60]))
try:
    b = comp.bounds
    log('DSH| bounds origin=%s extent=%s' % (b.origin, b.box_extent))
except Exception as e:
    log('DSH| bounds err %s' % str(e)[:80])
log('DSH| mesh world loc=%s' % comp.get_component_location())
log('DSH| mesh rel scale=%s rel loc=%s' % (comp.get_editor_property('relative_scale3d'), comp.get_editor_property('relative_location')))
