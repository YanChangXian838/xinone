import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for a in sub.get_all_level_actors():
    if a.get_actor_label() == 'PreviewFemale':
        comp = None
        for c2 in a.get_components_by_class(unreal.SkeletalMeshComponent):
            comp = c2
        comp.set_editor_property('relative_location', unreal.Vector(5000.0, 6000.0, 3000.0))
        comp.set_editor_property('relative_rotation', unreal.Rotator(0.0, 0.0, 90.0))
        comp.set_editor_property('relative_scale3d', unreal.Vector(1.75, 1.75, 1.75))
        log('DSH| female mesh rel=%s world=%s' % (comp.get_editor_property('relative_location'), comp.get_component_location()))
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| saved')
