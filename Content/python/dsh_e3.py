import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
actors = {a.get_actor_label(): a for a in sub.get_all_level_actors()}
for cap_label, sy in [('BP_CharPreview_Capture', 5000.0), ('PreviewCaptureF', 6000.0)]:
    cap = actors.get(cap_label)
    if cap:
        for cc in cap.get_components_by_class(unreal.SceneCaptureComponent2D):
            pps = cc.get_editor_property('post_process_settings')
            pps.set_editor_property('auto_exposure_method', unreal.AutoExposureMethod.AEM_MANUAL)
            pps.set_editor_property('auto_exposure_bias', -0.5)
            cc.set_editor_property('post_process_settings', pps)
        log('DSH| %s exposure -0.5' % cap_label)
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| saved')
