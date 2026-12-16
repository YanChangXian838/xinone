import unreal

log = unreal.log
src = '/Game/DaoRu/BP_Player'
nan_path = '/Game/DaoRu/BP_Player_Nan'
if not unreal.EditorAssetLibrary.does_asset_exist(nan_path):
    ok = unreal.EditorAssetLibrary.duplicate_asset(src, nan_path)
    log('DSH| duplicated -> %s' % ok)
else:
    log('DSH| nan bp exists')

# BP_Player 恢复成女角色
mesh = unreal.load_object(None, '/Game/DaoRu/BP_Player.Default__BP_Player_C:CharacterMesh0')
mesh.set_editor_property('skeletal_mesh_asset', unreal.load_asset('/Game/DaoRu/model/8k\u3002\u77ed\u53d1mixamo_'))
mesh.set_editor_property('anim_class', unreal.load_class(None, '/Game/DaoRu/Final4/ABP_Unarmed.ABP_Unarmed_C'))
mesh.set_editor_property('animation_mode', unreal.AnimationMode.ANIMATION_BLUEPRINT)
log('DSH| female mesh=%s anim=%s' % (mesh.get_editor_property('skeletal_mesh_asset'), mesh.get_editor_property('anim_class')))

nanmesh = unreal.load_object(None, '/Game/DaoRu/BP_Player_Nan.Default__BP_Player_Nan_C:CharacterMesh0')
log('DSH| nan bp mesh=%s anim=%s' % (nanmesh.get_editor_property('skeletal_mesh_asset'), nanmesh.get_editor_property('anim_class')))
for p in [src, nan_path]:
    bp = unreal.load_asset(p)
    unreal.BlueprintEditorLibrary.compile_blueprint(bp)
    unreal.EditorAssetLibrary.save_loaded_asset(bp, False)
log('DSH| done')
