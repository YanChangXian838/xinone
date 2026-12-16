import unreal

log = unreal.log
P = '/Game/UI/WBP_SelectChar.WBP_SelectChar:WidgetTree.'
root = unreal.load_object(None, P + 'RootCanvas')
img = None
for name in ['PreviewChar', 'Image_0']:
    try:
        img = unreal.load_object(None, P + name)
    except Exception:
        img = None
    if img:
        log('DSH| using %s' % name)
        break

rt = unreal.load_asset('/Game/UI/RT_CharPreview')
brush = img.get_editor_property('brush')
brush.set_editor_property('resource_object', rt)
img.set_editor_property('brush', brush)
log('DSH| brush tex=%s' % img.get_editor_property('brush').get_editor_property('resource_object'))

slot = img.get_editor_property('slot')
data = slot.get_editor_property('layout_data')
data.set_editor_property('anchors', unreal.Anchors(minimum=unreal.Vector2D(0.10, 0.12), maximum=unreal.Vector2D(0.42, 0.80)))
data.set_editor_property('offsets', unreal.Margin(0.0, 0.0, 0.0, 0.0))
data.set_editor_property('alignment', unreal.Vector2D(0.0, 0.0))
slot.set_editor_property('layout_data', data)
img.set_editor_property('visibility', unreal.SlateVisibility.COLLAPSED)
log('DSH| layout+visibility=%s' % img.get_editor_property('visibility'))

wbp = unreal.load_asset('/Game/UI/WBP_SelectChar')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
log('DSH| saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(wbp, False))
