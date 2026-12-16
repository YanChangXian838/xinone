import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
nan = unreal.load_asset('/Game/DaoRu/NanWalking')
for a in sub.get_all_level_actors():
    if a.get_class().get_name() == 'SkeletalMeshActor':
        for comp in a.get_components_by_class(unreal.SkeletalMeshComponent):
            comp.set_editor_property('skeletal_mesh_asset', nan)
            comp.set_editor_property('anim_class', None)
            comp.set_editor_property('animation_mode', unreal.AnimationMode.ANIMATION_SINGLE_NODE)
            log('DSH| display mesh=%s mode=%s' % (comp.get_editor_property('skeletal_mesh_asset'),
                                                  comp.get_editor_property('animation_mode')))
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| saved')
