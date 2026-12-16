import unreal

log = unreal.log
P = '/Game/UI/WBP_StartMenu.WBP_StartMenu'
W = P + ':WidgetTree.'


def layout(w, amin, amax):
    slot = w.get_editor_property('slot')
    if slot is None:
        log('DSH| no slot for %s' % w.get_name())
        return
    try:
        data = slot.get_editor_property('layout_data')
        data.set_editor_property('anchors', unreal.Anchors(minimum=unreal.Vector2D(amin[0], amin[1]),
                                                           maximum=unreal.Vector2D(amax[0], amax[1])))
        data.set_editor_property('offsets', unreal.Margin(0.0, 0.0, 0.0, 0.0))
        data.set_editor_property('alignment', unreal.Vector2D(0.0, 0.0))
        slot.set_editor_property('layout_data', data)
        log('DSH| layout %s ok' % w.get_name())
    except Exception as e:
        log('DSH| layout %s err %s' % (w.get_name(), str(e)[:120]))


scale = unreal.load_object(None, W + 'RootScale')
size = unreal.load_object(None, W + 'Frame16x9')
bg = unreal.load_object(None, W + 'BG')
btn = unreal.load_object(None, W + 'StartButton')

# ScaleBox 保持比例缩放
try:
    scale.set_editor_property('stretch', unreal.ScaleBoxStretch.SCALE_TO_FIT)
    log('DSH| scale stretch=%s' % scale.get_editor_property('stretch'))
except Exception as e:
    log('DSH| scale err %s' % str(e)[:150])

# 16:9 固定框
try:
    size.set_editor_property('width_override', 1920.0)
    size.set_editor_property('height_override', 1080.0)
    log('DSH| sizebox %s x %s' % (size.get_editor_property('width_override'), size.get_editor_property('height_override')))
except Exception as e:
    log('DSH| sizebox err %s' % str(e)[:150])

layout(scale, (0.0, 0.0), (1.0, 1.0))
layout(bg, (0.0, 0.0), (1.0, 1.0))
layout(btn, (0.2124, 0.7231), (0.4321, 0.8576))

wbp = unreal.load_asset('/Game/UI/WBP_StartMenu')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
log('DSH| saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(wbp, False))
