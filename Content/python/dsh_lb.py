import unreal

log = unreal.log
P = '/Game/UI/WBP_StartMenu.WBP_StartMenu:WidgetTree.'
bg = unreal.load_object(None, P + 'LetterboxBG')

# 纯黑刷子
brush = bg.get_editor_property('brush')
col = unreal.LinearColor()
col.set_editor_property('r', 0.0)
col.set_editor_property('g', 0.0)
col.set_editor_property('b', 0.0)
col.set_editor_property('a', 1.0)
sc = unreal.SlateColor()
sc.set_editor_property('specified_color', col)
brush.set_editor_property('tint_color', sc)
brush.set_editor_property('draw_as', unreal.SlateBrushDrawType.IMAGE)
bg.set_editor_property('brush', brush)

slot = bg.get_editor_property('slot')
data = slot.get_editor_property('layout_data')
data.set_editor_property('anchors', unreal.Anchors(minimum=unreal.Vector2D(0.0, 0.0), maximum=unreal.Vector2D(1.0, 1.0)))
data.set_editor_property('offsets', unreal.Margin(0.0, 0.0, 0.0, 0.0))
data.set_editor_property('alignment', unreal.Vector2D(0.0, 0.0))
slot.set_editor_property('layout_data', data)
log('DSH| letterbox bg ready')

wbp = unreal.load_asset('/Game/UI/WBP_StartMenu')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
log('DSH| saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(wbp, False))
