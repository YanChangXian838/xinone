import unreal
log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for a in sub.get_all_level_actors():
    if a.get_class().get_name() == "SceneCapture2D":
        for cc in a.get_components_by_class(unreal.SceneCaptureComponent2D):
            log("DSH| %s fov=%s" % (a.get_actor_label(), cc.get_editor_property("fov_angle")))
