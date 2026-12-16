import unreal

log = unreal.log
bp_player_path = '/Game/DaoRu/BP_Player'
bp_player = unreal.load_asset(bp_player_path)
cls = unreal.load_class(None, bp_player_path + '.BP_Player_C')
cdo = unreal.get_default_object(cls)
for comp in cdo.get_components_by_class(unreal.CharacterMovementComponent):
    log('DSH| before accel=%s brake=%s walk=%s' % (comp.get_editor_property('max_acceleration'),
                                                    comp.get_editor_property('braking_deceleration'),
                                                    comp.get_editor_property('max_walk_speed')))
    comp.set_editor_property('max_acceleration', 20000.0)
    comp.set_editor_property('braking_deceleration', 20000.0)
    comp.set_editor_property('max_walk_speed', 300.0)
    log('DSH| after accel=%s brake=%s' % (comp.get_editor_property('max_acceleration'),
                                          comp.get_editor_property('braking_deceleration')))
unreal.BlueprintEditorLibrary.compile_blueprint(bp_player)
log('DSH| saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(bp_player, False))
