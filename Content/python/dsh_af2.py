import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for a in sub.get_all_level_actors():
    if a.get_class().get_name() == 'SkeletalMeshActor':
        comp = None
        for c2 in a.get_components_by_class(unreal.SkeletalMeshComponent):
            comp = c2
        comp.set_editor_property('relative_location', unreal.Vector(0.0, 0.0, 87.5))
        a.set_actor_location(unreal.Vector(5000.0, 5000.0, 3000.0), False, False)
        log('DSH| actor=%s meshRel=%s meshWorld=%s' % (a.get_actor_location(),
                                                       comp.get_editor_property('relative_location'),
                                                       comp.get_component_location()))
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| saved')
