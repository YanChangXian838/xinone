import unreal

log = unreal.log
src = '/Game/UI/a08ee35179431d17603a8532d4cae398'
dst = '/Game/UI/T_StartMenu'
if unreal.EditorAssetLibrary.does_asset_exist(src):
    ok = unreal.EditorAssetLibrary.rename_asset(src, dst)
    log('DSH| rename=%s' % ok)
tex = unreal.load_asset(dst)
log('DSH| tex=%s class=%s' % (tex, tex.get_class().get_name() if tex else None))
log('DSH| saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(tex, False))
