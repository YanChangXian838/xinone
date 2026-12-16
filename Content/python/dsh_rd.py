import unreal

log = unreal.log
img = unreal.load_object(None, '/Game/UI/WBP_CharPreview.WBP_CharPreview:WidgetTree.PreviewImg')
rt = unreal.load_asset('/Game/UI/RT_CharPreview')
brush = img.get_editor_property('brush')
brush.set_editor_property('resource_object', rt)
img.set_editor_property('brush', brush)
wbp = unreal.load_asset('/Game/UI/WBP_CharPreview')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
unreal.EditorAssetLibrary.save_loaded_asset(wbp, False)
log('DSH| brush -> RT direct')

sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
pink = unreal.load_asset('/Game/UI/M_PreviewBG')
for a in sub.get_all_level_actors():
    if a.get_actor_label() == 'PreviewBackdrop':
        smc = a.get_editor_property('static_mesh_component')
        smc.set_material(0, pink)
        log('DSH| backdrop -> pink')
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| saved')
