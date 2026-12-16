import unreal

log = unreal.log
bs = unreal.load_asset('/Game/DaoRu/Nan/BS_Idle_Walk_Run')
idle = unreal.load_asset('/Game/DaoRu/nan/nanIdle_Anim')
walk = unreal.load_asset('/Game/DaoRu/nan/nanWalking_Anim')
samples = bs.get_editor_property('sample_data')
out = []
changed = 0
for s in samples:
    val = s.get_editor_property('sample_value')
    if val.y >= 300:
        s.set_editor_property('animation', walk)
        changed += 1
    elif val.y == 0:
        s.set_editor_property('animation', idle)
        changed += 1
    out.append(s)
bs.set_editor_property('sample_data', out)
unreal.EditorAssetLibrary.save_loaded_asset(bs, False)
log('DSH| bs changed=%d' % changed)

mesh = unreal.load_object(None, '/Game/DaoRu/BP_Player.Default__BP_Player_C:CharacterMesh0')
mesh.set_editor_property('skeletal_mesh_asset', unreal.load_asset('/Game/DaoRu/nan/nanIdle'))
mesh.set_editor_property('anim_class', unreal.load_class(None, '/Game/DaoRu/Nan/ABP_Unarmed.ABP_Unarmed_C'))
mesh.set_editor_property('animation_mode', unreal.AnimationMode.ANIMATION_BLUEPRINT)
mesh.set_editor_property('relative_location', unreal.Vector(0.0, 0.0, -90.0))
mesh.set_editor_property('relative_scale3d', unreal.Vector(1.75, 1.75, 1.75))
mesh.set_editor_property('relative_rotation', unreal.Rotator(0.0, 0.0, 270.0))
bp = unreal.load_asset('/Game/DaoRu/BP_Player')
unreal.BlueprintEditorLibrary.compile_blueprint(bp)
unreal.EditorAssetLibrary.save_loaded_asset(bp, False)
log('DSH| bp mesh=%s anim=%s' % (mesh.get_editor_property('skeletal_mesh_asset'), mesh.get_editor_property('anim_class')))
