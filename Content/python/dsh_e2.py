import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
cap = None
for a in sub.get_all_level_actors():
    if a.get_class().get_name() == 'SceneCapture2D':
        cap = a
for cc in cap.get_components_by_class(unreal.SceneCaptureComponent2D):
    pps = cc.get_editor_property('post_process_settings')
    for bias in [6.0]:
        pps.set_editor_property('auto_exposure_method', unreal.AutoExposureMethod.AEM_MANUAL)
        pps.set_editor_property('auto_exposure_bias', bias)
        cc.set_editor_property('post_process_settings', pps)
        log('DSH| bias=%s' % bias)
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
