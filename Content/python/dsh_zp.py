import unreal

log = unreal.log
mesh = unreal.load_object(None, '/Game/DaoRu/BP_Player.Default__BP_Player_C:CharacterMesh0')
log('DSH| mesh comp=%s' % mesh)
mesh.set_editor_property('skeletal_mesh_asset', unreal.load_asset('/Game/DaoRu/zhafanv/zhafaIdle'))
mesh.set_editor_property('anim_class', unreal.load_class(None, '/Game/DaoRu/Zhafa/ABP_Unarmed.ABP_Unarmed_C'))
mesh.set_editor_property('animation_mode', unreal.AnimationMode.ANIMATION_BLUEPRINT)
mesh.set_editor_property('relative_location', unreal.Vector(0.0, 0.0, -2.5))
mesh.set_editor_property('relative_scale3d', unreal.Vector(1.75, 1.75, 1.75))
mesh.set_editor_property('relative_rotation', unreal.Rotator(0.0, 0.0, 270.0))
log('DSH| set mesh=%s anim=%s' % (mesh.get_editor_property('skeletal_mesh_asset'), mesh.get_editor_property('anim_class')))
bp = unreal.load_asset('/Game/DaoRu/BP_Player')
unreal.BlueprintEditorLibrary.compile_blueprint(bp)
unreal.EditorAssetLibrary.save_loaded_asset(bp, False)
log('DSH| saved')
