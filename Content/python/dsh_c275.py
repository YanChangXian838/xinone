import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
actors = {a.get_actor_label(): a for a in sub.get_all_level_actors()}
for cap_label, sy in [('BP_CharPreview_Capture', 5000.0), ('PreviewCaptureF', 6000.0)]:
    cap = actors.get(cap_label)
    if cap:
        cap.set_actor_location(unreal.Vector(5000.0, sy + 275.0, 3088.0), False, False)
        for cc in cap.get_components_by_class(unreal.SceneCaptureComponent2D):
            cc.set_editor_property('fov_angle', 34.0)
        log('DSH| %s distance 275' % cap_label)
for light_label, sy in [('PreviewLightM', 5000.0), ('PreviewLightF', 6000.0)]:
    light = actors.get(light_label)
    if light:
        for lc in light.get_components_by_class(unreal.LightComponent):
            lc.set_editor_property('intensity', 70.0)
        log('DSH| %s intensity 70' % light_label)
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| saved')
