import unreal

log = unreal.log
base = '/Game/DaoRu/Nan/ABP_Unarmed.ABP_Unarmed:AnimGraph.'
states = ['Idle', 'Jump', 'Fall', 'Land', 'Walk_Run', 'WalkRun', 'InAir', 'JumpStart', 'JumpApex', 'LandLight']
found = []
for sm in ['AnimGraphNode_StateMachine_0', 'AnimGraphNode_StateMachine_1']:
    for si in range(0, 6):
        for st in states:
            for kind in ['AnimGraphNode_SequencePlayer', 'AnimGraphNode_BlendSpacePlayer']:
                for ni in range(0, 3):
                    p = '%s%s.Locomotion.AnimStateNode_%d.%s.%s_%d' % (base, sm, si, st, kind, ni)
                    o = unreal.load_object(None, p)
                    if o:
                        seq = None
                        bs = None
                        try:
                            if kind.endswith('SequencePlayer'):
                                seq = o.get_editor_property('node').get_editor_property('sequence')
                            else:
                                bs = o.get_editor_property('node').get_editor_property('blend_space')
                        except Exception as e:
                            seq = 'ERR'
                        found.append(p)
                        log('DSH| FOUND %s.%s -> %s' % (sm.split('_')[-1], p.split('.AnimStateNode_')[1], seq or bs))
log('DSH| total %d' % len(found))
