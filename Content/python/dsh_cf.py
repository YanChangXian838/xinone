import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for a in sub.get_all_level_actors():
    if a.get_class().get_name() == 'SceneCapture2D':
        a.set_actor_location(unreal.Vector(5000.0, 5450.0, 3095.0), False, False)
        a.set_actor_rotation(unreal.Rotator(0.0, 0.0, -90.0), False)
        for cc in a.get_components_by_class(unreal.SceneCaptureComponent2D):
            cc.set_editor_property('fov_angle', 40.0)
            pps = cc.get_editor_property('post_process_settings')
            pps.set_editor_property('auto_exposure_method', unreal.AutoExposureMethod.AEM_MANUAL)
            pps.set_editor_property('auto_exposure_bias', 1.0)
            cc.set_editor_property('post_process_settings', pps)
            log('DSH| fov=%s bias=1' % cc.get_editor_property('fov_angle'))
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| saved')
