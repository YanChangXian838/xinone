import unreal, time

log = unreal.log
rtg = unreal.load_asset('/Game/DaoRu/RTG_Clean')
c = unreal.IKRetargeterController.get_controller(rtg)
for i in range(c.get_num_retarget_ops()):
    name = str(c.get_op_name(i))
    opc = c.get_op_controller(i)
    st = opc.get_settings()
    if 'Pelvis' in name:
        st.set_editor_property('rotation_alpha', 0.7)
        opc.set_settings(st)
        log('DSH| pelvis rotation_alpha=0.7')
    elif 'FK' in name:
        for ch in st.get_editor_property('chains_to_retarget'):
            nm = str(ch.get_editor_property('target_chain_name'))
            if nm in ('Spine', 'Neck', 'Head'):
                ch.set_editor_property('rotation_alpha', 0.9)
        opc.set_settings(st)
        log('DSH| spine/neck/head alpha=0.9')
unreal.EditorAssetLibrary.save_loaded_asset(rtg, False)

abp_data = unreal.EditorAssetLibrary.find_asset_data('/Game/Characters/Mannequins/Anims/Unarmed/ABP_Unarmed')
src = unreal.load_asset('/Game/Characters/Mannequins/Meshes/SKM_Manny_Simple')
tgt = unreal.load_asset('/Game/DaoRu/model/8k。短发mixamo_')
t0 = time.time()
res = unreal.IKRetargetBatchOperation.duplicate_and_retarget(
    assets_to_retarget=[abp_data], source_mesh=src, target_mesh=tgt,
    ik_retarget_asset=rtg, target_path='/Game/DaoRu/Final3',
    include_referenced_assets=True, overwrite_existing_files=False)
log('DSH| baked %d in %.1fs' % (len(res), time.time() - t0))
abp = unreal.load_asset('/Game/DaoRu/Final3/ABP_Unarmed')
if abp:
    unreal.BlueprintEditorLibrary.compile_blueprint(abp)
    unreal.EditorAssetLibrary.save_loaded_asset(abp, False)
    log('DSH| abp ok')
