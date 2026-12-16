import unreal

log = unreal.log
P = '/Game/UI/WBP_StartMenu.WBP_StartMenu'
bg = unreal.load_object(None, P + ':WidgetTree.BG')
btn = unreal.load_object(None, P + ':WidgetTree.StartButton')


def set_canvas_layout(w, amin, amax):
    try:
        slot = w.get_editor_property('slot')
        data = slot.get_editor_property('layout_data')
        data.set_editor_property('anchors', unreal.Anchors(minimum=unreal.Vector2D(amin[0], amin[1]),
                                                           maximum=unreal.Vector2D(amax[0], amax[1])))
        data.set_editor_property('offsets', unreal.Margin(0.0, 0.0, 0.0, 0.0))
        data.set_editor_property('alignment', unreal.Vector2D(0.0, 0.0))
        slot.set_editor_property('layout_data', data)
        log('DSH| layout set for %s' % w.get_name())
    except Exception as e:
        log('DSH| layout err %s: %s' % (w.get_name(), str(e)[:150]))


set_canvas_layout(bg, (0.0, 0.0), (1.0, 1.0))
set_canvas_layout(btn, (0.286, 0.656), (0.495, 0.753))

try:
    style = btn.get_editor_property('widget_style')
    for state in ['normal', 'hovered', 'pressed', 'disabled']:
        b = style.get_editor_property(state)
        b.set_editor_property('draw_as', unreal.SlateBrushDrawType.NO_DRAW_TYPE)
        style.set_editor_property(state, b)
    btn.set_editor_property('widget_style', style)
    log('DSH| button style transparent ok')
except Exception as e:
    log('DSH| style err %s' % str(e)[:150])

wbp = unreal.load_asset('/Game/UI/WBP_StartMenu')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
log('DSH| saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(wbp, False))
