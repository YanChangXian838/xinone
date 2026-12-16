import unreal, time

log = unreal.log
rtg = unreal.load_asset('/Game/DaoRu/RTG_Clean')
c = unreal.IKRetargeterController.get_controller(rtg)
for i in range(c.get_num_retarget_ops()):
    if 'Pelvis' in str(c.get_op_name(i)):
        opc = c.get_op_controller(i)
        st = opc.get_settings()
        st.set_editor_property('floor_constraint_weight', 1.0)
        opc.set_settings(st)
        log('DSH| floor constraint = 1.0')
unreal.EditorAssetLibrary.save_loaded_asset(rtg, False)

abp_data = unreal.EditorAssetLibrary.find_asset_data('/Game/Characters/Mannequins/Anims/Unarmed/ABP_Unarmed')
src = unreal.load_asset('/Game/Characters/Mannequins/Meshes/SKM_Manny_Simple')
tgt = unreal.load_asset('/Game/DaoRu/model/8k。短发mixamo_')
t0 = time.time()
res = unreal.IKRetargetBatchOperation.duplicate_and_retarget(
    assets_to_retarget=[abp_data], source_mesh=src, target_mesh=tgt,
    ik_retarget_asset=rtg, target_path='/Game/DaoRu/Final4',
    include_referenced_assets=True, overwrite_existing_files=False)
log('DSH| baked %d in %.1fs' % (len(res), time.time() - t0))
abp = unreal.load_asset('/Game/DaoRu/Final4/ABP_Unarmed')
if abp:
    unreal.BlueprintEditorLibrary.compile_blueprint(abp)
    unreal.EditorAssetLibrary.save_loaded_asset(abp, False)
    log('DSH| abp ok')
