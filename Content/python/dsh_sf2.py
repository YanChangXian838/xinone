import unreal

img = unreal.load_object(None, '/Game/UI/WBP_SelectChar.WBP_SelectChar:WidgetTree.PreviewFemale')
img.set_editor_property('visibility', unreal.SlateVisibility.COLLAPSED)
wbp = unreal.load_asset('/Game/UI/WBP_SelectChar')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
unreal.EditorAssetLibrary.save_loaded_asset(wbp, False)
unreal.log('DSH| female image collapsed again')
