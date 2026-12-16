import unreal

log = unreal.log
reg = unreal.AssetRegistryHelpers.get_asset_registry()
for folder in ['/Game/DaoRu/nan', '/Game/DaoRu/Nan']:
    assets = reg.get_assets_by_path(folder, recursive=True)
    log('DSH| %s -> %d' % (folder, len(assets)))
    for a in assets:
        log('DSH|   %s' % a.asset_name)
