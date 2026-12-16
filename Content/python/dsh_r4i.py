import unreal

log = unreal.log
bp_path = '/Game/DaoRu/Retargeted4/ABP_Unarmed.ABP_Unarmed'
node_path = bp_path + ':AnimGraph.AnimGraphNode_StateMachine_0.Locomotion.AnimStateNode_1.Idle.AnimGraphNode_SequencePlayer_1'
obj = unreal.load_object(None, node_path)
inner = obj.get_editor_property('node')
log('DSH| idle seq before=%s' % inner.get_editor_property('sequence'))
land = unreal.load_asset('/Game/DaoRu/Retargeted4/MM_Land')
inner.set_editor_property('sequence', land)
inner.set_editor_property('play_rate', 0.25)
obj.set_editor_property('node', inner)
log('DSH| idle seq after=%s' % obj.get_editor_property('node').get_editor_property('sequence'))
bp = unreal.load_asset(bp_path)
unreal.BlueprintEditorLibrary.compile_blueprint(bp)
unreal.EditorAssetLibrary.save_loaded_asset(bp, False)

bp_player_path = '/Game/DaoRu/BP_Player'
bp_player = unreal.load_asset(bp_player_path)
cls = unreal.load_class(None, bp_player_path + '.BP_Player_C')
cdo = unreal.get_default_object(cls)
mesh_comp = cdo.get_editor_property('mesh')
anim_cls = unreal.load_class(None, '/Game/DaoRu/Retargeted4/ABP_Unarmed.ABP_Unarmed_C')
mesh_comp.set_editor_property('anim_class', anim_cls)
unreal.BlueprintEditorLibrary.compile_blueprint(bp_player)
log('DSH| bp saved=%s anim=%s' % (unreal.EditorAssetLibrary.save_loaded_asset(bp_player, False),
                                  unreal.get_default_object(cls).get_editor_property('mesh').get_editor_property('anim_class')))
