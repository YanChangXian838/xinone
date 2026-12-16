import unreal

log = unreal.log
bs = unreal.load_asset('/Game/DaoRu/Zhafa/BS_Idle_Walk_Run')
log('DSH| bs=%s' % bs)
if bs:
    samples = bs.get_editor_property('sample_data')
    log('DSH| samples=%d' % len(samples))
    for s in samples:
        anim = s.get_editor_property('animation')
        val = s.get_editor_property('sample_value')
        log('DSH|  anim=%s value=(%.0f, %.0f)' % (anim.get_name() if anim else None, val.x, val.y))
