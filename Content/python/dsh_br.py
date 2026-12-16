import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
r = unreal.Rotator(0.0, 0.0, 90.0)
log('DSH| test rotator pitch=%.0f yaw=%.0f roll=%.0f' % (r.pitch, r.yaw, r.roll))
for act in sub.get_all_level_actors():
    label = act.get_actor_label()
    if label in ('PreviewBackdrop', 'PreviewBackdropF'):
        rr = act.get_actor_rotation()
        log('DSH| %s rot pitch=%.0f yaw=%.0f roll=%.0f loc=%s' % (label, rr.pitch, rr.yaw, rr.roll, act.get_actor_location()))
        for comp in act.get_components_by_class(unreal.StaticMeshComponent):
            log('DSH|    mesh=%s scale=%s' % (comp.get_editor_property('static_mesh'), comp.get_editor_property('relative_scale3d')))
