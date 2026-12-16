import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for a in sub.get_all_level_actors():
    label = a.get_actor_label()
    if label == 'PreviewBackdrop':
        a.set_actor_rotation(unreal.Rotator(90.0, 0.0, 0.0), False)
        log('DSH| backdrop rot=%s' % a.get_actor_rotation())
    if label == 'PreviewLight':
        lc = a.get_editor_property('point_light_component')
        lc.set_editor_property('intensity', 400.0)
        lc.set_editor_property('attenuation_radius', 2000.0)
        a.set_actor_location(unreal.Vector(5000.0, 5200.0, 3350.0), False, False)
        log('DSH| light toned down')
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| saved')
