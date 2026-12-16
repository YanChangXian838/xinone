import unreal

log = unreal.log
rt = unreal.load_asset('/Game/UI/RT_CharPreviewF')
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for a in sub.get_all_level_actors():
    label = a.get_actor_label()
    if label == 'PreviewCaptureF':
        for cc in a.get_components_by_class(unreal.SceneCaptureComponent2D):
            cc.set_editor_property('texture_target', rt)
            cc.set_editor_property('fov_angle', 40.0)
            cc.set_editor_property('capture_source', unreal.SceneCaptureSource.SCS_FINAL_COLOR_LDR)
            pps = cc.get_editor_property('post_process_settings')
            pps.set_editor_property('auto_exposure_method', unreal.AutoExposureMethod.AEM_MANUAL)
            pps.set_editor_property('auto_exposure_bias', 1.0)
            cc.set_editor_property('post_process_settings', pps)
            log('DSH| capture configured rt=%s' % cc.get_editor_property('texture_target'))
    if label == 'PreviewFemale':
        for comp in a.get_components_by_class(unreal.SkeletalMeshComponent):
            comp.set_editor_property('relative_location', unreal.Vector(5000.0, 6000.0, 3000.0))
            comp.set_editor_property('relative_rotation', unreal.Rotator(0.0, 0.0, 90.0))
            comp.set_editor_property('relative_scale3d', unreal.Vector(1.75, 1.75, 1.75))
            log('DSH| female rel=%s' % comp.get_editor_property('relative_location'))
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| saved')
