import unreal

log = unreal.log
bp_path = '/Game/DaoRu/Retargeted5/ABP_Unarmed.ABP_Unarmed'
node_path = bp_path + ':AnimGraph.AnimGraphNode_StateMachine_0.Locomotion.AnimStateNode_1.Idle.AnimGraphNode_SequencePlayer_1'
obj = unreal.load_object(None, node_path)
inner = obj.get_editor_property('node')
land = unreal.load_asset('/Game/DaoRu/Retargeted5/MM_Land')
inner.set_editor_property('sequence', land)
inner.set_editor_property('play_rate', 1.0)
for prop in ['loop_animation', 'b_loop_animation']:
    try:
        inner.set_editor_property(prop, False)
        log('DSH| set %s=False' % prop)
        break
    except Exception as e:
        log('DSH| %s err' % prop)
obj.set_editor_property('node', inner)
log('DSH| node text: %s' % obj.get_editor_property('node').export_text().replace('\n', ' | ')[:300])
bp = unreal.load_asset(bp_path)
unreal.BlueprintEditorLibrary.compile_blueprint(bp)
unreal.EditorAssetLibrary.save_loaded_asset(bp, False)

bp_player_path = '/Game/DaoRu/BP_Player'
bp_player = unreal.load_asset(bp_player_path)
cls = unreal.load_class(None, bp_player_path + '.BP_Player_C')
cdo = unreal.get_default_object(cls)
for comp in cdo.get_components_by_class(unreal.CharacterMovementComponent):
    comp.set_editor_property('max_walk_speed', 200.0)
unreal.BlueprintEditorLibrary.compile_blueprint(bp_player)
log('DSH| bp saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(bp_player, False))
