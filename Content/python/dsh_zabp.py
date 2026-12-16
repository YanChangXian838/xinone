import unreal, time

log = unreal.log
rtg = unreal.load_asset('/Game/DaoRu/RTG_Clean')
src = unreal.load_asset('/Game/Characters/Mannequins/Meshes/SKM_Manny_Simple')
tgt = unreal.load_asset('/Game/DaoRu/zhafanv/zhafaIdle')
abp_data = unreal.EditorAssetLibrary.find_asset_data('/Game/Characters/Mannequins/Anims/Unarmed/ABP_Unarmed')
t0 = time.time()
res = unreal.IKRetargetBatchOperation.duplicate_and_retarget(
    assets_to_retarget=[abp_data], source_mesh=src, target_mesh=tgt,
    ik_retarget_asset=rtg, target_path='/Game/DaoRu/Zhafa',
    include_referenced_assets=True, overwrite_existing_files=False)
log('DSH| baked %d assets in %.1fs' % (len(res), time.time() - t0))
abp = unreal.load_asset('/Game/DaoRu/Zhafa/ABP_Unarmed')
log('DSH| abp=%s target=%s' % (abp, abp.get_editor_property('target_skeleton') if abp else None))
if abp:
    unreal.BlueprintEditorLibrary.compile_blueprint(abp)
    unreal.EditorAssetLibrary.save_loaded_asset(abp, False)
    log('DSH| abp compiled')
