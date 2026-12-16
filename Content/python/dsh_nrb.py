import unreal, time

log = unreal.log
rtg = unreal.load_asset('/Game/DaoRu/RTG_Clean')
src = unreal.load_asset('/Game/Characters/Mannequins/Meshes/SKM_Manny_Simple')
tgt = unreal.load_asset('/Game/DaoRu/nan/nanIdle')
abp_data = unreal.EditorAssetLibrary.find_asset_data('/Game/Characters/Mannequins/Anims/Unarmed/ABP_Unarmed')
t0 = time.time()
try:
    res = unreal.IKRetargetBatchOperation.duplicate_and_retarget(
        assets_to_retarget=[abp_data], source_mesh=src, target_mesh=tgt,
        ik_retarget_asset=rtg, target_path='/Game/DaoRu/Nan',
        include_referenced_assets=True, overwrite_existing_files=True)
    log('DSH| rebaked %d in %.1fs' % (len(res), time.time() - t0))
except Exception as e:
    log('DSH| err %s' % str(e)[:250])
abp = unreal.load_asset('/Game/DaoRu/Nan/ABP_Unarmed')
log('DSH| abp=%s' % abp)
if abp:
    try:
        unreal.BlueprintEditorLibrary.compile_blueprint(abp)
        log('DSH| compile ok')
    except Exception as e:
        log('DSH| compile err %s' % str(e)[:200])
