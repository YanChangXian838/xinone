import unreal

log = unreal.log
rtg = unreal.load_asset('/Game/DaoRu/RTG_Clean')
c = unreal.IKRetargeterController.get_controller(rtg)
for i in range(c.get_num_retarget_ops()):
    name = str(c.get_op_name(i))
    opc = c.get_op_controller(i)
    st = opc.get_settings()
    log('DSH| op %d %s | %s' % (i, name, st.export_text().replace('\n', ' ')[:220]))
