import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
target = None
for act in sub.get_all_level_actors():
    if act.get_actor_label() == 'BP_CharPreview_Male':
        target = act
        break
log('DSH| actor=%s' % target)
if target:
    for comp in target.get_components_by_class(unreal.SkeletalMeshComponent):
        log('DSH| before mesh=%s anim=%s rel=%s scale=%s' % (comp.get_editor_property('skeletal_mesh_asset'),
                                                             comp.get_editor_property('anim_class'),
                                                             comp.get_editor_property('relative_location'),
                                                             comp.get_editor_property('relative_scale3d')))
        comp.set_editor_property('skeletal_mesh_asset', unreal.load_asset('/Game/DaoRu/nan/nanIdle'))
        comp.set_editor_property('animation_mode', unreal.AnimationMode.ANIMATION_BLUEPRINT)
        comp.set_editor_property('anim_class', unreal.load_class(None, '/Game/DaoRu/Nan/ABP_Unarmed.ABP_Unarmed_C'))
        log('DSH| after mesh=%s anim=%s' % (comp.get_editor_property('skeletal_mesh_asset'),
                                            comp.get_editor_property('anim_class')))
    les = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
    les.save_current_level()
    log('DSH| level saved')
