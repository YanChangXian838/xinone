import unreal

log = unreal.log
base = '/Game/DaoRu/Nan/ABP_Unarmed.ABP_Unarmed:AnimGraph.AnimGraphNode_StateMachine_0.Locomotion.'
states = ['Idle', 'Jump', 'Fall', 'Land', 'Walk_Run', 'WalkRun', 'InAir', 'JumpStart', 'JumpApex', 'LandLight', 'ToIdle', 'Loop']
found = []
for si in range(0, 8):
    for st in states:
        for kind in ['AnimGraphNode_SequencePlayer', 'AnimGraphNode_BlendSpacePlayer', 'AnimGraphNode_BlendSpaceEvaluator']:
            for ni in range(0, 6):
                p = base + 'AnimStateNode_%d.%s.%s_%d' % (si, st, kind, ni)
                o = unreal.load_object(None, p)
                if o:
                    name = '?'
                    try:
                        node = o.get_editor_property('node')
                        a = node.get_editor_property('sequence') if 'Sequence' in kind else node.get_editor_property('blend_space')
                        name = a.get_name() if a else None
                    except Exception as e:
                        name = 'ERR'
                    found.append(p)
                    log('DSH| %s -> %s' % (p.split('Locomotion.')[1], name))
log('DSH| total %d' % len(found))
