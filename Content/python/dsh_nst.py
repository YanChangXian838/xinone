import unreal

log = unreal.log
mesh = unreal.load_object(None, '/Game/DaoRu/BP_Player.Default__BP_Player_C:CharacterMesh0')
log('DSH| mesh=%s' % mesh.get_editor_property('skeletal_mesh_asset'))
log('DSH| anim=%s mode=%s' % (mesh.get_editor_property('anim_class'), mesh.get_editor_property('animation_mode')))
log('DSH| rel loc=%s rot=%s scale=%s' % (mesh.get_editor_property('relative_location'),
                                         mesh.get_editor_property('relative_rotation'),
                                         mesh.get_editor_property('relative_scale3d')))
if mesh.get_editor_property('animation_mode').name != 'ANIMATION_BLUEPRINT':
    mesh.set_editor_property('animation_mode', unreal.AnimationMode.ANIMATION_BLUEPRINT)
    mesh.set_editor_property('anim_class', unreal.load_class(None, '/Game/DaoRu/Nan/ABP_Unarmed.ABP_Unarmed_C'))
    bp = unreal.load_asset('/Game/DaoRu/BP_Player')
    unreal.BlueprintEditorLibrary.compile_blueprint(bp)
    unreal.EditorAssetLibrary.save_loaded_asset(bp, False)
    log('DSH| mode restored to anim blueprint')
abp = unreal.load_asset('/Game/DaoRu/Nan/ABP_Unarmed')
log('DSH| abp skeleton=%s' % abp.get_editor_property('target_skeleton'))
bs = unreal.load_asset('/Game/DaoRu/Nan/BS_Idle_Walk_Run')
for s in bs.get_editor_property('sample_data')[:4]:
    v = s.get_editor_property('sample_value')
    log('DSH| bs (%.0f,%.0f) -> %s' % (v.x, v.y, s.get_editor_property('animation').get_name()))
