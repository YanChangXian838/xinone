import unreal

log = unreal.log
sm = unreal.load_object(None, '/Game/DaoRu/Nan/ABP_Unarmed.ABP_Unarmed:AnimGraph.AnimGraphNode_StateMachine_0')
log('DSH| sm=%s' % sm)
props = [p for p in dir(sm) if 'graph' in p.lower() or 'state' in p.lower()]
log('DSH| props=%s' % props)
st = unreal.load_object(None, '/Game/DaoRu/Nan/ABP_Unarmed.ABP_Unarmed:AnimGraph.AnimGraphNode_StateMachine_0.Locomotion.AnimStateNode_1')
log('DSH| state=%s' % st)
if st:
    log('DSH| state props=%s' % [p for p in dir(st) if 'graph' in p.lower() or 'state' in p.lower() or 'bound' in p.lower()])
