import unreal

log = unreal.log
for n in ['nanIdle', 'nanWalking', 'nanJumping']:
    mesh = unreal.load_asset('/Game/DaoRu/nan/' + n)
    mats = mesh.get_editor_property('materials')
    log('DSH| %s slots=%d' % (n, len(mats)))
    for m in mats:
        log('DSH|   %s' % m.get_editor_property('material_interface'))
    unreal.EditorAssetLibrary.save_loaded_asset(mesh, False)
log('DSH| saved')
