import unreal

log = unreal.log
wbp_path = '/Game/UI/WBP_StartMenu.WBP_StartMenu'
bg = unreal.load_object(None, wbp_path + ':WidgetTree.BG')
btn = unreal.load_object(None, wbp_path + ':WidgetTree.StartButton')
tex = unreal.load_asset('/Game/UI/T_StartMenu')
log('DSH| bg=%s btn=%s tex=%s' % (bg, btn, tex))
if not bg or not btn:
    raise Exception('widgets not found')

brush = unreal.SlateBrush()
brush.set_editor_property('resource_object', tex)
brush.set_editor_property('image_size', unreal.Vector2D(2048.0, 1152.0))
bg.set_editor_property('brush', brush)

slot = bg.get_editor_property('slot')
log('DSH| bg slot=%s' % slot)
if slot:
    slot.set_editor_property('anchors', unreal.Anchors(minimum=unreal.Vector2D(0.0, 0.0), maximum=unreal.Vector2D(1.0, 1.0)))
    slot.set_editor_property('offsets', unreal.Margin(0.0, 0.0, 0.0, 0.0))
    slot.set_editor_property('alignment', unreal.Vector2D(0.0, 0.0))

bslot = btn.get_editor_property('slot')
log('DSH| btn slot=%s' % bslot)
if bslot:
    bslot.set_editor_property('anchors', unreal.Anchors(minimum=unreal.Vector2D(0.286, 0.656), maximum=unreal.Vector2D(0.495, 0.753)))
    bslot.set_editor_property('offsets', unreal.Margin(0.0, 0.0, 0.0, 0.0))
    bslot.set_editor_property('alignment', unreal.Vector2D(0.0, 0.0))

style = btn.get_editor_property('style')
for state in ['normal', 'hovered', 'pressed', 'disabled']:
    b = style.get_editor_property(state)
    b.set_editor_property('draw_as', unreal.SlateBrushDrawType.NO_DRAW_TYPE)
    b.set_editor_property('tint_color', unreal.SlateColor(r=1.0, g=1.0, b=1.0, a=0.0))
    style.set_editor_property(state, b)
btn.set_editor_property('style', style)
log('DSH| brush=%s style ok' % bg.get_editor_property('brush').get_editor_property('resource_object'))

wbp = unreal.load_asset('/Game/UI/WBP_StartMenu')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
log('DSH| saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(wbp, False))
