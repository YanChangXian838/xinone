import unreal

log = unreal.log
tools = unreal.AssetToolsHelpers.get_asset_tools()
path = '/Game/UI'

# 1) 背景材质（无光照、双面、粉色）
if not unreal.EditorAssetLibrary.does_asset_exist(path + '/M_PreviewBG'):
    mat = tools.create_asset('M_PreviewBG', path, unreal.Material, unreal.MaterialFactoryNew())
    mat.set_editor_property('shading_model', unreal.MaterialShadingModel.MSM_UNLIT)
    mat.set_editor_property('two_sided', True)
    expr = unreal.MaterialEditingLibrary.create_material_expression(mat, unreal.MaterialExpressionConstant3Vector, -400, 0)
    col = unreal.LinearColor()
    col.set_editor_property('r', 0.62)
    col.set_editor_property('g', 0.44)
    col.set_editor_property('b', 0.48)
    col.set_editor_property('a', 1.0)
    expr.set_editor_property('constant', col)
    unreal.MaterialEditingLibrary.connect_material_property(expr, '', unreal.MaterialProperty.MP_EMISSIVE_COLOR)
    unreal.MaterialEditingLibrary.recompile_material(mat)
    unreal.EditorAssetLibrary.save_loaded_asset(mat, False)
    log('DSH| material created')
else:
    log('DSH| material exists')

mat = unreal.load_asset('/Game/UI/M_PreviewBG')
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
existing = [a.get_actor_label() for a in sub.get_all_level_actors()]

if 'PreviewBackdrop' not in existing:
    plane = sub.spawn_actor_from_class(unreal.StaticMeshActor, unreal.Vector(5000.0, 4880.0, 3000.0), unreal.Rotator(0.0, 0.0, 0.0))
    plane.set_actor_label('PreviewBackdrop')
    smc = plane.get_editor_property('static_mesh_component')
    smc.set_editor_property('static_mesh', unreal.load_asset('/Engine/BasicShapes/Plane'))
    smc.set_editor_property('mobility', unreal.ComponentMobility.STATIC)
    plane.set_actor_scale3d(unreal.Vector(4.0, 4.0, 4.0))
    try:
        smc.set_material(0, mat)
    except Exception as e:
        smc.set_editor_property('override_materials', [mat])
    log('DSH| backdrop spawned')
else:
    log('DSH| backdrop exists')

if 'PreviewLight' not in existing:
    light = sub.spawn_actor_from_class(unreal.PointLight, unreal.Vector(5000.0, 5150.0, 3250.0), unreal.Rotator(0.0, 0.0, 0.0))
    light.set_actor_label('PreviewLight')
    lc = light.get_editor_property('point_light_component')
    lc.set_editor_property('intensity', 8000.0)
    lc.set_editor_property('attenuation_radius', 800.0)
    lc.set_editor_property('mobility', unreal.ComponentMobility.MOVABLE)
    log('DSH| light spawned')
else:
    log('DSH| light exists')
