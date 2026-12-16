import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for a in sub.get_all_level_actors():
    if a.get_class().get_name() == 'SkeletalMeshActor':
        loc = a.get_actor_location()
        log('DSH| skeletal actor label=%s loc=(%.0f,%.0f,%.0f)' % (a.get_actor_label(), loc.x, loc.y, loc.z))
        for comp in a.get_components_by_class(unreal.SkeletalMeshComponent):
            log('DSH|    mesh=%s scale=%s rel=%s' % (comp.get_editor_property('skeletal_mesh_asset'),
                                                     comp.get_editor_property('relative_scale3d'),
                                                     comp.get_editor_property('relative_location')))
