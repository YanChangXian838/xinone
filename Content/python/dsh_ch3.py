import unreal

log = unreal.log
rtg = unreal.load_asset('/Game/DaoRu/RTG_Clean')
c = unreal.IKRetargeterController.get_controller(rtg)
for i in range(c.get_num_retarget_ops()):
    if 'FK' not in str(c.get_op_name(i)):
        continue
    opc = c.get_op_controller(i)
    st = opc.get_settings()
    for ch in st.get_editor_property('chains_to_retarget'):
        txt = ch.export_text()
        if 'Arm' in txt or 'Clavicle' in txt or 'Leg' in txt:
            log('DSH| %s' % txt.replace('\n', ' | ')[:400])
