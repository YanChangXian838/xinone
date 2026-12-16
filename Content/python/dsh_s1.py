import unreal, os, shutil

log = unreal.log
SRC = r'D:\UUUEEE\five\Content\DaoRu\Retarget\IK_Manny.uasset'
DST_DIR = r'D:\UUUEEE\xinone\Content\DaoRu\Retarget'
DST = os.path.join(DST_DIR, 'IK_Manny.uasset')
os.makedirs(DST_DIR, exist_ok=True)
if not os.path.exists(DST):
    shutil.copy2(SRC, DST)
log('DSH| copied IK_Manny exists=%s' % os.path.exists(DST))

ar = unreal.AssetRegistryHelpers.get_asset_registry()
try:
    ar.scan_paths_synchronous(['/Game/DaoRu/Retarget'], True)
except Exception as e:
    log('DSH| scan err %s' % str(e)[:120])

ik_manny = unreal.load_asset('/Game/DaoRu/Retarget/IK_Manny')
log('DSH| ik_manny=%s' % ik_manny)
if ik_manny:
    ctrl = unreal.IKRigController.get_controller(ik_manny)
    log('DSH| manny chains=%d root=%s' % (len(ctrl.get_retarget_chains()), ctrl.get_retarget_root()))
    unreal.EditorAssetLibrary.save_loaded_asset(ik_manny, False)
