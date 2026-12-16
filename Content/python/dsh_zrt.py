import unreal, time

log = unreal.log
folder = '/Game/DaoRu/zhafanv'
rtg = unreal.load_asset('/Game/DaoRu/RTG_Clean')
src_mesh = unreal.load_asset(folder + '/zhafawalkingandlde')
tgt_mesh = unreal.load_asset(folder + '/zhafaIdle')

assets = []
for name in ['zhafaIdle_Anim', 'zhafaJumping_Anim', 'zhafawalkingandlde_Anim']:
    d = unreal.EditorAssetLibrary.find_asset_data('%s/%s' % (folder, name))
    assets.append(d)
t0 = time.time()
res = unreal.IKRetargetBatchOperation.duplicate_and_retarget(
    assets_to_retarget=assets, source_mesh=src_mesh, target_mesh=tgt_mesh,
    ik_retarget_asset=rtg, target_path='/Game/DaoRu/zhafanv/RT',
    include_referenced_assets=False, overwrite_existing_files=True)
log('DSH| retargeted %d in %.1fs' % (len(res), time.time() - t0))
for r in res:
    log('DSH|  %s' % r)
