import unreal, time

log = unreal.log
rtg = unreal.load_asset('/Game/DaoRu/RTG_Clean')
src = unreal.load_asset('/Game/Characters/Mannequins/Meshes/SKM_Manny_Simple')
tgt = unreal.load_asset('/Game/DaoRu/model/8k。短发mixamo_')
idle = unreal.EditorAssetLibrary.find_asset_data('/Game/Characters/Mannequins/Anims/Unarmed/MM_Idle')
t0 = time.time()
res = unreal.IKRetargetBatchOperation.duplicate_and_retarget(
    assets_to_retarget=[idle], source_mesh=src, target_mesh=tgt,
    ik_retarget_asset=rtg, target_path='/Game/DaoRu/Retargeted3',
    include_referenced_assets=False, overwrite_existing_files=True)
log('DSH| idle rebaked %d in %.1fs' % (len(res), time.time() - t0))
for a in res:
    log('DSH|  %s' % a.package_name)
a = unreal.load_asset('/Game/DaoRu/Retargeted3/MM_Idle')
if a:
    log('DSH| idle skeleton=%s len=%.2f' % (a.get_editor_property('skeleton'), a.get_play_length()))
    unreal.EditorAssetLibrary.save_loaded_asset(a, False)
