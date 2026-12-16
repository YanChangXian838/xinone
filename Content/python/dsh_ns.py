import unreal, time

log = unreal.log
folder = '/Game/DaoRu/nan'
idle_sk = unreal.load_asset(folder + '/nanIdle_Skeleton')
for n in ['nanWalking_Skeleton', 'nanJumping_Skeleton', 'nanAction_Idle_To_Standing_Idle_Skeleton']:
    sk = unreal.load_asset('%s/%s' % (folder, n))
    if sk:
        try:
            idle_sk.add_compatible_skeleton(sk)
            log('DSH| compat += %s' % n)
        except Exception as e:
            log('DSH| compat err %s: %s' % (n, str(e)[:100]))
idle_sk.recompile_reference_skeleton()
unreal.EditorAssetLibrary.save_loaded_asset(idle_sk, False)
log('DSH| compat=%s' % idle_sk.get_editor_property('compatible_skeletons'))

# 用小白人动画蓝图重定向出结构到 nan 骨架
rtg = unreal.load_asset('/Game/DaoRu/RTG_Clean')
src = unreal.load_asset('/Game/Characters/Mannequins/Meshes/SKM_Manny_Simple')
tgt = unreal.load_asset(folder + '/nanIdle')
abp_data = unreal.EditorAssetLibrary.find_asset_data('/Game/Characters/Mannequins/Anims/Unarmed/ABP_Unarmed')
t0 = time.time()
res = unreal.IKRetargetBatchOperation.duplicate_and_retarget(
    assets_to_retarget=[abp_data], source_mesh=src, target_mesh=tgt,
    ik_retarget_asset=rtg, target_path='/Game/DaoRu/Nan',
    include_referenced_assets=True, overwrite_existing_files=False)
log('DSH| baked %d in %.1fs' % (len(res), time.time() - t0))
abp = unreal.load_asset('/Game/DaoRu/Nan/ABP_Unarmed')
log('DSH| abp=%s skeleton=%s' % (abp, abp.get_editor_property('target_skeleton') if abp else None))
if abp:
    unreal.BlueprintEditorLibrary.compile_blueprint(abp)
    unreal.EditorAssetLibrary.save_loaded_asset(abp, False)
