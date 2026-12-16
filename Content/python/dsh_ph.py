import unreal

log = unreal.log
P = '/Game/UI/WBP_CharPreview.WBP_CharPreview:WidgetTree.'
root = unreal.load_object(None, P + 'RootCanvas')
img = unreal.load_object(None, P + 'PreviewImg')
root.set_editor_property('visibility', unreal.SlateVisibility.SELF_HIT_TEST_INVISIBLE)
img.set_editor_property('visibility', unreal.SlateVisibility.HIT_TEST_INVISIBLE)
log('DSH| root=%s img=%s' % (root.get_editor_property('visibility'), img.get_editor_property('visibility')))
wbp = unreal.load_asset('/Game/UI/WBP_CharPreview')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
unreal.EditorAssetLibrary.save_loaded_asset(wbp, False)
log('DSH| saved')
