import unreal

log = unreal.log
P = '/Game/UI/WBP_StartMenu.WBP_StartMenu:WidgetTree.'


def layout(name, amin, amax):
    w = unreal.load_object(None, P + name)
    slot = w.get_editor_property('slot')
    data = slot.get_editor_property('layout_data')
    data.set_editor_property('anchors', unreal.Anchors(minimum=unreal.Vector2D(amin[0], amin[1]),
                                                       maximum=unreal.Vector2D(amax[0], amax[1])))
    data.set_editor_property('offsets', unreal.Margin(0.0, 0.0, 0.0, 0.0))
    data.set_editor_property('alignment', unreal.Vector2D(0.0, 0.0))
    slot.set_editor_property('layout_data', data)
    log('DSH| %s ok' % name)


scale = unreal.load_object(None, P + 'RootScale')
scale.set_editor_property('stretch', unreal.Stretch.SCALE_TO_FIT)
size = unreal.load_object(None, P + 'Frame16x9')
size.set_editor_property('width_override', 1920.0)
size.set_editor_property('height_override', 1080.0)
size.set_editor_property('bOverride_WidthOverride', True)
size.set_editor_property('bOverride_HeightOverride', True)
bg = unreal.load_object(None, P + 'BG')
bg.set_editor_property('visibility', unreal.SlateVisibility.SELF_HIT_TEST_INVISIBLE)
log('DSH| scale=%s size=%sx%s' % (scale.get_editor_property('stretch'),
                                  size.get_editor_property('width_override'), size.get_editor_property('height_override')))

layout('RootScale', (0.0, 0.0), (1.0, 1.0))
layout('BG', (0.0, 0.0), (1.0, 1.0))
layout('StartButton', (0.2124, 0.7231), (0.4321, 0.8576))

wbp = unreal.load_asset('/Game/UI/WBP_StartMenu')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
log('DSH| saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(wbp, False))
