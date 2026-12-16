import unreal

log = unreal.log
mel = unreal.MaterialEditingLibrary
tools = unreal.AssetToolsHelpers.get_asset_tools()

# 1) 新建带压暗的抠像材质
mat_path = '/Game/UI/M_PreviewKeyDim'
if not unreal.EditorAssetLibrary.does_asset_exist(mat_path):
    m = tools.create_asset('M_PreviewKeyDim', '/Game/UI', unreal.Material, unreal.MaterialFactoryNew())
    m.set_editor_property('material_domain', unreal.MaterialDomain.MD_UI)
    m.set_editor_property('blend_mode', unreal.BlendMode.BLEND_TRANSLUCENT)
    tex = mel.create_material_expression(m, unreal.MaterialExpressionTextureSampleParameter2D, -900, 0)
    tex.set_editor_property('parameter_name', 'PreviewTex')
    mul = mel.create_material_expression(m, unreal.MaterialExpressionMultiply, -600, -100)
    const = mel.create_material_expression(m, unreal.MaterialExpressionConstant, -800, -150)
    const.set_editor_property('r', 0.72)
    mel.connect_material_expressions(tex, 'RGB', mul, 'A')
    mel.connect_material_expressions(const, '', mul, 'B')
    mel.connect_material_property(mul, '', unreal.MaterialProperty.MP_EMISSIVE_COLOR)
    mask = mel.create_material_expression(m, unreal.MaterialExpressionComponentMask, -600, 200)
    mask.set_editor_property('r', False)
    mask.set_editor_property('g', True)
    mask.set_editor_property('b', False)
    mask.set_editor_property('a', False)
    mel.connect_material_expressions(tex, 'RGB', mask, '')
    inv = mel.create_material_expression(m, unreal.MaterialExpressionOneMinus, -350, 200)
    mel.connect_material_expressions(mask, '', inv, '')
    mel.connect_material_property(inv, '', unreal.MaterialProperty.MP_OPACITY)
    mel.recompile_material(m)
    unreal.EditorAssetLibrary.save_loaded_asset(m, False)
    log('DSH| dim material created')

parent = unreal.load_asset(mat_path)
for name, rt_path in [('MI_PreviewCharDim', '/Game/UI/RT_CharPreview'), ('MI_PreviewCharFDim', '/Game/UI/RT_CharPreviewF')]:
    p = '/Game/UI/' + name
    if not unreal.EditorAssetLibrary.does_asset_exist(p):
        mi = tools.create_asset(name, '/Game/UI', unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
        mi.set_editor_property('parent', parent)
        mel.set_material_instance_texture_parameter_value(mi, 'PreviewTex', unreal.load_asset(rt_path))
        unreal.EditorAssetLibrary.save_loaded_asset(mi, False)
        log('DSH| %s created' % name)

# 2) UI 图片换材质实例
img_m = unreal.load_object(None, '/Game/UI/WBP_SelectChar.WBP_SelectChar:WidgetTree.Image_5')
img_f = unreal.load_object(None, '/Game/UI/WBP_SelectChar.WBP_SelectChar:WidgetTree.PreviewFemale')
for img, mi_path in [(img_m, '/Game/UI/MI_PreviewCharDim'), (img_f, '/Game/UI/MI_PreviewCharFDim')]:
    mi = unreal.load_asset(mi_path)
    brush = img.get_editor_property('brush')
    brush.set_editor_property('resource_object', mi)
    img.set_editor_property('brush', brush)
wbp = unreal.load_asset('/Game/UI/WBP_SelectChar')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
unreal.EditorAssetLibrary.save_loaded_asset(wbp, False)

# 3) 镜头拉近 1.5 倍
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
actors = {a.get_actor_label(): a for a in sub.get_all_level_actors()}
for cap_label, sy in [('BP_CharPreview_Capture', 5000.0), ('PreviewCaptureF', 6000.0)]:
    cap = actors.get(cap_label)
    if cap:
        cap.set_actor_location(unreal.Vector(5000.0, sy + 200.0, 3095.0), False, False)
        for cc in cap.get_components_by_class(unreal.SceneCaptureComponent2D):
            cc.set_editor_property('fov_angle', 40.0)
        log('DSH| %s distance 200' % cap_label)
for light_label in ['PreviewLightM', 'PreviewLightF']:
    light = actors.get(light_label)
    if light:
        for lc in light.get_components_by_class(unreal.LightComponent):
            lc.set_editor_property('intensity', 130.0)
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| done')
