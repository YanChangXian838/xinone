import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for label in ['BP_CharPreview_Capture', 'PreviewCaptureF']:
    for act in sub.get_all_level_actors():
        if act.get_actor_label() != label:
            continue
        log('DSH| %s = %s' % (label, act))
        for comp in act.get_components_by_class(unreal.SceneCaptureComponent2D):
            log('DSH|   tex=%s' % comp.get_editor_property('texture_target'))
            log('DSH|   capture_every_frame=%s fov=%.1f' % (comp.get_editor_property('capture_every_frame'), comp.get_editor_property('fov_angle')))
            log('DSH|   show_only_actors=%s' % comp.get_editor_property('show_only_actors'))
