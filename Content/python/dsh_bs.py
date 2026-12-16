import unreal

log = unreal.log
bs = unreal.load_asset('/Game/DaoRu/Retargeted/BS_Idle_Walk_Run')
log('DSH| bs=%s' % bs)
try:
    samples = bs.get_editor_property('sample_data')
    log('DSH| samples=%d' % len(samples))
    for s in samples:
        a = s.get_editor_property('anim_sequence')
        log('DSH|  sample anim=%s' % a)
except Exception as e:
    log('DSH| sample err %s' % str(e)[:200])
try:
    log('DSH| preview mesh=%s' % bs.get_editor_property('preview_skeletal_mesh'))
except Exception as e:
    log('DSH| preview err %s' % str(e)[:120])
