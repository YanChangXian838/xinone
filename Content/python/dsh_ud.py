import unreal

log = unreal.log
m = unreal.load_asset('/Game/UI/M_PreviewKey2')
log('DSH| domain before=%s' % m.get_editor_property('material_domain'))
try:
    m.set_editor_property('material_domain', unreal.MaterialDomain.MD_UI)
    log('DSH| domain -> %s' % m.get_editor_property('material_domain'))
except Exception as e:
    log('DSH| domain err %s' % str(e)[:150])
try:
    m.set_editor_property('blend_mode', unreal.BlendMode.BLEND_TRANSLUCENT)
except Exception as e:
    log('DSH| blend err %s' % str(e)[:100])
unreal.MaterialEditingLibrary.recompile_material(m)
unreal.EditorAssetLibrary.save_loaded_asset(m, False)

mi = unreal.load_asset('/Game/UI/MI_PreviewChar2')
log('DSH| mi tex=%s' % unreal.MaterialEditingLibrary.get_material_instance_texture_parameter_value(mi, 'PreviewTex'))
img = unreal.load_object(None, '/Game/UI/WBP_CharPreview.WBP_CharPreview:WidgetTree.PreviewImg')
brush = img.get_editor_property('brush')
brush.set_editor_property('resource_object', mi)
img.set_editor_property('brush', brush)
wbp = unreal.load_asset('/Game/UI/WBP_CharPreview')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
unreal.EditorAssetLibrary.save_loaded_asset(wbp, False)
log('DSH| brush=%s' % img.get_editor_property('brush').get_editor_property('resource_object'))
