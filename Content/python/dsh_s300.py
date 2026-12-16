import unreal

log = unreal.log
bp_player_path = '/Game/DaoRu/BP_Player'
bp_player = unreal.load_asset(bp_player_path)
cls = unreal.load_class(None, bp_player_path + '.BP_Player_C')
cdo = unreal.get_default_object(cls)
for comp in cdo.get_components_by_class(unreal.CharacterMovementComponent):
    old = comp.get_editor_property('max_walk_speed')
    comp.set_editor_property('max_walk_speed', 300.0)
    log('DSH| max_walk_speed %s -> %s' % (old, comp.get_editor_property('max_walk_speed')))
unreal.BlueprintEditorLibrary.compile_blueprint(bp_player)
log('DSH| saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(bp_player, False))
