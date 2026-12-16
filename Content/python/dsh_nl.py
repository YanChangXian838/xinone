import unreal

log = unreal.log
folder = '/Game/DaoRu/nan'
reg = unreal.AssetRegistryHelpers.get_asset_registry()
assets = reg.get_assets_by_path(folder, recursive=True)
if not assets:
    # 兜底：全局搜索
    all_assets = reg.get_assets_by_path('/Game', recursive=True)
    assets = [a for a in all_assets if '/nan' in str(a.package_name).lower()]
for a in assets:
    log('DSH| %s | %s | %s' % (a.asset_name, a.asset_class_path.asset_name, a.package_name))
