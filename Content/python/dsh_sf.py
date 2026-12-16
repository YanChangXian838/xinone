import unreal

female = unreal.load_object(None, '/Game/UI/WBP_SelectChar.WBP_SelectChar:WidgetTree.PreviewFemale')
male = unreal.load_object(None, '/Game/UI/WBP_SelectChar.WBP_SelectChar:WidgetTree.Image_5')
female.set_editor_property('visibility', unreal.SlateVisibility.VISIBLE)
male.set_editor_property('visibility', unreal.SlateVisibility.COLLAPSED)
wbp = unreal.load_asset('/Game/UI/WBP_SelectChar')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
unreal.EditorAssetLibrary.save_loaded_asset(wbp, False)
unreal.log('DSH| female image visible')
