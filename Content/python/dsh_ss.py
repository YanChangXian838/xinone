import unreal

log = unreal.log
P = '/Game/UI/WBP_SelectChar.WBP_SelectChar:WidgetTree.'


def glow(alpha, width):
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
        v.set_editor_property(k, 30.0)
    o.set_editor_property('corner_radii', v)
    oc = unreal.LinearColor()
    oc.set_editor_property('r', 1.0)
    oc.set_editor_property('g', 0.78)
    oc.set_editor_property('b', 0.25)
    oc.set_editor_property('a', 1.0)
    osc = unreal.SlateColor()
    osc.set_editor_property('specified_color', oc)
    o.set_editor_property('color', osc)
    o.set_editor_property('width', width)
    br.set_editor_property('outline_settings', o)
    return br


for name in ['P1', 'P2', 'P3']:
    w = unreal.load_object(None, P + name)
    style = w.get_editor_property('widget_style')
    style.set_editor_property('disabled', glow(0.45, 11.0))
    w.set_editor_property('widget_style', style)
    log('DSH| %s disabled style = glow' % name)

wbp = unreal.load_asset('/Game/UI/WBP_SelectChar')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
unreal.EditorAssetLibrary.save_loaded_asset(wbp, False)
log('DSH| saved')
