import unreal

log = unreal.log
tools = unreal.AssetToolsHelpers.get_asset_tools()

# 1) 新的渲染目标
if not unreal.EditorAssetLibrary.does_asset_exist('/Game/UI/RT_CharPreviewF'):
    factory = getattr(unreal, 'TextureRenderTargetFactoryNew')()
    rt = tools.create_asset('RT_CharPreviewF', '/Game/UI', unreal.TextureRenderTarget2D, factory)
    rt.set_editor_property('size_x', 768)
    rt.set_editor_property('size_y', 1024)
    unreal.EditorAssetLibrary.save_loaded_asset(rt, False)
    log('DSH| rt created')
rt = unreal.load_asset('/Game/UI/RT_CharPreviewF')

sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
labels = [a.get_actor_label() for a in sub.get_all_level_actors()]
stage = unreal.Vector(5000.0, 6000.0, 3000.0)

# 2) 女角色展示演员
if 'PreviewFemale' not in labels:
    actor = sub.spawn_actor_from_class(unreal.SkeletalMeshActor, stage, unreal.Rotator(0.0, 0.0, 90.0))
    actor.set_actor_label('PreviewFemale')
    comp = actor.get_editor_property('skeletal_mesh_component')
    comp.set_editor_property('skeletal_mesh_asset', unreal.load_asset('/Game/DaoRu/model/8k\u3002\u77ed\u53d1mixamo_'))
    comp.set_editor_property('anim_class', None)
    comp.set_editor_property('animation_mode', unreal.AnimationMode.ANIMATION_SINGLE_NODE)
    comp.set_editor_property('relative_location', unreal.Vector(0.0, 0.0, 0.0))
    comp.set_editor_property('relative_scale3d', unreal.Vector(1.75, 1.75, 1.75))
    log('DSH| female actor spawned')

# 3) 绿幕背景板
if 'PreviewBackdropF' not in labels:
    plane = sub.spawn_actor_from_class(unreal.StaticMeshActor, unreal.Vector(5000.0, 5880.0, 3100.0), unreal.Rotator(0.0, 0.0, 0.0))
    plane.set_actor_label('PreviewBackdropF')
    plane.set_actor_rotation(unreal.Rotator(90.0, 0.0, 0.0), False)
    plane.set_actor_scale3d(unreal.Vector(10.0, 10.0, 10.0))
    smc = plane.get_editor_property('static_mesh_component')
    smc.set_editor_property('static_mesh', unreal.load_asset('/Engine/BasicShapes/Plane'))
    smc.set_material(0, unreal.load_asset('/Game/UI/M_GreenScreen'))
    log('DSH| backdrop spawned')

# 4) 捕获相机
if 'PreviewCaptureF' not in labels:
    cap = sub.spawn_actor_from_class(unreal.SceneCapture2D, unreal.Vector(5000.0, 6300.0, 3095.0), unreal.Rotator(0.0, -2.0, -90.0))
    cap.set_actor_label('PreviewCaptureF')
    cc = cap.get_editor_property('capture_component_2d')
    cc.set_editor_property('texture_target', rt)
    cc.set_editor_property('fov_angle', 40.0)
    cc.set_editor_property('capture_source', unreal.SceneCaptureSource.SCS_FINAL_COLOR_LDR)
    pps = cc.get_editor_property('post_process_settings')
    pps.set_editor_property('auto_exposure_method', unreal.AutoExposureMethod.AEM_MANUAL)
    pps.set_editor_property('auto_exposure_bias', 1.0)
    cc.set_editor_property('post_process_settings', pps)
    log('DSH| capture spawned')

# 5) 材质实例
if not unreal.EditorAssetLibrary.does_asset_exist('/Game/UI/MI_PreviewCharF'):
    mi = tools.create_asset('MI_PreviewCharF', '/Game/UI', unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
    mi.set_editor_property('parent', unreal.load_asset('/Game/UI/M_PreviewKey'))
    unreal.MaterialEditingLibrary.set_material_instance_texture_parameter_value(mi, 'PreviewTex', rt)
    unreal.EditorAssetLibrary.save_loaded_asset(mi, False)
    log('DSH| mi created')
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| done')
