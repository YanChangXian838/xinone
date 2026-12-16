import unreal

log = unreal.log
# 1) 用走路动画替换坏掉的 MM_Idle 资产（混合空间速度0采样会用到）
src = '/Game/DaoRu/Final2/MF_Unarmed_Walk_Fwd'
tmp = '/Game/DaoRu/Final2/MM_Idle_new'
old = '/Game/DaoRu/Final2/MM_Idle'
if unreal.EditorAssetLibrary.does_asset_exist(tmp):
    unreal.EditorAssetLibrary.delete_asset(tmp)
unreal.EditorAssetLibrary.duplicate_asset(src, tmp)
unreal.EditorAssetLibrary.delete_asset(old)
unreal.EditorAssetLibrary.rename_asset(tmp, old)
log('DSH| MM_Idle replaced with walk copy')

# 2) 待机节点：播 MM_Land 最后一帧（站直定格）
bp = '/Game/DaoRu/Final2/ABP_Unarmed'
node = bp + ':AnimGraph.AnimGraphNode_StateMachine_0.Locomotion.AnimStateNode_1.Idle.AnimGraphNode_SequencePlayer_1'
obj = unreal.load_object(None, node)
inner = obj.get_editor_property('node')
inner.set_editor_property('sequence', unreal.load_asset('/Game/DaoRu/Final2/MM_Land'))
inner.set_editor_property('play_rate', 0.0)
inner.set_editor_property('start_position', 0.85)
try:
    inner.set_editor_property('loop_animation', False)
except Exception:
    pass
obj.set_editor_property('node', inner)
abp = unreal.load_asset(bp)
unreal.BlueprintEditorLibrary.compile_blueprint(abp)
unreal.EditorAssetLibrary.save_loaded_asset(abp, False)

# 3) 角色蓝图指向 Final2 的动画蓝图
bp_player_path = '/Game/DaoRu/BP_Player'
bp_player = unreal.load_asset(bp_player_path)
cls = unreal.load_class(None, bp_player_path + '.BP_Player_C')
cdo = unreal.get_default_object(cls)
cdo.get_editor_property('mesh').set_editor_property('anim_class', unreal.load_class(None, '/Game/DaoRu/Final2/ABP_Unarmed.ABP_Unarmed_C'))
unreal.BlueprintEditorLibrary.compile_blueprint(bp_player)
log('DSH| bp saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(bp_player, False))
