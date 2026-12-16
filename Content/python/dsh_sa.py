import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
male_actor = None
for a in sub.get_all_level_actors():
    if a.get_class().get_name() == 'SkeletalMeshActor':
        male_actor = a
comp = None
for c2 in male_actor.get_components_by_class(unreal.SkeletalMeshComponent):
    comp = c2
    log('DSH| comp=%s mesh=%s anim=%s mode=%s' % (c2.get_name(),
                                                  c2.get_editor_property('skeletal_mesh_asset'),
                                                  c2.get_editor_property('anim_class'),
                                                  c2.get_editor_property('animation_mode')))
comp.set_editor_property('skeletal_mesh_asset', unreal.load_asset('/Game/DaoRu/model/8knan'))
comp.set_editor_property('anim_class', unreal.load_class(None, '/Game/DaoRu/Male/ABP_Unarmed.ABP_Unarmed_C'))
comp.set_editor_property('animation_mode', unreal.AnimationMode.ANIMATION_BLUEPRINT)
log('DSH| after mesh=%s anim=%s mode=%s' % (comp.get_editor_property('skeletal_mesh_asset'),
                                            comp.get_editor_property('anim_class'),
                                            comp.get_editor_property('animation_mode')))
