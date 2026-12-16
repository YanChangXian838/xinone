import unreal

log = unreal.log
bs = unreal.load_asset('/Game/DaoRu/Final/BS_Idle_Walk_Run')
params = bs.get_editor_property('blend_parameters')
log('DSH| before: %s' % params[1].export_text().replace('\n', ' | ')[:160])
p = params[1]
p.set_editor_property('min', 300.0)
params[1] = p
bs.set_editor_property('blend_parameters', params)
after = bs.get_editor_property('blend_parameters')
log('DSH| after: %s' % after[1].export_text().replace('\n', ' | ')[:160])
log('DSH| saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(bs, False))
