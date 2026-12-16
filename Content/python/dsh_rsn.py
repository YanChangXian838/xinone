import unreal, os, glob, shutil

log = unreal.log
src_dir = r'D:\UUUEEE\xinone\Saved\Autosaves\Game\DaoRu\nan'
dst_dir = r'D:\UUUEEE\xinone\Content\DaoRu\nan'
os.makedirs(dst_dir, exist_ok=True)
files = glob.glob(os.path.join(src_dir, '*_Auto*.uasset'))
log('DSH| found %d autosave files' % len(files))
for f in files:
    base = os.path.basename(f)
    # 去掉 _AutoN 后缀
    idx = base.rfind('_Auto')
    if idx <= 0:
        continue
    name = base[:idx] + '.uasset'
    target = os.path.join(dst_dir, name)
    if os.path.exists(target):
        continue
    shutil.copy2(f, target)
    log('DSH| restored %s' % name)
reg = unreal.AssetRegistryHelpers.get_asset_registry()
try:
    reg.scan_paths_synchronous([ '/Game/DaoRu/nan' ], True, True)
    log('DSH| rescan done')
except Exception as e:
    log('DSH| rescan err %s' % str(e)[:120])
assets = reg.get_assets_by_path('/Game/DaoRu/nan', recursive=True)
log('DSH| now %d assets' % len(assets))
for a in assets:
    log('DSH|   %s' % a.asset_name)
