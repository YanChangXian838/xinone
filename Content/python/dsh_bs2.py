import unreal

log = unreal.log
bs = unreal.load_asset('/Game/DaoRu/Retargeted/BS_Idle_Walk_Run')
samples = bs.get_editor_property('sample_data')
log('DSH| samples=%d' % len(samples))
for s in samples[:6]:
    anim = None
    for prop in ['animation', 'anim_sequence', 'sequence']:
        try:
            anim = s.get_editor_property(prop)
            break
        except Exception:
            continue
    sk = None
    if anim:
        try:
            sk = anim.get_editor_property('skeleton')
        except Exception:
            pass
    log('DSH|  %s -> %s (skeleton %s)' % (s, anim, sk))
