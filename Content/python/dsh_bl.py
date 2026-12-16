import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
actors = {a.get_actor_label(): a for a in sub.get_all_level_actors()}

# 相机拉近 + 缩小 FOV（人物更大）
for cap_label, sy in [('BP_CharPreview_Capture', 5000.0), ('PreviewCaptureF', 6000.0)]:
    cap = actors.get(cap_label)
    if cap:
        cap.set_actor_location(unreal.Vector(5000.0, sy + 310.0, 3090.0), False, False)
        cap.set_actor_rotation(unreal.Rotator(0.0, -2.0, -90.0), False)
        for cc in cap.get_components_by_class(unreal.SceneCaptureComponent2D):
            cc.set_editor_property('fov_angle', 34.0)
        log('DSH| %s closer (310, fov 34)' % cap_label)

# 正面补光：放在相机与角色之间、脸部高度
for light_label, sy in [('PreviewLightM', 5000.0), ('PreviewLightF', 6000.0)]:
    light = actors.get(light_label)
    if light:
        light.set_actor_location(unreal.Vector(5000.0, sy + 170.0, 3140.0), False, False)
        for lc in light.get_components_by_class(unreal.LightComponent):
            lc.set_editor_property('intensity', 260.0)
            lc.set_editor_property('attenuation_radius', 900.0)
        log('DSH| %s moved to front' % light_label)

# 去掉旧的顶光（会让脸发黑）
old = actors.get('PreviewLight')
if old:
    old.set_actor_location(unreal.Vector(5000.0, 5500.0, 9000.0), False, False)
    log('DSH| old top light moved away')
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| saved')
