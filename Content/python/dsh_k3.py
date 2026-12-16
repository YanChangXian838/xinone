import unreal

log = unreal.log
mel = unreal.MaterialEditingLibrary

# 1) 复用第一个抠像材质（绿幕专用公式），改成 UI 域
m = unreal.load_asset('/Game/UI/M_PreviewKey')
m.set_editor_property('material_domain', unreal.MaterialDomain.MD_UI)
m.set_editor_property('blend_mode', unreal.BlendMode.BLEND_TRANSLUCENT)
mel.recompile_material(m)
unreal.EditorAssetLibrary.save_loaded_asset(m, False)
log('DSH| key domain=%s' % m.get_editor_property('material_domain'))

# 2) 材质实例挂 RT
mi = unreal.load_asset('/Game/UI/MI_PreviewChar')
mel.set_material_instance_texture_parameter_value(mi, 'PreviewTex', unreal.load_asset('/Game/UI/RT_CharPreview'))
unreal.EditorAssetLibrary.save_loaded_asset(mi, False)
log('DSH| mi tex=%s' % mel.get_material_instance_texture_parameter_value(mi, 'PreviewTex'))

# 3) 预览界面用这个 MI
img = unreal.load_object(None, '/Game/UI/WBP_CharPreview.WBP_CharPreview:WidgetTree.PreviewImg')
brush = img.get_editor_property('brush')
brush.set_editor_property('resource_object', mi)
img.set_editor_property('brush', brush)
wbp = unreal.load_asset('/Game/UI/WBP_CharPreview')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
unreal.EditorAssetLibrary.save_loaded_asset(wbp, False)

# 4) 背景板改回绿幕
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
green = unreal.load_asset('/Game/UI/M_GreenScreen')
for a in sub.get_all_level_actors():
    if a.get_actor_label() == 'PreviewBackdrop':
        a.get_editor_property('static_mesh_component').set_material(0, green)
        log('DSH| backdrop -> green')
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| done')
