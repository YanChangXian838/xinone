import unreal

P = '/Game/UI/WBP_CharPreview.WBP_CharPreview:WidgetTree.'
root = unreal.load_object(None, P + 'RootCanvas')
img = unreal.load_object(None, P + 'PreviewImg')
root.set_editor_property('visibility', unreal.SlateVisibility.SELF_HIT_TEST_INVISIBLE)
img.set_editor_property('visibility', unreal.SlateVisibility.HIT_TEST_INVISIBLE)
wbp = unreal.load_asset('/Game/UI/WBP_CharPreview')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
unreal.EditorAssetLibrary.save_loaded_asset(wbp, False)
unreal.log('DSH| click-through set: root=%s img=%s' % (root.get_editor_property('visibility'), img.get_editor_property('visibility')))
