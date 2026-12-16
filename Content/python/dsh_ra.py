import unreal, time

log = unreal.log
rtg = unreal.load_asset('/Game/DaoRu/RGT-Link')
c = unreal.IKRetargeterController.get_controller(rtg)
try:
    c.auto_align_all_bones(unreal.RetargetSourceOrTarget.TARGET, unreal.RetargetAutoAlignMethod.CHAIN_TO_CHAIN)
    log('DSH| auto aligned target')
except Exception as e:
    log('DSH| align err %s' % str(e)[:150])

abp_data = unreal.EditorAssetLibrary.find_asset_data('/Game/Characters/Mannequins/Anims/Unarmed/ABP_Unarmed')
src = unreal.load_asset('/Game/Characters/Mannequins/Meshes/SKM_Manny_Simple')
tgt = unreal.load_asset('/Game/DaoRu/model/8k。短发mixamo_')
t0 = time.time()
res = unreal.IKRetargetBatchOperation.duplicate_and_retarget(
    assets_to_retarget=[abp_data], source_mesh=src, target_mesh=tgt,
    ik_retarget_asset=rtg, target_path='/Game/DaoRu/Retargeted',
    include_referenced_assets=True, overwrite_existing_files=True)
log('DSH| rebaked %d in %.1fs' % (len(res), time.time() - t0))
abp = unreal.load_asset('/Game/DaoRu/Retargeted/ABP_Unarmed')
unreal.BlueprintEditorLibrary.compile_blueprint(abp)
paths = unreal.EditorAssetLibrary.list_assets('/Game/DaoRu/Retargeted', recursive=True, include_folder=False)
n = sum(1 for p in paths if unreal.EditorAssetLibrary.save_asset(p, only_if_is_dirty=False))
log('DSH| saved %d/%d' % (n, len(paths)))
