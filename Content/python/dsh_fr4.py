import unreal

log = unreal.log
P = '/Game/UI/WBP_SelectChar.WBP_SelectChar:WidgetTree.'
RECTS = {
    'Frame1': (0.528, 0.203, 0.672, 0.470),
    'Frame2': (0.693, 0.203, 0.837, 0.470),
    'Frame3': (0.848, 0.203, 0.992, 0.470),
}


def gold_outline():
    br = unreal.SlateBrush()
    br.set_editor_property('draw_as', unreal.SlateBrushDrawType.ROUNDED_BOX)
    col = unreal.LinearColor()
    col.set_editor_property('r', 1.0)
    col.set_editor_property('g', 0.82)
    col.set_editor_property('b', 0.35)
    col.set_editor_property('a', 0.0)
    sc = unreal.SlateColor()
    sc.set_editor_property('specified_color', col)
    br.set_editor_property('tint_color', sc)
    o = br.get_editor_property('outline_settings')
    v = unreal.Vector4()
    for k in ('x', 'y', 'z', 'w'):
        v.set_editor_property(k, 30.0)
    o.set_editor_property('corner_radii', v)
    oc = unreal.LinearColor()
    oc.set_editor_property('r', 1.0)
    oc.set_editor_property('g', 0.80)
    oc.set_editor_property('b', 0.30)
    oc.set_editor_property('a', 1.0)
    osc = unreal.SlateColor()
    osc.set_editor_property('specified_color', oc)
    o.set_editor_property('color', osc)
    o.set_editor_property('width', 9.0)
    br.set_editor_property('outline_settings', o)
    return br


for name, (x0, y0, x1, y1) in RECTS.items():
    img = unreal.load_object(None, P + name)
    brush = img.get_editor_property('brush')
    brush.set_property if False else None
    out = gold_outline()
    cur = img.get_editor_property('brush')
    cur.set_editor_property('draw_as', out.get_editor_property('draw_as'))
    cur.set_editor_property('tint_color', out.get_editor_property('tint_color'))
    cur.set_editor_property('outline_settings', out.get_editor_property('outline_settings'))
    img.set_editor_property('brush', cur)
    slot = img.get_editor_property('slot')
    data = slot.get_editor_property('layout_data')
    data.set_editor_property('anchors', unreal.Anchors(minimum=unreal.Vector2D(x0, y0), maximum=unreal.Vector2D(x1, y1)))
    data.set_editor_property('offsets', unreal.Margin(0.0, 0.0, 0.0, 0.0))
    data.set_editor_property('alignment', unreal.Vector2D(0.0, 0.0))
    slot.set_editor_property('layout_data', data)
    img.set_editor_property('visibility', unreal.SlateVisibility.COLLAPSED)
    log('DSH| %s configured' % name)

wbp = unreal.load_asset('/Game/UI/WBP_SelectChar')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
unreal.EditorAssetLibrary.save_loaded_asset(wbp, False)
log('DSH| saved')
