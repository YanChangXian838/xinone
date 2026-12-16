import unreal

log = unreal.log
idle_sk = unreal.load_asset('/Game/DaoRu/zhafanv/zhafaIdle_Skeleton')
for p in ['/Game/DaoRu/zhafanv/zhafawalkingandlde_Skeleton', '/Game/DaoRu/zhafanv/zhafaJumping_Skeleton']:
    sk = unreal.load_asset(p)
    try:
        idle_sk.add_compatible_skeleton(sk)
        log('DSH| added %s' % p)
    except Exception as e:
        log('DSH| add err %s' % str(e)[:150])
log('DSH| compat now=%s' % idle_sk.get_editor_property('compatible_skeletons'))
idle_sk.recompile_reference_skeleton()
unreal.EditorAssetLibrary.save_loaded_asset(idle_sk, False)

# 用原始 walking 做单节点测试
mesh = unreal.load_object(None, '/Game/DaoRu/BP_Player.Default__BP_Player_C:CharacterMesh0')
mesh.set_editor_property('animation_mode', unreal.AnimationMode.ANIMATION_SINGLE_NODE)
data = mesh.get_editor_property('animation_data')
data.set_editor_property('anim_to_play', unreal.load_asset('/Game/DaoRu/zhafanv/zhafawalkingandlde_Anim'))
data.set_editor_property('saved_play_rate', 1.0)
data.set_editor_property('saved_looping', True)
mesh.set_editor_property('animation_data', data)
bp = unreal.load_asset('/Game/DaoRu/BP_Player')
unreal.BlueprintEditorLibrary.compile_blueprint(bp)
unreal.EditorAssetLibrary.save_loaded_asset(bp, False)
log('DSH| single-node original walk set')
