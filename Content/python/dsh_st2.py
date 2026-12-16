import unreal, json

log = unreal.log
tex = unreal.load_asset('/Game/UI/xuanzejuese')
log('DSH| tex=%s class=%s' % (tex, tex.get_class().get_name() if tex else None))
try:
    data = unreal.EditorAssetLibrary.find_asset_data('/Game/UI/xuanzejuese')
    t = data.get_tag_value('AssetImportData')
    log('DSH| import=%s' % t)
except Exception as e:
    log('DSH| tag err %s' % str(e)[:120])
