import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
actors = {a.get_actor_label(): a for a in sub.get_all_level_actors()}

for label in ['BP_CharPreview_Male', 'PreviewFemale']:
    a = actors.get(label)
    if a:
        a.set_actor_scale3d(unreal.Vector(1.0, 1.0, 1.0))
        for comp in a.get_components_by_class(unreal.SkeletalMeshComponent):
            comp.set_editor_property('relative_scale3d', unreal.Vector(1.75, 1.75, 1.75))
        log('DSH| %s root=1 mesh=1.75' % label)

for cap_label, sy in [('BP_CharPreview_Capture', 5000.0), ('PreviewCaptureF', 6000.0)]:
    cap = actors.get(cap_label)
    if cap:
        cap.set_actor_location(unreal.Vector(5000.0, sy + 265.0, 3090.0), False, False)
        cap.set_actor_rotation(unreal.Rotator(0.0, -2.0, -90.0), False)
        for cc in cap.get_components_by_class(unreal.SceneCaptureComponent2D):
            cc.set_editor_property('fov_angle', 34.0)
        log('DSH| %s distance 265' % cap_label)

for light_label, sy in [('PreviewLightM', 5000.0), ('PreviewLightF', 6000.0)]:
    light = actors.get(light_label)
    if light:
        light.set_actor_location(unreal.Vector(5000.0, sy + 250.0, 3150.0), False, False)
        for lc in light.get_components_by_class(unreal.LightComponent):
            lc.set_editor_property('intensity', 120.0)
            lc.set_editor_property('attenuation_radius', 1200.0)
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| saved')
