import unreal, time

log = unreal.log
rtg = unreal.load_asset('/Game/DaoRu/RGT-Link')
c = unreal.IKRetargeterController.get_controller(rtg)
pose = c.get_current_retarget_pose(unreal.RetargetSourceOrTarget.TARGET)
log('DSH| target pose=%s' % c.get_current_retarget_pose_name(unreal.RetargetSourceOrTarget.TARGET))
offs = pose.get_editor_property('bone_rotation_offsets')
names = list(offs.keys())
log('DSH| bones in pose=%d' % len(names))
try:
    c.reset_retarget_pose(pose, names, unreal.RetargetSourceOrTarget.TARGET)
    log('DSH| reset done')
except Exception as e:
    log('DSH| reset err %s' % str(e)[:200])
log('DSH| root offset=%s' % c.get_root_offset_in_retarget_pose(unreal.RetargetSourceOrTarget.TARGET))
unreal.EditorAssetLibrary.save_loaded_asset(rtg, False)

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
