import unreal

log = unreal.log
tools = unreal.AssetToolsHelpers.get_asset_tools()
mel = unreal.MaterialEditingLibrary
path = '/Game/UI'

# 1) 绿幕材质
if not unreal.EditorAssetLibrary.does_asset_exist(path + '/M_GreenScreen'):
    mat = tools.create_asset('M_GreenScreen', path, unreal.Material, unreal.MaterialFactoryNew())
    mat.set_editor_property('shading_model', unreal.MaterialShadingModel.MSM_UNLIT)
    mat.set_editor_property('two_sided', True)
    e = mel.create_material_expression(mat, unreal.MaterialExpressionConstant3Vector, -400, 0)
    col = unreal.LinearColor()
    col.set_editor_property('r', 0.0)
    col.set_editor_property('g', 1.0)
    col.set_editor_property('b', 0.0)
    col.set_editor_property('a', 1.0)
    e.set_editor_property('constant', col)
    mel.connect_material_property(e, '', unreal.MaterialProperty.MP_EMISSIVE_COLOR)
    mel.recompile_material(mat)
    unreal.EditorAssetLibrary.save_loaded_asset(mat, False)
    log('DSH| green material created')

# 2) 抠像材质：RT -> 颜色 + 绿幕处透明
key_path = path + '/M_PreviewKey'
if not unreal.EditorAssetLibrary.does_asset_exist(key_path):
    m = tools.create_asset('M_PreviewKey', path, unreal.Material, unreal.MaterialFactoryNew())
    m.set_editor_property('shading_model', unreal.MaterialShadingModel.MSM_UNLIT)
    m.set_editor_property('blend_mode', unreal.BlendMode.BLEND_TRANSLUCENT)
    tex = mel.create_material_expression(m, unreal.MaterialExpressionTextureSampleParameter2D, -900, 0)
    tex.set_editor_property('parameter_name', 'PreviewTex')
    # 分离通道
    sep = mel.create_material_expression(m, unreal.MaterialExpressionComponentMask, -650, 250)
    sep.set_editor_property('r', False)
    sep.set_editor_property('g', True)
    sep.set_editor_property('b', False)
    sep.set_editor_property('a', False)
    mel.connect_material_expressions(tex, 'RGB', sep, '')
    sep2 = mel.create_material_expression(m, unreal.MaterialExpressionComponentMask, -650, 400)
    sep2.set_editor_property('r', True)
    sep2.set_editor_property('g', False)
    sep2.set_editor_property('b', False)
    sep2.set_editor_property('a', False)
    mel.connect_material_expressions(tex, 'RGB', sep2, '')
    sep3 = mel.create_material_expression(m, unreal.MaterialExpressionComponentMask, -650, 550)
    sep3.set_editor_property('r', False)
    sep3.set_editor_property('g', False)
    sep3.set_editor_property('b', True)
    sep3.set_editor_property('a', False)
    mel.connect_material_expressions(tex, 'RGB', sep3, '')
    # max(R,B)
    mx = mel.create_material_expression(m, unreal.MaterialExpressionMax, -450, 450)
    mel.connect_material_expressions(sep2, '', mx, 'A')
    mel.connect_material_expressions(sep3, '', mx, 'B')
    # G - max(R,B)
    sub = mel.create_material_expression(m, unreal.MaterialExpressionSubtract, -300, 350)
    mel.connect_material_expressions(sep, '', sub, 'A')
    mel.connect_material_expressions(mx, '', sub, 'B')
    # *3
    mul = mel.create_material_expression(m, unreal.MaterialExpressionMultiply, -150, 350)
    mel.connect_material_expressions(sub, '', mul, 'A')
    three = mel.create_material_expression(m, unreal.MaterialExpressionConstant, -300, 500)
    three.set_editor_property('r', 3.0)
    mel.connect_material_expressions(three, '', mul, 'B')
    # saturate
    sat = mel.create_material_expression(m, unreal.MaterialExpressionSaturate, 0, 350)
    mel.connect_material_expressions(mul, '', sat, '')
    # 1 - saturate
    one_minus = mel.create_material_expression(m, unreal.MaterialExpressionOneMinus, 150, 350)
    mel.connect_material_expressions(sat, '', one_minus, '')
    mel.connect_material_property(one_minus, '', unreal.MaterialProperty.MP_OPACITY)
    mel.connect_material_property(tex, 'RGB', unreal.MaterialProperty.MP_EMISSIVE_COLOR)
    mel.recompile_material(m)
    unreal.EditorAssetLibrary.save_loaded_asset(m, False)
    log('DSH| key material created')
log('DSH| done')
