import unreal

log = unreal.log
for path in ['/Game/DaoRu/NanWalking_Anim', '/Game/DaoRu/NanWalking', '/Game/DaoRu/NanWalking_Skeleton']:
    a = unreal.load_asset(path)
    log('DSH| %s -> %s' % (path, a))
anim = unreal.load_asset('/Game/DaoRu/NanWalking_Anim')
if anim:
    try:
        log('DSH| anim length=%.2f skeleton=%s' % (anim.get_editor_property('sequence_length'),
                                                   anim.get_editor_property('skeleton')))
    except Exception as e:
        log('DSH| anim props err %s' % str(e)[:120])
mesh = unreal.load_asset('/Game/DaoRu/NanWalking')
if mesh:
    log('DSH| mesh skeleton=%s' % mesh.get_editor_property('skeleton'))
