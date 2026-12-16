import unreal

P = '/Game/UI/WBP_CharPreview.WBP_CharPreview:WidgetTree.'
root = unreal.load_object(None, P + 'RootCanvas')
img = unreal.load_object(None, P + 'PreviewImg')
root.set_editor_property('visibility', unreal.SlateVisibility.VISIBLE)
img.set_editor_property('visibility', unreal.SlateVisibility.VISIBLE)
wbp = unreal.load_asset('/Game/UI/WBP_CharPreview')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
unreal.EditorAssetLibrary.save_loaded_asset(wbp, False)
unreal.log('DSH| visibility restored to visible')
