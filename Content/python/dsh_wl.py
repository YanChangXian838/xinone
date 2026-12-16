import unreal

log = unreal.log
wbp = unreal.load_asset('/Game/UI/WBP_StartMenu')
tree = wbp.get_editor_property('widget_tree')
log('DSH| tree=%s' % tree)
bg = tree.find_widget('BG')
btn = tree.find_widget('StartButton')
tex = unreal.load_asset('/Game/UI/T_StartMenu')
log('DSH| bg=%s btn=%s tex=%s' % (bg, btn, tex))

# 背景图：铺满全屏
brush = unreal.SlateBrush()
brush.set_editor_property('resource_object', tex)
brush.set_editor_property('image_size', unreal.Vector2D(2048.0, 1152.0))
bg.set_editor_property('brush', brush)
slot = bg.get_editor_property('slot')
slot.set_editor_property('anchors', unreal.Anchors(minimum=unreal.Vector2D(0.0, 0.0), maximum=unreal.Vector2D(1.0, 1.0)))
slot.set_editor_property('offsets', unreal.Margin(0.0, 0.0, 0.0, 0.0))
slot.set_editor_property('alignment', unreal.Vector2D(0.0, 0.0))
log('DSH| bg brush=%s' % bg.get_editor_property('brush').get_editor_property('resource_object'))

# 透明按钮：覆盖在图片“开始游戏”字上
bslot = btn.get_editor_property('slot')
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
log('DSH| button style set')

log('DSH| saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(wbp, False))
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
log('DSH| compiled saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(wbp, False))
