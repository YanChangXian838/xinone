import unreal

log = unreal.log
P = '/Game/UI/WBP_StartMenu.WBP_StartMenu:WidgetTree.'
size = unreal.load_object(None, P + 'Frame16x9')
log('DSH| sizebox=%s' % size)
for prop in ['b_override_width_override', 'b_override_height_override', 'width_override', 'height_override']:
    try:
        log('DSH| %s = %s' % (prop, size.get_editor_property(prop)))
    except Exception as e:
        log('DSH| %s err' % prop)
try:
    size.set_editor_property('b_override_width_override', True)
    size.set_editor_property('b_override_height_override', True)
    log('DSH| overrides on: %s %s' % (size.get_editor_property('b_override_width_override'),
                                      size.get_editor_property('b_override_height_override')))
except Exception as e:
    log('DSH| set err %s' % str(e)[:150])

wbp = unreal.load_asset('/Game/UI/WBP_StartMenu')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
log('DSH| saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(wbp, False))
