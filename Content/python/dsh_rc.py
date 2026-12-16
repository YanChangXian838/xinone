import unreal

log = unreal.log
for p in ['/Game/DaoRu/zhafanv/RT/zhafawalkingandlde_Anim',
          '/Game/DaoRu/zhafanv/RT/zhafaIdle_Anim',
          '/Game/DaoRu/zhafanv/RT/zhafaJumping_Anim']:
    a = unreal.load_asset(p)
    if not a:
        log('DSH| %s MISSING' % p)
        continue
    sk = a.get_editor_property('skeleton')
    try:
        tracks = a.get_editor_property('raw_animation_data')
    except Exception:
        tracks = None
    log('DSH| %s len=%.2f skeleton=%s' % (p, a.get_editor_property('sequence_length'), sk.get_name() if sk else None))
    try:
        nb = len(a.get_editor_property('compressed_data').get_editor_property('compressed_animation_tracks'))
        log('DSH|   tracks=%d' % nb)
    except Exception as e:
        log('DSH|   tracks err %s' % str(e)[:80])
