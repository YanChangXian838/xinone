import unreal

log = unreal.log
abp = unreal.load_asset('/Game/DaoRu/Nan/ABP_Unarmed')
log('DSH| abp=%s' % abp)
g = None
for prop in ['anim_graph', 'AnimGraph']:
    try:
        g = abp.get_editor_property(prop)
        log('DSH| graph prop=%s -> %s' % (prop, g))
        break
    except Exception as e:
        log('DSH| %s err %s' % (prop, str(e)[:80]))

if g:
    def walk(graph, depth=0, path=''):
        try:
            nodes = graph.get_editor_property('nodes')
        except Exception as e:
            log('DSH| nodes err %s' % str(e)[:80])
            return
        for n in nodes:
            cls = n.get_class().get_name()
            nm = n.get_name()
            extra = ''
            if 'SequencePlayer' in cls:
                try:
                    seq = n.get_editor_property('node').get_editor_property('sequence')
                    extra = ' seq=%s' % (seq.get_name() if seq else None)
                except Exception:
                    extra = ' seq=?'
            if 'StateMachine' in cls:
                try:
                    sg = n.get_editor_property('editor_node_pos_x') if False else None
                except Exception:
                    pass
                try:
                    sg = n.get_editor_property('state_machine_graph')
                    walk(sg, depth + 1, path + '/' + nm)
                except Exception as e:
                    log('DSH| sm err %s' % str(e)[:80])
            if 'AnimStateNode' in cls or 'SequencePlayer' in cls or 'BlendSpace' in cls or 'StateMachine' in cls:
                log('DSH| %s%s %s%s' % ('  ' * depth, cls, nm, extra))
    walk(g)
