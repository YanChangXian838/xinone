import unreal, time

log = unreal.log
folder = '/Game/DaoRu/nan'
idle_sk = unreal.load_asset(folder + '/nanIdle_Skeleton')
log('DSH| compat=%s' % idle_sk.get_editor_property('compatible_skeletons'))
unreal.EditorAssetLibrary.save_loaded_asset(idle_sk, False)

rtg = unreal.load_asset('/Game/DaoRu/RTG_Clean')
src = unreal.load_asset('/Game/Characters/Mannequins/Meshes/SKM_Manny_Simple')
tgt = unreal.load_asset(folder + '/nanIdle')
abp_data = unreal.EditorAssetLibrary.find_asset_data('/Game/Characters/Mannequins/Anims/Unarmed/ABP_Unarmed')
t0 = time.time()
try:
    res = unreal.IKRetargetBatchOperation.duplicate_and_retarget(
        assets_to_retarget=[abp_data], source_mesh=src, target_mesh=tgt,
        ik_retarget_asset=rtg, target_path='/Game/DaoRu/Nan',
        include_referenced_assets=True, overwrite_existing_files=False)
    log('DSH| baked %d in %.1fs' % (len(res), time.time() - t0))
except Exception as e:
    log('DSH| retarget err %s' % str(e)[:250])
abp = unreal.load_asset('/Game/DaoRu/Nan/ABP_Unarmed')
log('DSH| abp=%s skeleton=%s' % (abp, abp.get_editor_property('target_skeleton') if abp else None))
if abp:
    unreal.BlueprintEditorLibrary.compile_blueprint(abp)
    unreal.EditorAssetLibrary.save_loaded_asset(abp, False)
