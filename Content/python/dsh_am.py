import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for a in sub.get_all_level_actors():
    if a.get_class().get_name() == 'SkeletalMeshActor':
        a.set_actor_location(unreal.Vector(5000.0, 5000.0, 3000.0), False, False)
        log('DSH| actor now=%s' % a.get_actor_location())
        for comp in a.get_components_by_class(unreal.SkeletalMeshComponent):
            log('DSH| mesh rel loc=%s scale=%s' % (comp.get_editor_property('relative_location'),
                                                   comp.get_editor_property('relative_scale3d')))
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| saved')
