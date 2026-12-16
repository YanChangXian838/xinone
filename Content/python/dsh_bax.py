import unreal

log = unreal.log
bs = unreal.load_asset('/Game/DaoRu/Final/BS_Idle_Walk_Run')
log('DSH| bs=%s' % bs)
for name in ['blend_parameters', 'blend_parameter', 'axes', 'axis', 'blend_space_data']:
    try:
        v = bs.get_editor_property(name)
        log('DSH| %s -> %s' % (name, v))
    except Exception as e:
        log('DSH| %s err' % name)
# 尝试直接改轴向
try:
    params = bs.get_editor_property('blend_parameters')
    for i, p in enumerate(params):
        log('DSH| axis %d: %s' % (i, p.export_text().replace('\n', ' | ')[:200]))
except Exception as e:
    log('DSH| params err %s' % str(e)[:150])
