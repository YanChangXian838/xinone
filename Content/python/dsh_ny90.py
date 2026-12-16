import unreal

log = unreal.log
mesh = unreal.load_object(None, '/Game/DaoRu/BP_Player.Default__BP_Player_C:CharacterMesh0')
mesh.set_editor_property('relative_rotation', unreal.Rotator(0.0, 0.0, 90.0))
log('DSH| yaw=90')
bp = unreal.load_asset('/Game/DaoRu/BP_Player')
unreal.BlueprintEditorLibrary.compile_blueprint(bp)
unreal.EditorAssetLibrary.save_loaded_asset(bp, False)

mi = unreal.load_asset('/Game/DaoRu/nan/nan_mat')
try:
    unreal.MaterialEditingLibrary.update_material_instance(mi)
    log('DSH| mi updated')
except Exception as e:
    log('DSH| mi err %s' % str(e)[:100])
for p in mi.get_editor_property('texture_parameter_values'):
    log('DSH| tex %s = %s' % (p.get_editor_property('parameter_info').get_editor_property('name'),
                              p.get_editor_property('parameter_value')))
unreal.EditorAssetLibrary.save_loaded_asset(mi, False)
