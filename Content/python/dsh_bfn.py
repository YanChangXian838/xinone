import unreal

log = unreal.log
base = '/Game/DaoRu/BP_Player.BP_Player:EventGraph.'
for i in [16, 23]:
    n = unreal.load_object(None, base + 'K2Node_CallFunction_%d' % i)
    log('DSH| node %d = %s' % (i, n))
    if n:
        try:
            fr = n.get_editor_property('function_reference')
            log('DSH|   member=%s class=%s' % (fr.get_editor_property('member_name'), fr.get_editor_property('member_parent')))
        except Exception as e:
            log('DSH|   err %s' % str(e)[:100])
