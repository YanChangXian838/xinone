import unreal

log = unreal.log
bp_path = '/Game/DaoRu/Retargeted5/ABP_Unarmed.ABP_Unarmed'
node_path = bp_path + ':AnimGraph.AnimGraphNode_StateMachine_0.Locomotion.AnimStateNode_1.Idle.AnimGraphNode_SequencePlayer_1'
obj = unreal.load_object(None, node_path)
inner = obj.get_editor_property('node')
idle = unreal.load_asset('/Game/DaoRu/Retargeted5/MM_Idle')
inner.set_editor_property('sequence', idle)
inner.set_editor_property('play_rate', 1.0)
for prop in ['loop_animation', 'b_loop_animation']:
    try:
        inner.set_editor_property(prop, True)
        log('DSH| %s=True' % prop)
        break
    except Exception:
        pass
obj.set_editor_property('node', inner)
log('DSH| idle -> %s' % obj.get_editor_property('node').get_editor_property('sequence'))
bp = unreal.load_asset(bp_path)
unreal.BlueprintEditorLibrary.compile_blueprint(bp)
log('DSH| saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(bp, False))
