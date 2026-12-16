import unreal

log = unreal.log
p = '/Game/DaoRu/Nan/ABP_Unarmed.ABP_Unarmed:AnimGraph.AnimGraphNode_StateMachine_0'
sm = unreal.load_object(None, p)
log('DSH| sm=%s' % sm)
g = None
if sm:
    for prop in ['state_machine_graph', 'StateMachineGraph']:
        try:
            g = sm.get_editor_property(prop)
            log('DSH| graph via %s -> %s' % (prop, g))
            break
        except Exception as e:
            log('DSH| %s err %s' % (prop, str(e)[:80]))
if g:
    nodes = g.get_editor_property('nodes')
    log('DSH| nodes=%d' % len(nodes))
    for n in nodes:
        log('DSH|  %s %s' % (n.get_class().get_name(), n.get_name()))
        try:
            sub = n.get_editor_property('bound_graph')
            if sub:
                sn = sub.get_editor_property('nodes')
                log('DSH|    sub=%d' % len(sn))
                for s in sn:
                    log('DSH|      %s %s' % (s.get_class().get_name(), s.get_name()))
                    try:
                        nd = s.get_editor_property('node')
                        a = nd.get_editor_property('sequence')
                        log('DSH|        seq=%s' % (a.get_name() if a else None))
                    except Exception:
                        pass
        except Exception as e:
            log('DSH|    sub err %s' % str(e)[:60])
