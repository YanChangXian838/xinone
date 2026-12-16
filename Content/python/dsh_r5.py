import unreal, time

log = unreal.log
rtg = unreal.load_asset('/Game/DaoRu/RTG_Clean')
c = unreal.IKRetargeterController.get_controller(rtg)
try:
    c.auto_align_all_bones(unreal.RetargetSourceOrTarget.TARGET, unreal.RetargetAutoAlignMethod.CHAIN_TO_CHAIN)
    log('DSH| auto aligned TARGET')
except Exception as e:
    log('DSH| align err %s' % str(e)[:200])
unreal.EditorAssetLibrary.save_loaded_asset(rtg, False)

abp_data = unreal.EditorAssetLibrary.find_asset_data('/Game/Characters/Mannequins/Anims/Unarmed/ABP_Unarmed')
src = unreal.load_asset('/Game/Characters/Mannequins/Meshes/SKM_Manny_Simple')
tgt = unreal.load_asset('/Game/DaoRu/model/8k。短发mixamo_')
t0 = time.time()
res = unreal.IKRetargetBatchOperation.duplicate_and_retarget(
    assets_to_retarget=[abp_data], source_mesh=src, target_mesh=tgt,
    ik_retarget_asset=rtg, target_path='/Game/DaoRu/Retargeted5',
    include_referenced_assets=True, overwrite_existing_files=False)
log('DSH| baked %d in %.1fs' % (len(res), time.time() - t0))
abp = unreal.load_asset('/Game/DaoRu/Retargeted5/ABP_Unarmed')
if abp:
    unreal.BlueprintEditorLibrary.compile_blueprint(abp)
    unreal.EditorAssetLibrary.save_loaded_asset(abp, False)
    log('DSH| ok')
