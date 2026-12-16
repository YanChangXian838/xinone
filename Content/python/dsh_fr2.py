import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for a in sub.get_all_level_actors():
    if a.get_actor_label() == 'PreviewFemale':
        for comp in a.get_components_by_class(unreal.SkeletalMeshComponent):
            comp.set_editor_property('relative_rotation', unreal.Rotator(0.0, 0.0, 180.0))
            log('DSH| female yaw=180')
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| saved')
