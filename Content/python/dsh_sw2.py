import unreal

log = unreal.log
mesh = unreal.load_object(None, '/Game/DaoRu/BP_Player.Default__BP_Player_C:CharacterMesh0')
log('DSH| mode before=%s' % mesh.get_editor_property('animation_mode'))
mesh.set_editor_property('animation_mode', unreal.AnimationMode.ANIMATION_SINGLE_NODE)
data = mesh.get_editor_property('animation_data')
data.set_editor_property('anim_to_play', unreal.load_asset('/Game/DaoRu/zhafanv/zhafawalkingandlde_Anim'))
data.set_editor_property('saved_play_rate', 1.0)
data.set_editor_property('saved_looping', True)
mesh.set_editor_property('animation_data', data)
d2 = mesh.get_editor_property('animation_data')
log('DSH| anim=%s' % d2.get_editor_property('anim_to_play'))
bp = unreal.load_asset('/Game/DaoRu/BP_Player')
unreal.BlueprintEditorLibrary.compile_blueprint(bp)
unreal.EditorAssetLibrary.save_loaded_asset(bp, False)
log('DSH| done')
