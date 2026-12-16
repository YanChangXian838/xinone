import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for label in ['BP_CharPreview_Male', 'PreviewFemale']:
    for act in sub.get_all_level_actors():
        if act.get_actor_label() != label:
            continue
        log('DSH| %s actor world=%s' % (label, act.get_actor_location()))
        for comp in act.get_components_by_class(unreal.SkeletalMeshComponent):
            log('DSH|   mesh world=%s' % comp.get_world_location())
            log('DSH|   mesh is root=%s' % (act.root_component == comp))
