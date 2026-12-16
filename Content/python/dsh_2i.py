import unreal

log = unreal.log
P = '/Game/UI/WBP_SelectChar.WBP_SelectChar:WidgetTree.'


def setup(name, mat_path):
    img = unreal.load_object(None, P + name)
    if not img:
        log('DSH| missing %s' % name)
        return
    mat = unreal.load_asset(mat_path)
    brush = img.get_editor_property('brush')
    brush.set_editor_property('resource_object', mat)
    img.set_editor_property('brush', brush)
    slot = img.get_editor_property('slot')
    data = slot.get_editor_property('layout_data')
    data.set_editor_property('anchors', unreal.Anchors(minimum=unreal.Vector2D(0.10, 0.12), maximum=unreal.Vector2D(0.42, 0.80)))
    data.set_editor_property('offsets', unreal.Margin(0.0, 0.0, 0.0, 0.0))
    data.set_editor_property('alignment', unreal.Vector2D(0.0, 0.0))
    slot.set_editor_property('layout_data', data)
    img.set_editor_property('visibility', unreal.SlateVisibility.COLLAPSED)
    log('DSH| %s -> %s' % (name, img.get_editor_property('brush').get_editor_property('resource_object')))


setup('Image_5', '/Game/UI/MI_PreviewChar')
setup('PreviewFemale', '/Game/UI/MI_PreviewCharF')
wbp = unreal.load_asset('/Game/UI/WBP_SelectChar')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
unreal.EditorAssetLibrary.save_loaded_asset(wbp, False)
log('DSH| saved')
