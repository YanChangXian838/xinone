import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
green = unreal.load_asset('/Game/UI/M_GreenScreen')
for a in sub.get_all_level_actors():
    if a.get_actor_label() == 'PreviewBackdrop':
        smc = a.get_editor_property('static_mesh_component')
        smc.set_material(0, green)
        log('DSH| backdrop -> green')

# 用 RT 建材质实例
rt = unreal.load_asset('/Game/UI/RT_CharPreview')
parent = unreal.load_asset('/Game/UI/M_PreviewKey')
mi_path = '/Game/UI/MI_PreviewChar'
if unreal.EditorAssetLibrary.does_asset_exist(mi_path):
    mi = unreal.load_asset(mi_path)
else:
    tools = unreal.AssetToolsHelpers.get_asset_tools()
    mi = tools.create_asset('MI_PreviewChar', '/Game/UI', unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
    mi.set_editor_property('parent', parent)
unreal.MaterialEditingLibrary.set_material_instance_texture_parameter_value(mi, 'PreviewTex', rt)
unreal.EditorAssetLibrary.save_loaded_asset(mi, False)
log('DSH| mi=%s tex=%s' % (mi, unreal.MaterialEditingLibrary.get_material_instance_texture_parameter_value(mi, 'PreviewTex')))

# UI 图片换成材质实例
img = unreal.load_object(None, '/Game/UI/WBP_SelectChar.WBP_SelectChar:WidgetTree.Image_5')
brush = img.get_editor_property('brush')
brush.set_editor_property('resource_object', mi)
img.set_editor_property('brush', brush)
log('DSH| image brush=%s' % img.get_editor_property('brush').get_editor_property('resource_object'))
wbp = unreal.load_asset('/Game/UI/WBP_SelectChar')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
unreal.EditorAssetLibrary.save_loaded_asset(wbp, False)
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| saved')
