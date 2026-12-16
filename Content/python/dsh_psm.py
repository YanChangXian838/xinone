import unreal

log = unreal.log
base = '/Game/DaoRu/Zhafa/ABP_Unarmed.ABP_Unarmed:AnimGraph.AnimGraphNode_StateMachine_1.Locomotion.'
states = ['Idle', 'Jump', 'Fall', 'Land', 'Walk_Run', 'WalkRun', 'Run', 'Locomotion', 'InAir']
found = []
for si in range(0, 6):
    for st in states:
        for kind in ['AnimGraphNode_SequencePlayer', 'AnimGraphNode_BlendSpacePlayer']:
            for ni in range(0, 3):
                p = base + 'AnimStateNode_%d.%s.%s_%d' % (si, st, kind, ni)
                o = unreal.load_object(None, p)
                if o:
                    found.append(p)
for f in found:
    log('DSH| FOUND %s' % f.split(':')[-1])
log('DSH| total %d' % len(found))
