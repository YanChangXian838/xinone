import unreal, time

log = unreal.log
reg = unreal.AssetRegistryHelpers.get_asset_registry()
assets = reg.get_assets_by_path('/Game/DaoRu/Nan', recursive=True)
log('DSH| deleting %d assets' % len(assets))
for a in assets:
    p = str(a.package_name)
    try:
        unreal.EditorAssetLibrary.delete_asset(p)
    except Exception as e:
        log('DSH| del err %s' % str(e)[:80])
log('DSH| deleted')

rtg = unreal.load_asset('/Game/DaoRu/RTG_Clean')
src = unreal.load_asset('/Game/Characters/Mannequins/Meshes/SKM_Manny_Simple')
tgt = unreal.load_asset('/Game/DaoRu/nan/nanIdle')
abp_data = unreal.EditorAssetLibrary.find_asset_data('/Game/Characters/Mannequins/Anims/Unarmed/ABP_Unarmed')
t0 = time.time()
res = unreal.IKRetargetBatchOperation.duplicate_and_retarget(
    assets_to_retarget=[abp_data], source_mesh=src, target_mesh=tgt,
    ik_retarget_asset=rtg, target_path='/Game/DaoRu/Nan',
    include_referenced_assets=True, overwrite_existing_files=False)
log('DSH| baked %d in %.1fs' % (len(res), time.time() - t0))
abp = unreal.load_asset('/Game/DaoRu/Nan/ABP_Unarmed')
unreal.BlueprintEditorLibrary.compile_blueprint(abp)
log('DSH| compiled fresh abp=%s' % abp)
