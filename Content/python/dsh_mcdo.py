import unreal

log = unreal.log
mesh = unreal.load_object(None, '/Game/DaoRu/BP_MalePlayer.Default__BP_MalePlayer_C:CharacterMesh0')
log('DSH| mesh=%s' % mesh)
anim = unreal.load_asset('/Game/DaoRu/NanWalking_Anim')
mesh.set_editor_property('skeletal_mesh_asset', unreal.load_asset('/Game/DaoRu/NanWalking'))
mesh.set_editor_property('animation_mode', unreal.AnimationMode.ANIMATION_SINGLE_NODE)
data = mesh.get_editor_property('animation_data')
data.set_editor_property('anim_to_play', anim)
data.set_editor_property('saved_play_rate', 1.0)
data.set_editor_property('saved_looping', True)
mesh.set_editor_property('animation_data', data)
d2 = mesh.get_editor_property('animation_data')
log('DSH| anim=%s rate=%s loop=%s mode=%s' % (d2.get_editor_property('anim_to_play'),
                                              d2.get_editor_property('saved_play_rate'),
                                              d2.get_editor_property('saved_looping'),
                                              mesh.get_editor_property('animation_mode')))
log('DSH| loc=%s scale=%s rot=%s' % (mesh.get_editor_property('relative_location'),
                                    mesh.get_editor_property('relative_scale3d'),
                                    mesh.get_editor_property('relative_rotation')))
bp = unreal.load_asset('/Game/DaoRu/BP_MalePlayer')
unreal.BlueprintEditorLibrary.compile_blueprint(bp)
unreal.EditorAssetLibrary.save_loaded_asset(bp, False)
log('DSH| saved')
