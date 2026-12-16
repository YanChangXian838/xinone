import unreal

log = unreal.log
rt = unreal.load_asset('/Game/UI/RT_CharPreviewF')
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
labels = [a.get_actor_label() for a in sub.get_all_level_actors()]
log('DSH| labels has F: %s' % [l for l in labels if l.endswith('F')])

if 'PreviewCaptureF' not in labels:
    cap = sub.spawn_actor_from_class(unreal.SceneCapture2D, unreal.Vector(5000.0, 6300.0, 3095.0), unreal.Rotator(0.0, -2.0, -90.0))
    cap.set_actor_label('PreviewCaptureF')
    for cc in cap.get_components_by_class(unreal.SceneCaptureComponent2D):
        cc.set_editor_property('texture_target', rt)
        cc.set_editor_property('fov_angle', 40.0)
        cc.set_editor_property('capture_source', unreal.SceneCaptureSource.SCS_FINAL_COLOR_LDR)
        pps = cc.get_editor_property('post_process_settings')
        pps.set_editor_property('auto_exposure_method', unreal.AutoExposureMethod.AEM_MANUAL)
        pps.set_editor_property('auto_exposure_bias', 1.0)
        cc.set_editor_property('post_process_settings', pps)
    log('DSH| capture spawned')

if not unreal.EditorAssetLibrary.does_asset_exist('/Game/UI/MI_PreviewCharF'):
    tools = unreal.AssetToolsHelpers.get_asset_tools()
    mi = tools.create_asset('MI_PreviewCharF', '/Game/UI', unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
    mi.set_editor_property('parent', unreal.load_asset('/Game/UI/M_PreviewKey'))
    unreal.MaterialEditingLibrary.set_material_instance_texture_parameter_value(mi, 'PreviewTex', rt)
    unreal.EditorAssetLibrary.save_loaded_asset(mi, False)
    log('DSH| mi created')

if not unreal.EditorAssetLibrary.does_asset_exist('/Game/UI/WBP_CharPreviewF'):
    ok = unreal.EditorAssetLibrary.duplicate_asset('/Game/UI/WBP_CharPreview', '/Game/UI/WBP_CharPreviewF')
    log('DSH| widget duplicated=%s' % ok)
    img = unreal.load_object(None, '/Game/UI/WBP_CharPreviewF.WBP_CharPreviewF:WidgetTree.PreviewImg')
    mi = unreal.load_asset('/Game/UI/MI_PreviewCharF')
    brush = img.get_editor_property('brush')
    brush.set_editor_property('resource_object', mi)
    img.set_editor_property('brush', brush)
    wbp = unreal.load_asset('/Game/UI/WBP_CharPreviewF')
    unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
    unreal.EditorAssetLibrary.save_loaded_asset(wbp, False)
    log('DSH| widget brush -> %s' % img.get_editor_property('brush').get_editor_property('resource_object'))
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| done')
