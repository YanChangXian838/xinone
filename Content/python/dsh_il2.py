import unreal

log = unreal.log
bp = '/Game/DaoRu/Retargeted3/ABP_Unarmed.ABP_Unarmed'
node_path = bp + ':AnimGraph.AnimGraphNode_StateMachine_0.Locomotion.AnimStateNode_1.Idle.AnimGraphNode_SequencePlayer_1'
obj = unreal.load_object(None, node_path)
log('DSH| node=%s' % obj)
land = unreal.load_asset('/Game/DaoRu/Retargeted3/MM_Land')
log('DSH| land=%s len=%.2f' % (land, land.get_play_length()))
try:
    obj.set_editor_property('sequence', land)
    log('DSH| sequence set ok -> %s' % obj.get_editor_property('sequence'))
except Exception as e:
    log('DSH| sequence err %s' % str(e)[:200])
try:
    obj.set_editor_property('play_rate', 0.25)
    log('DSH| play_rate=%s' % obj.get_editor_property('play_rate'))
except Exception as e:
    log('DSH| rate err %s' % str(e)[:150])
bp_asset = unreal.load_asset(bp)
unreal.BlueprintEditorLibrary.compile_blueprint(bp_asset)
log('DSH| compiled, saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(bp_asset, False))
