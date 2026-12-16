import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for a in sub.get_all_level_actors():
    if a.get_class().get_name() == 'SceneCapture2D':
        a.set_actor_location(unreal.Vector(5000.0, 5300.0, 3090.0), False, False)
        a.set_actor_rotation(unreal.Rotator(0.0, -2.0, -90.0), False)
        for cc in a.get_components_by_class(unreal.SceneCaptureComponent2D):
            cc.set_editor_property('fov_angle', 42.0)
        log('DSH| capture moved y=5300 fov=42')
    if a.get_class().get_name() == 'SkeletalMeshActor':
        log('DSH| actor loc=%s' % a.get_actor_location())
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| saved')
