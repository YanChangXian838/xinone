import unreal

log = unreal.log
P = '/Game/UI/WBP_StartMenu.WBP_StartMenu:WidgetTree.'
size = unreal.load_object(None, P + 'Frame16x9')
size.set_editor_property('bOverride_WidthOverride', True)
size.set_editor_property('bOverride_HeightOverride', True)
log('DSH| flags %s %s size %s x %s' % (size.get_editor_property('bOverride_WidthOverride'),
                                       size.get_editor_property('bOverride_HeightOverride'),
                                       size.get_editor_property('width_override'),
                                       size.get_editor_property('height_override')))
wbp = unreal.load_asset('/Game/UI/WBP_StartMenu')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
log('DSH| saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(wbp, False))
