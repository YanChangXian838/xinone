import unreal, time

log = unreal.log
abp_data = unreal.EditorAssetLibrary.find_asset_data('/Game/Characters/Mannequins/Anims/Unarmed/ABP_Unarmed')
src = unreal.load_asset('/Game/Characters/Mannequins/Meshes/SKM_Manny_Simple')
tgt = unreal.load_asset('/Game/DaoRu/model/8k。短发mixamo_')
rtg = unreal.load_asset('/Game/DaoRu/RGT-Link')
log('DSH| src=%s tgt=%s rtg=%s' % (src, tgt, rtg))

t0 = time.time()
try:
    res = unreal.IKRetargetBatchOperation.duplicate_and_retarget(
        assets_to_retarget=[abp_data], source_mesh=src, target_mesh=tgt,
        ik_retarget_asset=rtg, target_path='/Game/DaoRu/Retargeted',
        include_referenced_assets=True, overwrite_existing_files=False)
    log('DSH| retarget %.1fs assets=%d' % (time.time() - t0, len(res)))
    for a in res[:6]:
        log('DSH|  %s' % a.package_name)
except Exception as e:
    log('DSH| ERR %s' % str(e)[:600])

abp = unreal.load_asset('/Game/DaoRu/Retargeted/ABP_Unarmed')
if abp:
    try:
        unreal.BlueprintEditorLibrary.compile_blueprint(abp)
        log('DSH| abp compiled, target skeleton=%s' % abp.get_editor_property('target_skeleton'))
    except Exception as e:
        log('DSH| compile err %s' % str(e)[:150])
    unreal.EditorAssetLibrary.save_loaded_asset(abp, False)

paths = unreal.EditorAssetLibrary.list_assets('/Game/DaoRu/Retargeted', recursive=True, include_folder=False)
n = 0
for p in paths:
    if unreal.EditorAssetLibrary.save_asset(p, only_if_is_dirty=False):
        n += 1
log('DSH| saved %d/%d' % (n, len(paths)))
