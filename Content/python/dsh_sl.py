import unreal

log = unreal.log
P = '/Game/UI/WBP_SelectChar.WBP_SelectChar:WidgetTree.'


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


def layout(name, amin, amax):
    w = unreal.load_object(None, P + name)
    slot = w.get_editor_property('slot')
    data = slot.get_editor_property('layout_data')
    data.set_editor_property('anchors', unreal.Anchors(minimum=unreal.Vector2D(amin[0], amin[1]),
                                                       maximum=unreal.Vector2D(amax[0], amax[1])))
    data.set_editor_property('offsets', unreal.Margin(0.0, 0.0, 0.0, 0.0))
    data.set_editor_property('alignment', unreal.Vector2D(0.0, 0.0))
    slot.set_editor_property('layout_data', data)
    log('DSH| %s ok' % name)


def transparent_button(name, amin, amax, corner=28.0):
    w = unreal.load_object(None, P + name)
    style = w.get_editor_property('widget_style')

    def glow(alpha):
        br = unreal.SlateBrush()
        br.set_editor_property('draw_as', unreal.SlateBrushDrawType.ROUNDED_BOX)
        br.set_editor_property('tint_color', slate(1.0, 0.85, 0.45, alpha))
        o = br.get_editor_property('outline_settings')
        o.set_editor_property('corner_radii', v4(corner))
        o.set_editor_property('color', slate(1.0, 0.78, 0.30, min(1.0, alpha * 2.2)))
        o.set_editor_property('width', 5.0)
        br.set_editor_property('outline_settings', o)
        return br

    normal = style.get_editor_property('normal')
    normal.set_editor_property('draw_as', unreal.SlateBrushDrawType.NO_DRAW_TYPE)
    style.set_editor_property('normal', normal)
    style.set_editor_property('hovered', glow(0.30))
    style.set_editor_property('pressed', glow(0.5))
    style.set_editor_property('disabled', glow(0.0))
    w.set_editor_property('widget_style', style)
    layout(name, amin, amax)


# 背景铺满
bg = unreal.load_object(None, P + 'BG')
brush = bg.get_editor_property('brush')
brush.set_editor_property('resource_object', unreal.load_asset('/Game/UI/xuanzejuese'))
bg.set_editor_property('brush', brush)
bg.set_editor_property('visibility', unreal.SlateVisibility.SELF_HIT_TEST_INVISIBLE)
layout('BG', (0.0, 0.0), (1.0, 1.0))

# 三个头像 + 开始烹饪
transparent_button('P1', (0.535, 0.210), (0.665, 0.460))
transparent_button('P2', (0.700, 0.210), (0.820, 0.460))
transparent_button('P3', (0.855, 0.210), (0.975, 0.460), 28.0)
transparent_button('StartCook', (0.815, 0.880), (0.975, 0.960), 40.0)

wbp = unreal.load_asset('/Game/UI/WBP_SelectChar')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
log('DSH| saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(wbp, False))
