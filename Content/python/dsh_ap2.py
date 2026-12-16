import unreal

log = unreal.log
P = '/Game/UI/WBP_SelectChar.WBP_SelectChar:'
root = unreal.load_object(None, P + 'WidgetTree.RootCanvas')
tree = unreal.load_object(None, P + 'WidgetTree')
log('DSH| tree=%s root=%s' % (tree, root))
try:
    img = unreal.new_object(unreal.Image, tree)
    img.set_editor_property('visibility', unreal.SlateVisibility.COLLAPSED)
    root.add_child(img)
    log('DSH| created %s' % img.get_name())
except Exception as e:
    log('DSH| err %s' % str(e)[:200])

rt = unreal.load_asset('/Game/UI/RT_CharPreview')
try:
    brush = img.get_editor_property('brush')
    brush.set_editor_property('resource_object', rt)
    img.set_editor_property('brush', brush)
    slot = img.get_editor_property('slot')
    data = slot.get_editor_property('layout_data')
    data.set_editor_property('anchors', unreal.Anchors(minimum=unreal.Vector2D(0.10, 0.12), maximum=unreal.Vector2D(0.42, 0.80)))
    data.set_editor_property('offsets', unreal.Margin(0.0, 0.0, 0.0, 0.0))
    data.set_editor_property('alignment', unreal.Vector2D(0.0, 0.0))
    slot.set_editor_property('layout_data', data)
    log('DSH| brush+layout ok')
except Exception as e:
    log('DSH| prop err %s' % str(e)[:200])

wbp = unreal.load_asset('/Game/UI/WBP_SelectChar')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
log('DSH| saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(wbp, False))
