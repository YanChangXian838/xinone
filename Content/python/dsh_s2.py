import unreal

log = unreal.log
rtg = unreal.load_asset('/Game/DaoRu/RGT-Link')
ik_manny = unreal.load_asset('/Game/DaoRu/Retarget/IK_Manny')
ik_link = unreal.load_asset('/Game/DaoRu/IK-Link')
log('DSH| rtg=%s ik_link=%s' % (rtg, ik_link))

c = unreal.IKRetargeterController.get_controller(rtg)
c.set_ik_rig(unreal.RetargetSourceOrTarget.SOURCE, ik_manny)
c.set_ik_rig(unreal.RetargetSourceOrTarget.TARGET, ik_link)
log('DSH| src=%s tgt=%s' % (c.get_ik_rig(unreal.RetargetSourceOrTarget.SOURCE),
                            c.get_ik_rig(unreal.RetargetSourceOrTarget.TARGET)))

n = c.get_num_retarget_ops()
log('DSH| ops=%d %s' % (n, [str(c.get_op_name(i)) for i in range(n)]))
if n == 0:
    c.add_default_ops()
    log('DSH| added ops=%d' % c.get_num_retarget_ops())

c.auto_map_chains(unreal.AutoMapChainType.EXACT, True)
log('DSH| chains mapped=%d' % len(c.get_all_chain_settings()))

changed = 0
for i in range(c.get_num_retarget_ops()):
    if 'FK' not in str(c.get_op_name(i)):
        continue
    opc = c.get_op_controller(i)
    st = opc.get_settings()
    for ch in st.get_editor_property('chains_to_retarget'):
        ch.set_editor_property('rotation_mode', unreal.FKChainRotationMode.ONE_TO_ONE)
        changed += 1
    opc.set_settings(st)
log('DSH| fk chains set=%d' % changed)

try:
    log('DSH| save rtg=%s' % unreal.EditorAssetLibrary.save_loaded_asset(rtg, False))
except Exception as e:
    log('DSH| save err %s' % str(e)[:150])
