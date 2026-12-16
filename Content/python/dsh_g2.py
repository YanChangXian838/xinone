import unreal

log = unreal.log
P = '/Game/UI/WBP_StartMenu.WBP_StartMenu'
btn = unreal.load_object(None, P + ':WidgetTree.StartButton')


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


def make_glow(alpha, r, g, b, outline_alpha, outline_width):
    br = unreal.SlateBrush()
    br.set_editor_property('draw_as', unreal.SlateBrushDrawType.ROUNDED_BOX)
    br.set_editor_property('tint_color', slate(r, g, b, alpha))
    o = br.get_editor_property('outline_settings')
    o.set_editor_property('corner_radii', v4(48.0))
    o.set_editor_property('color', slate(1.0, 0.80, 0.35, outline_alpha))
    o.set_editor_property('width', float(outline_width))
    br.set_editor_property('outline_settings', o)
    return br


style = btn.get_editor_property('widget_style')
transparent = style.get_editor_property('normal')
transparent.set_editor_property('draw_as', unreal.SlateBrushDrawType.NO_DRAW_TYPE)
style.set_editor_property('normal', transparent)
style.set_editor_property('hovered', make_glow(0.35, 1.0, 0.85, 0.45, 0.95, 6.0))
style.set_editor_property('pressed', make_glow(0.55, 1.0, 0.75, 0.30, 1.0, 8.0))
style.set_editor_property('disabled', make_glow(0.0, 1.0, 1.0, 1.0, 0.0, 0.0))
btn.set_editor_property('widget_style', style)
log('DSH| orange glow set')

wbp = unreal.load_asset('/Game/UI/WBP_StartMenu')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
log('DSH| saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(wbp, False))
