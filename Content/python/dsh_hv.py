import unreal

log = unreal.log
P = '/Game/UI/WBP_StartMenu.WBP_StartMenu'
btn = unreal.load_object(None, P + ':WidgetTree.StartButton')

style = btn.get_editor_property('widget_style')
log('DSH| style type=%s' % style.get_class().get_name() if hasattr(style, 'get_class') else 'struct')

# 普通：完全透明
normal = style.get_editor_property('normal')
normal.set_editor_property('draw_as', unreal.SlateBrushDrawType.NO_DRAW_TYPE)
style.set_editor_property('normal', normal)


def make_glow(alpha, r, g, b, corner):
    br = unreal.SlateBrush()
    br.set_editor_property('draw_as', unreal.SlateBrushDrawType.ROUNDED_BOX)
    br.set_editor_property('tint_color', unreal.SlateColor(r=r, g=g, b=b, a=alpha))
    try:
        outline = br.get_editor_property('outline_settings')
        outline.set_editor_property('corner_radii', unreal.Vector4(corner, corner, corner, corner))
        outline.set_editor_property('color', unreal.SlateColor(r=r, g=g, b=b, a=min(1.0, alpha * 0.8)))
        br.set_editor_property('outline_settings', outline)
    except Exception as e:
        log('DSH| outline err %s' % str(e)[:120])
    return br


style.set_editor_property('hovered', make_glow(0.30, 1.0, 0.95, 0.75, 48.0))
style.set_editor_property('pressed', make_glow(0.45, 1.0, 0.98, 0.85, 48.0))
style.set_editor_property('disabled', make_glow(0.0, 1.0, 1.0, 1.0, 48.0))
btn.set_editor_property('widget_style', style)
log('DSH| hover glow set')

wbp = unreal.load_asset('/Game/UI/WBP_StartMenu')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
log('DSH| saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(wbp, False))
