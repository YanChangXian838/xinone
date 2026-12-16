import unreal

log = unreal.log
folder = '/Game/DaoRu/zhafanv'
reg = unreal.AssetRegistryHelpers.get_asset_registry()
assets = reg.get_assets_by_path(folder, recursive=True)
for a in assets:
    cls = str(a.asset_class_path.asset_name)
    log('DSH| %s | %s' % (a.asset_name, cls))

for name in ['zhafaIdle', 'zhafaJumping', 'zhafawalkingandlde']:
    mesh = unreal.load_asset('%s/%s' % (folder, name))
    if mesh:
        sk = mesh.get_editor_property('skeleton')
        log('DSH| %s skeleton=%s bones=%d' % (name, sk.get_name() if sk else None,
                                              len(mesh.get_editor_property('skeleton').get_editor_property('bone_tree')) if sk else -1))
    anim = unreal.load_asset('%s/%s_Anim' % (folder, name))
    if anim:
        log('DSH| %s_Anim len=%.2f skeleton=%s' % (name, anim.get_editor_property('sequence_length'),
                                                   anim.get_editor_property('skeleton').get_name()))
