import unreal

log = unreal.log
P = '/Game/UI/WBP_StartMenu.WBP_StartMenu'
btn = unreal.load_object(None, P + ':WidgetTree.StartButton')

# 1) 对齐：锚点改为图片里药丸按钮的实际范围
slot = btn.get_editor_property('slot')
data = slot.get_editor_property('layout_data')
data.set_editor_property('anchors', unreal.Anchors(minimum=unreal.Vector2D(0.2124, 0.7231),
                                                   maximum=unreal.Vector2D(0.4321, 0.8576)))
data.set_editor_property('offsets', unreal.Margin(0.0, 0.0, 0.0, 0.0))
data.set_editor_property('alignment', unreal.Vector2D(0.0, 0.0))
slot.set_editor_property('layout_data', data)
log('DSH| anchors aligned')


def linear(r, g, b, a):
    c = unreal.LinearColor()
    for k, v in (('r', r), ('g', g), ('b', b), ('a', a)):
        c.set_editor_property(k, v)
    return c


def slate(r, g, b, a):
    sc = unreal.SlateColor()
    sc.set_editor_property('specified_color', linear(r, g, b, a))
    return sc


def v4(x):
    v = unreal.Vector4()
    for k in ('x', 'y', 'z', 'w'):
        v.set_editor_property(k, float(x))
    return v


def make_glow(alpha, r, g, b, outline_alpha, outline_width, corner=64.0):
    br = unreal.SlateBrush()
    br.set_editor_property('draw_as', unreal.SlateBrushDrawType.ROUNDED_BOX)
    br.set_editor_property('tint_color', slate(r, g, b, alpha))
    o = br.get_editor_property('outline_settings')
    o.set_editor_property('corner_radii', v4(corner))
    o.set_editor_property('color', slate(1.0, 0.78, 0.30, outline_alpha))
    o.set_editor_property('width', float(outline_width))
    br.set_editor_property('outline_settings', o)
    return br


style = btn.get_editor_property('widget_style')
hover = make_glow(0.42, 1.0, 0.92, 0.65, 1.0, 7.0)
style.set_editor_property('hovered', hover)
style.set_editor_property('pressed', make_glow(0.60, 1.0, 0.82, 0.40, 1.0, 9.0))
# 预览用：normal 先设成 hover，截完图再还原
style.set_editor_property('normal', hover)
btn.set_editor_property('widget_style', style)

wbp = unreal.load_asset('/Game/UI/WBP_StartMenu')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
log('DSH| saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(wbp, False))
