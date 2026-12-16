import unreal

log = unreal.log
rtg = unreal.load_asset('/Game/DaoRu/RTG_Clean')
c = unreal.IKRetargeterController.get_controller(rtg)
for i in range(c.get_num_retarget_ops()):
    name = str(c.get_op_name(i))
    if 'FK' not in name:
        continue
    opc = c.get_op_controller(i)
    st = opc.get_settings()
    chains = st.get_editor_property('chains_to_retarget')
    log('DSH| op %d %s chains=%d' % (i, name, len(chains)))
    for ch in chains:
        try:
            log('DSH|   %s -> %s mode=%s rotA=%s' % (
                ch.get_editor_property('target_chain_name'),
                ch.get_editor_property('source_chain_name'),
                ch.get_editor_property('rotation_mode'),
                ch.get_editor_property('rotation_alpha')))
        except Exception as e:
            log('DSH|   err %s' % str(e)[:120])
