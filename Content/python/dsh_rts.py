import unreal

log = unreal.log
rt = unreal.load_asset('/Game/UI/RT_CharPreview')
rt.set_editor_property('size_x', 768)
rt.set_editor_property('size_y', 1024)
unreal.EditorAssetLibrary.save_loaded_asset(rt, False)
log('DSH| rt size %sx%s' % (rt.get_editor_property('size_x'), rt.get_editor_property('size_y')))
