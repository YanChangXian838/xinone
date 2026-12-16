import unreal

log = unreal.log
bs = unreal.load_asset('/Game/DaoRu/Zhafa/BS_Idle_Walk_Run')
idle = unreal.load_asset('/Game/DaoRu/zhafanv/RT/zhafaIdle_Anim')
walk = unreal.load_asset('/Game/DaoRu/zhafanv/RT/zhafawalkingandlde_Anim')
log('DSH| idle=%s walk=%s' % (idle, walk))

samples = bs.get_editor_property('sample_data')
new_samples = []
changed = 0
for s in samples:
    val = s.get_editor_property('sample_value')
    if val.y >= 300:
        s.set_editor_property('animation', walk)
        changed += 1
    elif val.y == 0:
        s.set_editor_property('animation', idle)
        changed += 1
    new_samples.append(s)
bs.set_editor_property('sample_data', new_samples)
log('DSH| changed %d samples' % changed)
unreal.EditorAssetLibrary.save_loaded_asset(bs, False)

# 校验
bs2 = unreal.load_asset('/Game/DaoRu/Zhafa/BS_Idle_Walk_Run')
for s in bs2.get_editor_property('sample_data'):
    val = s.get_editor_property('sample_value')
    if val.y in (0, 300):
        log('DSH| check (%.0f,%.0f) -> %s' % (val.x, val.y, s.get_editor_property('animation').get_name()))
        break
log('DSH| done')
