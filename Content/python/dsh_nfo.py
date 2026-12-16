import unreal

log = unreal.log
mesh = unreal.load_object(None, '/Game/DaoRu/BP_Player.Default__BP_Player_C:CharacterMesh0')
mesh.set_editor_property('relative_location', unreal.Vector(0.0, 0.0, -90.0))
mesh.set_editor_property('relative_rotation', unreal.Rotator(0.0, 0.0, 270.0))
mesh.set_editor_property('relative_scale3d', unreal.Vector(1.75, 1.75, 1.75))
bp = unreal.load_asset('/Game/DaoRu/BP_Player')
unreal.BlueprintEditorLibrary.compile_blueprint(bp)
unreal.EditorAssetLibrary.save_loaded_asset(bp, False)
log('DSH| z=-90 yaw=270 saved')
