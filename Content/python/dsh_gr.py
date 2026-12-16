import unreal

log = unreal.log
P = '/Game/UI/WBP_StartMenu.WBP_StartMenu'
btn = unreal.load_object(None, P + ':WidgetTree.StartButton')
style = btn.get_editor_property('widget_style')
n = style.get_editor_property('normal')
n.set_editor_property('draw_as', unreal.SlateBrushDrawType.NO_DRAW_TYPE)
style.set_editor_property('normal', n)
btn.set_editor_property('widget_style', style)
wbp = unreal.load_asset('/Game/UI/WBP_StartMenu')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
log('DSH| restored normal=transparent saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(wbp, False))
