import unreal

log = unreal.log
cands = [
    '/Game/DaoRu/BP_PreviewChar.Default__BP_PreviewChar_C:CharacterMesh0',
    '/Game/DaoRu/BP_PreviewChar.Default__BP_PreviewChar_C.CharacterMesh0',
]
mesh = None
for c in cands:
    try:
        mesh = unreal.load_object(None, c)
    except Exception as e:
        mesh = None
    log('DSH| try %s -> %s' % (c, mesh))
    if mesh:
        break

if mesh:
    mesh.set_editor_property('skeletal_mesh_asset', unreal.load_asset('/Game/DaoRu/model/8knan'))
    mesh.set_editor_property('anim_class', unreal.load_class(None, '/Game/DaoRu/Male/ABP_Unarmed.ABP_Unarmed_C'))
    mesh.set_editor_property('animation_mode', unreal.AnimationMode.ANIMATION_BLUEPRINT)
    mesh.set_editor_property('relative_location', unreal.Vector(0.0, 0.0, -2.5))
    mesh.set_editor_property('relative_scale3d', unreal.Vector(1.75, 1.75, 1.75))
    mesh.set_editor_property('relative_rotation', unreal.Rotator(0.0, 0.0, 270.0))
    log('DSH| mesh set: %s anim=%s loc=%s' % (mesh.get_editor_property('skeletal_mesh_asset'),
                                              mesh.get_editor_property('anim_class'),
                                              mesh.get_editor_property('relative_location')))
    bp = unreal.load_asset('/Game/DaoRu/BP_PreviewChar')
    unreal.BlueprintEditorLibrary.compile_blueprint(bp)
    unreal.EditorAssetLibrary.save_loaded_asset(bp, False)
    log('DSH| saved')

# 刷新关卡里已生成的实例
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for a in sub.get_all_level_actors():
    if a.get_class().get_name().startswith('BP_PreviewChar'):
        for comp in a.get_components_by_class(unreal.SkeletalMeshComponent):
            comp.set_editor_property('skeletal_mesh_asset', unreal.load_asset('/Game/DaoRu/model/8knan'))
            comp.set_editor_property('anim_class', unreal.load_class(None, '/Game/DaoRu/Male/ABP_Unarmed.ABP_Unarmed_C'))
            comp.set_editor_property('animation_mode', unreal.AnimationMode.ANIMATION_BLUEPRINT)
            comp.set_editor_property('relative_location', unreal.Vector(0.0, 0.0, -2.5))
            comp.set_editor_property('relative_scale3d', unreal.Vector(1.75, 1.75, 1.75))
            comp.set_editor_property('relative_rotation', unreal.Rotator(0.0, 0.0, 270.0))
            log('DSH| instance updated')
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| done')
