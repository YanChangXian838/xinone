import unreal

log = unreal.log
P = '/Game/UI/WBP_StartMenu.WBP_StartMenu'
btn = unreal.load_object(None, P + ':WidgetTree.StartButton')


def linear(r, g, b, a):
    c = unreal.LinearColor()
    c.set_editor_property('r', r)
    c.set_editor_property('g', g)
    c.set_editor_property('b', b)
    c.set_editor_property('a', a)
    return c


def slate(r, g, b, a):
    sc = unreal.SlateColor()
    sc.set_editor_property('specified_color', linear(r, g, b, a))
    return sc


def v4(x, y, z, w):
    v = unreal.Vector4()
    for name, val in (('x', x), ('y', y), ('z', z), ('w', w)):
        try:
            v.set_editor_property(name, val)
        except Exception:
            pass
    return v


style = btn.get_editor_property('widget_style')
normal = style.get_editor_property('normal')
normal.set_editor_property('draw_as', unreal.SlateBrushDrawType.NO_DRAW_TYPE)
style.set_editor_property('normal', normal)


def make_glow(alpha, r, g, b, corner):
    br = unreal.SlateBrush()
    br.set_editor_property('draw_as', unreal.SlateBrushDrawType.ROUNDED_BOX)
    br.set_editor_property('tint_color', slate(r, g, b, alpha))
    try:
        outline = br.get_editor_property('outline_settings')
        outline.set_editor_property('corner_radii', v4(corner, corner, corner, corner))
        br.set_editor_property('outline_settings', outline)
    except Exception as e:
        log('DSH| outline err %s' % str(e)[:120])
    return br


style.set_editor_property('hovered', make_glow(0.28, 1.0, 0.96, 0.80, 48.0))
style.set_editor_property('pressed', make_glow(0.42, 1.0, 0.99, 0.90, 48.0))
style.set_editor_property('disabled', make_glow(0.0, 1.0, 1.0, 1.0, 48.0))
btn.set_editor_property('widget_style', style)
log('DSH| hover glow ok')

wbp = unreal.load_asset('/Game/UI/WBP_StartMenu')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
log('DSH| saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(wbp, False))
