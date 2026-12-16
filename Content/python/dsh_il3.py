import unreal

log = unreal.log
bp_path = '/Game/DaoRu/Retargeted3/ABP_Unarmed.ABP_Unarmed'
node_path = bp_path + ':AnimGraph.AnimGraphNode_StateMachine_0.Locomotion.AnimStateNode_1.Idle.AnimGraphNode_SequencePlayer_1'
obj = unreal.load_object(None, node_path)
inner = obj.get_editor_property('node')
log('DSH| inner type=%s seq=%s' % (type(inner), inner.get_editor_property('sequence')))
land = unreal.load_asset('/Game/DaoRu/Retargeted3/MM_Land')
inner.set_editor_property('sequence', land)
inner.set_editor_property('play_rate', 0.25)
obj.set_editor_property('node', inner)
log('DSH| after set: %s' % obj.get_editor_property('node').get_editor_property('sequence'))
bp = unreal.load_asset(bp_path)
unreal.BlueprintEditorLibrary.compile_blueprint(bp)
log('DSH| saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(bp, False))
