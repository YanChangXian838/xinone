import unreal

log = unreal.log
mesh = unreal.load_object(None, '/Game/DaoRu/BP_Player.Default__BP_Player_C:CharacterMesh0')
mesh.set_editor_property('skeletal_mesh_asset', unreal.load_asset('/Game/DaoRu/nan/nanIdle'))
mesh.set_editor_property('animation_mode', unreal.AnimationMode.ANIMATION_BLUEPRINT)
mesh.set_editor_property('anim_class', unreal.load_class(None, '/Game/DaoRu/Nan/ABP_Unarmed.ABP_Unarmed_C'))
mesh.set_editor_property('relative_location', unreal.Vector(0.0, 0.0, -2.5))
mesh.set_editor_property('relative_rotation', unreal.Rotator(0.0, 0.0, 0.0))
mesh.set_editor_property('relative_scale3d', unreal.Vector(1.75, 1.75, 1.75))
log('DSH| mesh=%s anim=%s' % (mesh.get_editor_property('skeletal_mesh_asset'), mesh.get_editor_property('anim_class')))
bp = unreal.load_asset('/Game/DaoRu/BP_Player')
unreal.BlueprintEditorLibrary.compile_blueprint(bp)
unreal.EditorAssetLibrary.save_loaded_asset(bp, False)
log('DSH| bp saved')

# 混合空间指回原始动画
bs = unreal.load_asset('/Game/DaoRu/Nan/BS_Idle_Walk_Run')
if bs:
    idle = unreal.load_asset('/Game/DaoRu/nan/nanIdle_Anim')
    walk = unreal.load_asset('/Game/DaoRu/nan/nanWalking_Anim')
    samples = bs.get_editor_property('sample_data')
    out = []
    n = 0
    for s in samples:
        v = s.get_editor_property('sample_value')
        if v.y >= 300:
            s.set_editor_property('animation', walk)
            n += 1
        elif v.y == 0:
            s.set_editor_property('animation', idle)
            n += 1
        out.append(s)
    bs.set_editor_property('sample_data', out)
    unreal.EditorAssetLibrary.save_loaded_asset(bs, False)
    log('DSH| bs changed=%d idle=%s walk=%s' % (n, idle, walk))
