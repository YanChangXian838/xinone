import unreal

log = unreal.log
reg = unreal.AssetRegistryHelpers.get_asset_registry()
assets = reg.get_assets_by_path('/Game/DaoRu/zhafanv', recursive=True)
for a in assets:
    log('DSH| %r' % str(a.asset_name))
log('DSH| ---RT---')
assets2 = reg.get_assets_by_path('/Game/DaoRu/zhafanv/RT', recursive=True)
for a in assets2:
    log('DSH| %r len=%s' % (str(a.asset_name), ''))
