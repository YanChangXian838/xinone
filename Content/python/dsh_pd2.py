import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for act in sub.get_all_level_actors():
    label = act.get_actor_label()
    if label in ('PreviewFemale', 'BP_CharPreview_Male', 'PreviewCaptureF', 'BP_CharPreview_Capture',
                 'PreviewBackdrop', 'PreviewBackdropF'):
        loc = act.get_actor_location()
        rot = act.get_actor_rotation()
        log('DSH| %s actor loc=(%.0f,%.0f,%.0f) rot=(%.0f,%.0f,%.0f)' % (label, loc.x, loc.y, loc.z, rot.pitch, rot.yaw, rot.roll))
        for comp in act.get_components_by_class(unreal.SkeletalMeshComponent):
            rl = comp.get_editor_property('relative_location')
            rr = comp.get_editor_property('relative_rotation')
            rs = comp.get_editor_property('relative_scale3d')
            log('DSH|    mesh rel=(%.0f,%.0f,%.0f) rot=(%.0f,%.0f,%.0f) scale=%.2f' % (rl.x, rl.y, rl.z, rr.pitch, rr.yaw, rr.roll, rs.x))
        for comp in act.get_components_by_class(unreal.CameraComponent):
            rl = comp.get_editor_property('relative_location')
            rr = comp.get_editor_property('relative_rotation')
            log('DSH|    cam rel=(%.0f,%.0f,%.0f) rot=(%.0f,%.0f,%.0f) fov=%.0f' % (rl.x, rl.y, rl.z, rr.pitch, rr.yaw, rr.roll, comp.get_editor_property('field_of_view')))
