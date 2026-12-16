import unreal

log = unreal.log
node = unreal.load_object(None, '/Game/DaoRu/Zhafa/ABP_Unarmed.ABP_Unarmed:AnimGraph.AnimGraphNode_StateMachine_0.Locomotion.AnimStateNode_1.Idle.AnimGraphNode_SequencePlayer_1')
if node:
    d = node.get_editor_property('node')
    log('DSH| idle seq=%s rate=%s loop=%s' % (d.get_editor_property('sequence'),
                                              d.get_editor_property('play_rate'),
                                              d.get_editor_property('b_loop_animation')))
else:
    log('DSH| node missing')
