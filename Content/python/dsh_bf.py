import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for a in sub.get_all_level_actors():
    label = a.get_actor_label()
    if label == 'PreviewLight':
        lc = a.get_editor_property('point_light_component')
        lc.set_editor_property('intensity', 1200.0)
        lc.set_editor_property('attenuation_radius', 1200.0)
        a.set_actor_location(unreal.Vector(5000.0, 5180.0, 3300.0), False, False)
        log('DSH| light fixed')
    if label == 'PreviewBackdrop':
        a.set_actor_location(unreal.Vector(5000.0, 4860.0, 3100.0), False, False)
        a.set_actor_scale3d(unreal.Vector(10.0, 10.0, 10.0))
        log('DSH| backdrop fixed loc=%s' % a.get_actor_location())
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| level saved')
