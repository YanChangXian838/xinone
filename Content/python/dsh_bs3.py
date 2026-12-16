import unreal

log = unreal.log
bs = unreal.load_asset('/Game/DaoRu/Retargeted5/BS_Idle_Walk_Run')
samples = bs.get_editor_property('sample_data')
log('DSH| samples=%d' % len(samples))
seen = {}
for s in samples:
    try:
        pos = s.get_editor_property('sample_value')
        anim = s.get_editor_property('animation')
        key = (round(pos.x, 1), round(pos.y, 1))
        seen.setdefault(key, str(anim).split('.')[-2] if anim else '?')
    except Exception as e:
        log('DSH| err %s' % str(e)[:100])
for k in sorted(seen.keys()):
    log('DSH| speed=%s dir=%s -> %s' % (k[0], k[1], seen[k]))
