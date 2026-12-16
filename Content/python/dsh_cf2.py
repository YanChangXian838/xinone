import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for a in sub.get_all_level_actors():
    if a.get_class().get_name() == 'SkeletalMeshActor':
        a.set_actor_location(unreal.Vector(5000.0, 5000.0, 3000.0), False, False)
        comp = None
        for c2 in a.get_components_by_class(unreal.SkeletalMeshComponent):
            comp = c2
        comp.set_editor_property('relative_location', unreal.Vector(0.0, 0.0, 87.5))
        comp.set_editor_property('relative_scale3d', unreal.Vector(1.75, 1.75, 1.75))
        log('DSH| actor z=3000, mesh offset 87.5 scale 1.75')
    if a.get_class().get_name() == 'SceneCapture2D':
        for cc in a.get_components_by_class(unreal.SceneCaptureComponent2D):
            pps = cc.get_editor_property('post_process_settings')
            pps.set_editor_property('auto_exposure_method', unreal.AutoExposureMethod.AEM_MANUAL)
            pps.set_editor_property('auto_exposure_bias', 2.0)
            cc.set_editor_property('post_process_settings', pps)
            cc.set_editor_property('fov_angle', 36.0)
            log('DSH| exposure bias=2 fov=36')
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| saved')
