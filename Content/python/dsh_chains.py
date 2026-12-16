import unreal

log = unreal.log
ik_link = unreal.load_asset('/Game/DaoRu/IK-Link')
c = unreal.IKRigController.get_controller(ik_link)
log('DSH| before chains=%d root=%s' % (len(c.get_retarget_chains()), c.get_retarget_root()))
try:
    ok = c.apply_auto_generated_retarget_definition()
    log('DSH| auto definition=%s' % ok)
except Exception as e:
    log('DSH| auto err %s' % str(e)[:200])
chains = c.get_retarget_chains()
log('DSH| after chains=%d' % len(chains))
log('DSH| names=%s' % [str(x.chain_name) for x in chains])
unreal.EditorAssetLibrary.save_loaded_asset(ik_link, False)
log('DSH| saved ik_link')
