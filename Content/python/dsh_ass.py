import unreal

log = unreal.log
src = '/Game/DaoRu/zhafanv/zhafawalkingandlde_Anim'
dst = '/Game/DaoRu/zhafanv/WalkCopy'
idle_sk = unreal.load_asset('/Game/DaoRu/zhafanv/zhafaIdle_Skeleton')

if not unreal.EditorAssetLibrary.does_asset_exist(dst):
    ok = unreal.EditorAssetLibrary.duplicate_asset(src, dst)
    log('DSH| duplicated=%s' % ok)
dup = unreal.load_asset(dst)
log('DSH| dup=%s skeleton=%s' % (dup, dup.get_editor_property('skeleton').get_name()))
try:
    dup.set_editor_property('skeleton', idle_sk)
    log('DSH| skeleton set -> %s' % dup.get_editor_property('skeleton').get_name())
    unreal.EditorAssetLibrary.save_loaded_asset(dup, False)
except Exception as e:
    log('DSH| set err %s' % str(e)[:200])

# 也把 jump 复制一份
src2 = '/Game/DaoRu/zhafanv/zhafaJumping_Anim'
dst2 = '/Game/DaoRu/zhafanv/JumpCopy'
if not unreal.EditorAssetLibrary.does_asset_exist(dst2):
    unreal.EditorAssetLibrary.duplicate_asset(src2, dst2)
dup2 = unreal.load_asset(dst2)
try:
    dup2.set_editor_property('skeleton', idle_sk)
    unreal.EditorAssetLibrary.save_loaded_asset(dup2, False)
    log('DSH| jump skeleton -> %s' % dup2.get_editor_property('skeleton').get_name())
except Exception as e:
    log('DSH| jump set err %s' % str(e)[:200])
