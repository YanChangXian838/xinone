import unreal, json

log = unreal.log
base = '/Game/DaoRu/Zhafa/ABP_Unarmed.ABP_Unarmed:AnimGraph.'
cands = [
    'AnimGraphNode_StateMachine_0.Locomotion.AnimStateNode_1.Idle.AnimGraphNode_SequencePlayer_1',
    'AnimGraphNode_StateMachine_1.Locomotion.AnimStateNode_1.Idle.AnimGraphNode_SequencePlayer_1',
    'AnimGraphNode_StateMachine_0.Locomotion.AnimStateNode_1.Idle.AnimGraphNode_SequencePlayer_0',
    'AnimGraphNode_StateMachine_1.Locomotion.AnimStateNode_1.Idle.AnimGraphNode_SequencePlayer_0',
]
for cand in cands:
    obj = unreal.load_object(None, base + cand)
    log('DSH| %s -> %s' % (cand, obj))
