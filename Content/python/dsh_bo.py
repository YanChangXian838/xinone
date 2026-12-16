import unreal

log = unreal.log
bs = unreal.load_asset('/Game/DaoRu/Zhafa/BS_Idle_Walk_Run')
walk = unreal.load_asset('/Game/DaoRu/zhafanv/zhafawalkingandlde_Anim')
idle = unreal.load_asset('/Game/DaoRu/zhafanv/zhafaIdle_Anim')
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
log('DSH| bs changed=%d (original anims)' % changed)

mesh = unreal.load_object(None, '/Game/DaoRu/BP_Player.Default__BP_Player_C:CharacterMesh0')
mesh.set_editor_property('animation_mode', unreal.AnimationMode.ANIMATION_BLUEPRINT)
mesh.set_editor_property('anim_class', unreal.load_class(None, '/Game/DaoRu/Zhafa/ABP_Unarmed.ABP_Unarmed_C'))
bp = unreal.load_asset('/Game/DaoRu/BP_Player')
unreal.BlueprintEditorLibrary.compile_blueprint(bp)
unreal.EditorAssetLibrary.save_loaded_asset(bp, False)
log('DSH| bp restored to anim blueprint')
