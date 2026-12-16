import unreal

log = unreal.log
wbp = unreal.load_asset('/Game/UI/WBP_StartMenu')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
log('DSH| saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(wbp, False))
scale = unreal.load_object(None, '/Game/UI/WBP_StartMenu.WBP_StartMenu:WidgetTree.RootScale')
log('DSH| stretch=%s' % scale.get_editor_property('stretch'))
size = unreal.load_object(None, '/Game/UI/WBP_StartMenu.WBP_StartMenu:WidgetTree.Frame16x9')
log('DSH| size=%sx%s' % (size.get_editor_property('width_override'), size.get_editor_property('height_override')))
