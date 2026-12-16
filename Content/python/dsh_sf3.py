import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
actors = {a.get_actor_label(): a for a in sub.get_all_level_actors()}

for label in ['BP_CharPreview_Male', 'PreviewFemale']:
    a = actors.get(label)
    if a:
        log('DSH| %s actor scale=%s' % (label, a.get_actor_scale3d()))
        a.set_actor_scale3d(unreal.Vector(1.0, 1.0, 1.0))
        log('DSH| %s scale reset to 1' % label)

for light_label, sy in [('PreviewLightM', 5000.0), ('PreviewLightF', 6000.0)]:
    light = actors.get(light_label)
    if light:
        light.set_actor_location(unreal.Vector(5000.0, sy + 280.0, 3160.0), False, False)
        for lc in light.get_components_by_class(unreal.LightComponent):
            lc.set_editor_property('intensity', 130.0)
            lc.set_editor_property('attenuation_radius', 1200.0)
        log('DSH| %s softened' % light_label)
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| saved')
