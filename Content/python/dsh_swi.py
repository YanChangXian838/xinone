import unreal

log = unreal.log
src = '/Game/DaoRu/Final/MF_Unarmed_Walk_Fwd'
tmp = '/Game/DaoRu/Final/MM_Idle_new'
old = '/Game/DaoRu/Final/MM_Idle'

if unreal.EditorAssetLibrary.does_asset_exist(tmp):
    unreal.EditorAssetLibrary.delete_asset(tmp)
log('DSH| dup=%s' % unreal.EditorAssetLibrary.duplicate_asset(src, tmp))
log('DSH| del=%s' % unreal.EditorAssetLibrary.delete_asset(old))
log('DSH| rename=%s' % unreal.EditorAssetLibrary.rename_asset(tmp, old))
a = unreal.load_asset(old)
log('DSH| new MM_Idle=%s skeleton=%s' % (a, a.get_editor_property('skeleton') if a else None))
bs = unreal.load_asset('/Game/DaoRu/Final/BS_Idle_Walk_Run')
log('DSH| bs saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(bs, False))
