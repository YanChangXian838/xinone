import unreal

log = unreal.log
idle_sk = unreal.load_asset('/Game/DaoRu/zhafanv/zhafaIdle_Skeleton')
walk_sk = unreal.load_asset('/Game/DaoRu/zhafanv/zhafawalkingandlde_Skeleton')
jump_sk = unreal.load_asset('/Game/DaoRu/zhafanv/zhafaJumping_Skeleton')
log('DSH| props: %s' % [p for p in dir(idle_sk) if 'compat' in p.lower()])
try:
    arr = idle_sk.get_editor_property('compatible_skeletons')
    log('DSH| before=%s' % arr)
    arr.append(unreal.SoftObjectPath('/Game/DaoRu/zhafanv/zhafawalkingandlde_Skeleton'))
    arr.append(unreal.SoftObjectPath('/Game/DaoRu/zhafanv/zhafaJumping_Skeleton'))
    idle_sk.set_editor_property('compatible_skeletons', arr)
    idle_sk.recompile_reference_skeleton()
    unreal.EditorAssetLibrary.save_loaded_asset(idle_sk, False)
    log('DSH| after=%s' % idle_sk.get_editor_property('compatible_skeletons'))
except Exception as e:
    log('DSH| err %s' % str(e)[:250])
