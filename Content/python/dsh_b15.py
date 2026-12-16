import unreal

log = unreal.log
mel = unreal.MaterialEditingLibrary
m = unreal.load_asset('/Game/UI/M_PreviewKey')

# 在 贴图RGB -> Emissive 之间插入一个 0.78 的乘法，整体压暗
tex = None
for e in m.get_editor_property('expressions'):
    if e.get_class().get_name() == 'MaterialExpressionTextureSampleParameter2D':
        tex = e
log('DSH| tex=%s' % tex)
if tex:
    mul = mel.create_material_expression(m, unreal.MaterialExpressionMultiply, 0, -200)
    const = mel.create_material_expression(m, unreal.MaterialExpressionConstant, -200, -120)
    const.set_editor_property('r', 0.78)
    mel.connect_material_expressions(tex, 'RGB', mul, 'A')
    mel.connect_material_expressions(const, '', mul, 'B')
    mel.connect_material_property(mul, '', unreal.MaterialProperty.MP_EMISSIVE_COLOR)
    mel.recompile_material(m)
    unreal.EditorAssetLibrary.save_loaded_asset(m, False)
    log('DSH| key material dimmed 0.78')

sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
actors = {a.get_actor_label(): a for a in sub.get_all_level_actors()}
for cap_label, sy in [('BP_CharPreview_Capture', 5000.0), ('PreviewCaptureF', 6000.0)]:
    cap = actors.get(cap_label)
    if cap:
        cap.set_actor_location(unreal.Vector(5000.0, sy + 200.0, 3095.0), False, False)
        for cc in cap.get_components_by_class(unreal.SceneCaptureComponent2D):
            cc.set_editor_property('fov_angle', 40.0)
            pps = cc.get_editor_property('post_process_settings')
            pps.set_editor_property('auto_exposure_method', unreal.AutoExposureMethod.AEM_MANUAL)
            pps.set_editor_property('auto_exposure_bias', 0.0)
            cc.set_editor_property('post_process_settings', pps)
        log('DSH| %s closer 200 + exposure 0' % cap_label)
for light_label in ['PreviewLightM', 'PreviewLightF']:
    light = actors.get(light_label)
    if light:
        for lc in light.get_components_by_class(unreal.LightComponent):
            lc.set_editor_property('intensity', 120.0)
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| saved')
