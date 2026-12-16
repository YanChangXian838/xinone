import unreal, time

log = unreal.log
rtg = unreal.load_asset('/Game/DaoRu/RGT-Link')
c = unreal.IKRetargeterController.get_controller(rtg)
pose = c.get_current_retarget_pose(unreal.RetargetSourceOrTarget.TARGET)
offs = pose.get_editor_property('bone_rotation_offsets')
big = []
for k, v in offs.items():
    mag = abs(v.x) + abs(v.y) + abs(v.z) + abs(v.w - 1.0)
    if mag > 0.01:
        big.append((str(k), mag, (v.x, v.y, v.z, v.w)))
big.sort(key=lambda t: -t[1])
log('DSH| nonzero=%d of %d; top:' % (len(big), len(offs)))
for b in big[:10]:
    log('DSH|   %s mag=%.3f quat=%s' % (b[0], b[1], b[2]))

ident = unreal.Quat(0.0, 0.0, 0.0, 1.0)
fixed = 0
for k in offs.keys():
    try:
        c.set_rotation_offset_for_retarget_pose_bone(str(k), ident, unreal.RetargetSourceOrTarget.TARGET)
        fixed += 1
    except Exception as e:
        log('DSH| set err %s %s' % (k, str(e)[:80]))
log('DSH| identity-set=%d' % fixed)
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
