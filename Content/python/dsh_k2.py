import unreal

log = unreal.log
tools = unreal.AssetToolsHelpers.get_asset_tools()
mel = unreal.MaterialEditingLibrary

path = '/Game/UI'
if not unreal.EditorAssetLibrary.does_asset_exist(path + '/M_PreviewKey2'):
    m = tools.create_asset('M_PreviewKey2', path, unreal.Material, unreal.MaterialFactoryNew())
    m.set_editor_property('shading_model', unreal.MaterialShadingModel.MSM_UNLIT)
    m.set_editor_property('blend_mode', unreal.BlendMode.BLEND_TRANSLUCENT)
    tex = mel.create_material_expression(m, unreal.MaterialExpressionTextureSampleParameter2D, -700, 0)
    tex.set_editor_property('parameter_name', 'PreviewTex')
    mask = mel.create_material_expression(m, unreal.MaterialExpressionComponentMask, -450, 200)
    mask.set_editor_property('r', False)
    mask.set_editor_property('g', True)
    mask.set_editor_property('b', False)
    mask.set_editor_property('a', False)
    mel.connect_material_expressions(tex, 'RGB', mask, '')
    inv = mel.create_material_expression(m, unreal.MaterialExpressionOneMinus, -250, 200)
    mel.connect_material_expressions(mask, '', inv, '')
    mel.connect_material_property(inv, '', unreal.MaterialProperty.MP_OPACITY)
    mel.connect_material_property(tex, 'RGB', unreal.MaterialProperty.MP_EMISSIVE_COLOR)
    mel.recompile_material(m)
    unreal.EditorAssetLibrary.save_loaded_asset(m, False)
    log('DSH| M_PreviewKey2 created')

parent = unreal.load_asset('/Game/UI/M_PreviewKey2')
rt = unreal.load_asset('/Game/UI/RT_CharPreview')
mi_path = '/Game/UI/MI_PreviewChar2'
if unreal.EditorAssetLibrary.does_asset_exist(mi_path):
    mi = unreal.load_asset(mi_path)
else:
    mi = tools.create_asset('MI_PreviewChar2', path, unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
    mi.set_editor_property('parent', parent)
unreal.MaterialEditingLibrary.set_material_instance_texture_parameter_value(mi, 'PreviewTex', rt)
unreal.EditorAssetLibrary.save_loaded_asset(mi, False)
log('DSH| mi2=%s' % mi)

img = unreal.load_object(None, '/Game/UI/WBP_CharPreview.WBP_CharPreview:WidgetTree.PreviewImg')
brush = img.get_editor_property('brush')
brush.set_editor_property('resource_object', mi)
img.set_editor_property('brush', brush)
wbp = unreal.load_asset('/Game/UI/WBP_CharPreview')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
unreal.EditorAssetLibrary.save_loaded_asset(wbp, False)
log('DSH| brush=%s' % img.get_editor_property('brush').get_editor_property('resource_object'))
