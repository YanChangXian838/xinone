import unreal

log = unreal.log
P = '/Game/UI/WBP_StartMenu.WBP_StartMenu'
btn = unreal.load_object(None, P + ':WidgetTree.StartButton')
style = btn.get_editor_property('widget_style')
h = style.get_editor_property('hovered')
style.set_editor_property('normal', h)
btn.set_editor_property('widget_style', style)
wbp = unreal.load_asset('/Game/UI/WBP_StartMenu')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
log('DSH| normal=hover(preview) saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(wbp, False))
