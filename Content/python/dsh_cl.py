import unreal, time

log = unreal.log
path = '/Game/DaoRu/RTG_Clean'
if unreal.EditorAssetLibrary.does_asset_exist(path):
    unreal.EditorAssetLibrary.delete_asset(path)
tools = unreal.AssetToolsHelpers.get_asset_tools()
factory = unreal.IKRetargetFactory()
rtg = tools.create_asset('RTG_Clean', '/Game/DaoRu', unreal.IKRetargeter, factory)
log('DSH| created rtg=%s' % rtg)

ik_manny = unreal.load_asset('/Game/DaoRu/Retarget/IK_Manny')
ik_link = unreal.load_asset('/Game/DaoRu/IK-Link')
c = unreal.IKRetargeterController.get_controller(rtg)
c.set_ik_rig(unreal.RetargetSourceOrTarget.SOURCE, ik_manny)
c.set_ik_rig(unreal.RetargetSourceOrTarget.TARGET, ik_link)
c.add_default_ops()
c.auto_map_chains(unreal.AutoMapChainType.EXACT, True)
for i in range(c.get_num_retarget_ops()):
    if 'FK' not in str(c.get_op_name(i)):
        continue
    opc = c.get_op_controller(i)
    st = opc.get_settings()
    for ch in st.get_editor_property('chains_to_retarget'):
        ch.set_editor_property('rotation_mode', unreal.FKChainRotationMode.ONE_TO_ONE)
    opc.set_settings(st)
log('DSH| ops=%d' % c.get_num_retarget_ops())
unreal.EditorAssetLibrary.save_loaded_asset(rtg, False)

abp_data = unreal.EditorAssetLibrary.find_asset_data('/Game/Characters/Mannequins/Anims/Unarmed/ABP_Unarmed')
src = unreal.load_asset('/Game/Characters/Mannequins/Meshes/SKM_Manny_Simple')
tgt = unreal.load_asset('/Game/DaoRu/model/8k。短发mixamo_')
t0 = time.time()
res = unreal.IKRetargetBatchOperation.duplicate_and_retarget(
    assets_to_retarget=[abp_data], source_mesh=src, target_mesh=tgt,
    ik_retarget_asset=rtg, target_path='/Game/DaoRu/Retargeted2',
    include_referenced_assets=True, overwrite_existing_files=False)
log('DSH| baked %d in %.1fs' % (len(res), time.time() - t0))
abp = unreal.load_asset('/Game/DaoRu/Retargeted2/ABP_Unarmed')
if abp:
    unreal.BlueprintEditorLibrary.compile_blueprint(abp)
    unreal.EditorAssetLibrary.save_loaded_asset(abp, False)
    log('DSH| abp ok target=%s' % abp.get_editor_property('target_skeleton'))
