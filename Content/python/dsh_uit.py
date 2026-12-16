import unreal

log = unreal.log
tex = unreal.load_asset('/Game/UI/a08ee35179431d17603a8532d4cae398')
log('DSH| asset=%s class=%s' % (tex, tex.get_class().get_name() if tex else None))
for prop in ['asset_import_data', 'source_file', 'imported_size_x', 'imported_size_y']:
    try:
        v = tex.get_editor_property(prop)
        log('DSH| %s = %s' % (prop, v))
    except Exception as e:
        log('DSH| %s err' % prop)
try:
    log('DSH| import data=%s' % unreal.EditorAssetLibrary.find_asset_data('/Game/UI/a08ee35179431d17603a8532d4cae398').get_tag_value('AssetImportData'))
except Exception as e:
    log('DSH| tag err %s' % str(e)[:100])
