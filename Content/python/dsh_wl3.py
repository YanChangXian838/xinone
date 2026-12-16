import unreal

log = unreal.log
P = '/Game/UI/WBP_StartMenu.WBP_StartMenu'
bg = unreal.load_object(None, P + ':WidgetTree.BG')
btn = unreal.load_object(None, P + ':WidgetTree.StartButton')
tex = unreal.load_asset('/Game/UI/T_StartMenu')

brush = bg.get_editor_property('brush')
log('DSH| brush type=%s' % brush.get_class().get_name() if hasattr(brush, 'get_class') else 'struct')
brush.set_editor_property('resource_object', tex)
for size_cls in ['Vector2f', 'DeprecateSlateVector2D']:
    try:
        v = getattr(unreal, size_cls)(2048.0, 1152.0)
        brush.set_editor_property('image_size', v)
        log('DSH| image_size set via %s' % size_cls)
        break
    except Exception as e:
        log('DSH| %s err %s' % (size_cls, str(e)[:80]))
bg.set_editor_property('brush', brush)
log('DSH| bg brush tex=%s' % bg.get_editor_property('brush').get_editor_property('resource_object'))

def set_slot(w, anchor_min, anchor_max):
    try:
        slot = w.get_editor_property('slot')
        if slot is None:
            log('DSH| slot is None')
            return
        slot.set_editor_property('anchors', unreal.Anchors(minimum=unreal.Vector2D(anchor_min[0], anchor_min[1]),
                                                           maximum=unreal.Vector2D(anchor_max[0], anchor_max[1])))
        slot.set_editor_property('offsets', unreal.Margin(0.0, 0.0, 0.0, 0.0))
        slot.set_editor_property('alignment', unreal.Vector2D(0.0, 0.0))
        log('DSH| slot set %s -> %s' % (w.get_name(), slot.get_class().get_name()))
    except Exception as e:
        log('DSH| slot err %s' % str(e)[:150])

set_slot(bg, (0.0, 0.0), (1.0, 1.0))
set_slot(btn, (0.286, 0.656), (0.495, 0.753))

try:
    style = btn.get_editor_property('style')
    for state in ['normal', 'hovered', 'pressed', 'disabled']:
        b = style.get_editor_property(state)
        b.set_editor_property('draw_as', unreal.SlateBrushDrawType.NO_DRAW_TYPE)
        style.set_editor_property(state, b)
    btn.set_editor_property('style', style)
    log('DSH| button style transparent')
except Exception as e:
    log('DSH| style err %s' % str(e)[:150])

wbp = unreal.load_asset('/Game/UI/WBP_StartMenu')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
log('DSH| saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(wbp, False))
