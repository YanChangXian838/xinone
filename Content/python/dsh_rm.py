import unreal

log = unreal.log
for p in ['/Game/DaoRu/Retargeted3/MM_Idle', '/Game/DaoRu/Retargeted3/MF_Unarmed_Walk_Fwd',
          '/Game/Characters/Mannequins/Anims/Unarmed/MM_Idle']:
    a = unreal.load_asset(p)
    try:
        rm = a.get_editor_property('enable_root_motion')
    except Exception as e:
        rm = 'ERR'
    try:
        lock = a.get_editor_property('root_motion_root_lock')
    except Exception:
        lock = '?'
    log('DSH| %s rm=%s lock=%s len=%.2f' % (p, rm, lock, a.get_play_length()))
