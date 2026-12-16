import unreal

log = unreal.log
src = '/Game/DaoRu/BP_Player'
dst = '/Game/DaoRu/BP_MalePlayer'
if not unreal.EditorAssetLibrary.does_asset_exist(dst):
    ok = unreal.EditorAssetLibrary.duplicate_asset(src, dst)
    log('DSH| duplicated=%s' % ok)
else:
    log('DSH| exists')

mesh = unreal.load_object(None, dst + '.Default__BP_MalePlayer_C:CharacterMesh0')
log('DSH| mesh=%s' % mesh)
if mesh:
    mesh.set_editor_property('skeletal_mesh_asset', unreal.load_asset('/Game/DaoRu/NanWalking'))
    mesh.set_editor_property('anim_class', None)
    mesh.set_editor_property('animation_mode', unreal.AnimationMode.ANIMATION_SINGLE_NODE)
    data = mesh.get_editor_property('animation_data')
    node = data.get_editor_property('anim_to_play')
    node.set_editor_property('anim_sequence', unreal.load_asset('/Game/DaoRu/NanWalking_Anim'))
    node.set_editor_property('play_rate', 1.0)
    data.set_editor_property('anim_to_play', node)
    mesh.set_editor_property('animation_data', data)
    log('DSH| anim seq=%s' % mesh.get_editor_property('animation_data').get_editor_property('anim_to_play').get_editor_property('anim_sequence'))
    log('DSH| rel loc=%s scale=%s rot=%s' % (mesh.get_editor_property('relative_location'),
                                             mesh.get_editor_property('relative_scale3d'),
                                             mesh.get_editor_property('relative_rotation')))
bp = unreal.load_asset(dst)
unreal.BlueprintEditorLibrary.compile_blueprint(bp)
unreal.EditorAssetLibrary.save_loaded_asset(bp, False)
log('DSH| saved')
