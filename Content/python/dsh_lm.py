import unreal

log = unreal.log
p = '/Game/DaoRu/BP_Player'
bp = unreal.load_asset(p)
cls = unreal.load_class(None, p + '.BP_Player_C')
cdo = unreal.get_default_object(cls)
mesh = cdo.get_editor_property('mesh')
loc = mesh.get_editor_property('relative_location')
log('DSH| before z=%.2f' % loc.z)
mesh.set_editor_property('relative_location', unreal.Vector(loc.x, loc.y, -96.0))
unreal.BlueprintEditorLibrary.compile_blueprint(bp)
log('DSH| after z=%.2f saved=%s' % (mesh.get_editor_property('relative_location').z,
                                    unreal.EditorAssetLibrary.save_loaded_asset(bp, False)))
