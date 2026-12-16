import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
labels = [a.get_actor_label() for a in sub.get_all_level_actors()]
log('DSH| labels with preview: %s' % [l for l in labels if 'Preview' in l])

# 1) 清掉旧的展示演员和多余灯光
for a in list(sub.get_all_level_actors()):
    n = a.get_class().get_name()
    if n == 'SkeletalMeshActor':
        a.destroy(False)
        log('DSH| destroyed SkeletalMeshActor')
    if a.get_actor_label() == 'PreviewLight':
        a.destroy(False)
        log('DSH| destroyed PreviewLight')

# 2) 确保 BP_PreviewChar 在场上
if 'BP_PreviewChar' not in [x.get_actor_label() for x in sub.get_all_level_actors()]:
    cls = unreal.load_class(None, '/Game/DaoRu/BP_PreviewChar.BP_PreviewChar_C')
    actor = sub.spawn_actor_from_class(cls, unreal.Vector(5000.0, 5000.0, 3000.0), unreal.Rotator(0.0, 0.0, 90.0))
    actor.set_actor_label('BP_PreviewChar')
    log('DSH| spawned %s' % actor)
for a in sub.get_all_level_actors():
    if a.get_actor_label() == 'BP_PreviewChar':
        log('DSH| char mesh=%s anim=%s' % (a.get_editor_property('Mesh').get_editor_property('skeletal_mesh_asset'),
                                           a.get_editor_property('Mesh').get_editor_property('anim_class')))
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| saved')
