import unreal

log = unreal.log
mel = unreal.MaterialEditingLibrary
tools = unreal.AssetToolsHelpers.get_asset_tools()

name = 'M_PreviewKeyDim2'
path = '/Game/UI/' + name
if not unreal.EditorAssetLibrary.does_asset_exist(path):
    m = tools.create_asset(name, '/Game/UI', unreal.Material, unreal.MaterialFactoryNew())
    m.set_editor_property('material_domain', unreal.MaterialDomain.MD_UI)
    m.set_editor_property('blend_mode', unreal.BlendMode.BLEND_TRANSLUCENT)

    tex = mel.create_material_expression(m, unreal.MaterialExpressionTextureSampleParameter2D, -1000, 0)
    tex.set_editor_property('parameter_name', 'PreviewTex')

    def mask(y):
        e = mel.create_material_expression(m, unreal.MaterialExpressionComponentMask, -750, y)
        return e

    r = mask(0); r.set_editor_property('r', True); r.set_editor_property('g', False); r.set_editor_property('b', False); r.set_editor_property('a', False)
    g = mask(150); g.set_editor_property('r', False); g.set_editor_property('g', True); g.set_editor_property('b', False); g.set_editor_property('a', False)
    b = mask(300); b.set_editor_property('r', False); b.set_editor_property('g', False); b.set_editor_property('b', True); b.set_editor_property('a', False)
    for e in (r, g, b):
        mel.connect_material_expressions(tex, 'RGB', e, '')

    mx = mel.create_material_expression(m, unreal.MaterialExpressionMax, -550, 250)
    mel.connect_material_expressions(r, '', mx, 'A')
    mel.connect_material_expressions(b, '', mx, 'B')
    sub = mel.create_material_expression(m, unreal.MaterialExpressionSubtract, -400, 150)
    mel.connect_material_expressions(g, '', sub, 'A')
    mel.connect_material_expressions(mx, '', sub, 'B')
    mul3 = mel.create_material_expression(m, unreal.MaterialExpressionMultiply, -250, 150)
    c4 = mel.create_material_expression(m, unreal.MaterialExpressionConstant, -400, 300)
    c4.set_editor_property('r', 4.0)
    mel.connect_material_expressions(sub, '', mul3, 'A')
    mel.connect_material_expressions(c4, '', mul3, 'B')
    sat = mel.create_material_expression(m, unreal.MaterialExpressionSaturate, -100, 150)
    mel.connect_material_expressions(mul3, '', sat, '')
    inv = mel.create_material_expression(m, unreal.MaterialExpressionOneMinus, 50, 150)
    mel.connect_material_expressions(sat, '', inv, '')
    mel.connect_material_property(inv, '', unreal.MaterialProperty.MP_OPACITY)

    dim = mel.create_material_expression(m, unreal.MaterialExpressionMultiply, -400, -150)
    cdim = mel.create_material_expression(m, unreal.MaterialExpressionConstant, -600, -200)
    cdim.set_editor_property('r', 0.72)
    mel.connect_material_expressions(tex, 'RGB', dim, 'A')
    mel.connect_material_expressions(cdim, '', dim, 'B')
    mel.connect_material_property(dim, '', unreal.MaterialProperty.MP_EMISSIVE_COLOR)

    mel.recompile_material(m)
    unreal.EditorAssetLibrary.save_loaded_asset(m, False)
    log('DSH| key dim2 created')

parent = unreal.load_asset(path)
for mi_name, rt in [('MI_PrevM_Dim', '/Game/UI/RT_CharPreview'), ('MI_PrevF_Dim', '/Game/UI/RT_CharPreviewF')]:
    p = '/Game/UI/' + mi_name
    if not unreal.EditorAssetLibrary.does_asset_exist(p):
        mi = tools.create_asset(mi_name, '/Game/UI', unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
        mi.set_editor_property('parent', parent)
        mel.set_material_instance_texture_parameter_value(mi, 'PreviewTex', unreal.load_asset(rt))
        unreal.EditorAssetLibrary.save_loaded_asset(mi, False)
        log('DSH| %s created' % mi_name)

img_m = unreal.load_object(None, '/Game/UI/WBP_SelectChar.WBP_SelectChar:WidgetTree.Image_5')
img_f = unreal.load_object(None, '/Game/UI/WBP_SelectChar.WBP_SelectChar:WidgetTree.PreviewFemale')
for img, mi_name in [(img_m, 'MI_PrevM_Dim'), (img_f, 'MI_PrevF_Dim')]:
    mi = unreal.load_asset('/Game/UI/' + mi_name)
    brush = img.get_editor_property('brush')
    brush.set_editor_property('resource_object', mi)
    img.set_editor_property('brush', brush)
wbp = unreal.load_asset('/Game/UI/WBP_SelectChar')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
unreal.EditorAssetLibrary.save_loaded_asset(wbp, False)
log('DSH| brushes applied')
