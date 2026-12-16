import unreal

log = unreal.log
P = '/Game/UI/WBP_SelectChar.WBP_SelectChar:WidgetTree.'
tex = unreal.load_asset('/Game/UI/fanhui')

icon = unreal.load_object(None, P + 'BackIcon')
brush = icon.get_editor_property('brush')
brush.set_editor_property('resource_object', tex)
icon.set_editor_property('brush', brush)
slot = icon.get_editor_property('slot')
data = slot.get_editor_property('layout_data')
data.set_editor_property('anchors', unreal.Anchors(minimum=unreal.Vector2D(0.020, 0.030), maximum=unreal.Vector2D(0.100, 0.140)))
data.set_editor_property('offsets', unreal.Margin(0.0, 0.0, 0.0, 0.0))
data.set_editor_property('alignment', unreal.Vector2D(0.0, 0.0))
slot.set_editor_property('layout_data', data)
icon.set_editor_property('visibility', unreal.SlateVisibility.HIT_TEST_INVISIBLE)
log('DSH| icon ok')

btn = unreal.load_object(None, P + 'BtnBack')
style = btn.get_editor_property('widget_style')
normal = style.get_editor_property('normal')
normal.set_editor_property('draw_as', unreal.SlateBrushDrawType.NO_DRAW_TYPE)
style.set_editor_property('normal', normal)


def glow(alpha):
    br = unreal.SlateBrush()
    br.set_editor_property('draw_as', unreal.SlateBrushDrawType.ROUNDED_BOX)
    col = unreal.LinearColor()
    col.set_editor_property('r', 1.0)
    col.set_editor_property('g', 0.85)
    col.set_editor_property('b', 0.45)
    col.set_editor_property('a', alpha)
    sc = unreal.SlateColor()
    sc.set_editor_property('specified_color', col)
    br.set_editor_property('tint_color', sc)
    o = br.get_editor_property('outline_settings')
    v = unreal.Vector4()
    for k in ('x', 'y', 'z', 'w'):
        v.set_editor_property(k, 24.0)
    o.set_editor_property('corner_radii', v)
    oc = unreal.SlateColor()
    oc.set_editor_property('specified_color', col)
    o.set_editor_property('color', oc)
    o.set_editor_property('width', 4.0)
    br.set_editor_property('outline_settings', o)
    return br


style.set_editor_property('hovered', glow(0.30))
style.set_editor_property('pressed', glow(0.5))
btn.set_editor_property('widget_style', style)
bslot = btn.get_editor_property('slot')
bdata = bslot.get_editor_property('layout_data')
bdata.set_editor_property('anchors', unreal.Anchors(minimum=unreal.Vector2D(0.014, 0.024), maximum=unreal.Vector2D(0.106, 0.146)))
bdata.set_editor_property('offsets', unreal.Margin(0.0, 0.0, 0.0, 0.0))
bdata.set_editor_property('alignment', unreal.Vector2D(0.0, 0.0))
bslot.set_editor_property('layout_data', bdata)
log('DSH| button ok')

wbp = unreal.load_asset('/Game/UI/WBP_SelectChar')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
unreal.EditorAssetLibrary.save_loaded_asset(wbp, False)
log('DSH| saved')
