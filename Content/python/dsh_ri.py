import unreal

log = unreal.log
img = unreal.load_object(None, '/Game/UI/WBP_SelectChar.WBP_SelectChar:WidgetTree.Image_5')
rt = unreal.load_asset('/Game/UI/RT_CharPreview')
brush = img.get_editor_property('brush')
brush.set_editor_property('resource_object', rt)
img.set_editor_property('brush', brush)
img.set_editor_property('visibility', unreal.SlateVisibility.COLLAPSED)
log('DSH| image brush -> RT, hidden')
wbp = unreal.load_asset('/Game/UI/WBP_SelectChar')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
unreal.EditorAssetLibrary.save_loaded_asset(wbp, False)
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| saved')
