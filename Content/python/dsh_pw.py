import unreal

log = unreal.log
P = '/Game/UI/WBP_CharPreview.WBP_CharPreview:WidgetTree.'
img = unreal.load_object(None, P + 'PreviewImg')
rt = unreal.load_asset('/Game/UI/RT_CharPreview')
brush = img.get_editor_property('brush')
brush.set_editor_property('resource_object', rt)
img.set_editor_property('brush', brush)
slot = img.get_editor_property('slot')
data = slot.get_editor_property('layout_data')
data.set_editor_property('anchors', unreal.Anchors(minimum=unreal.Vector2D(0.10, 0.12), maximum=unreal.Vector2D(0.42, 0.80)))
data.set_editor_property('offsets', unreal.Margin(0.0, 0.0, 0.0, 0.0))
data.set_editor_property('alignment', unreal.Vector2D(0.0, 0.0))
slot.set_editor_property('layout_data', data)
log('DSH| brush=%s' % img.get_editor_property('brush').get_editor_property('resource_object'))
wbp = unreal.load_asset('/Game/UI/WBP_CharPreview')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
unreal.EditorAssetLibrary.save_loaded_asset(wbp, False)
log('DSH| saved')
