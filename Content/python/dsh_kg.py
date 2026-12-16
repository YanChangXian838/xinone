import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
actors = {a.get_actor_label(): a for a in sub.get_all_level_actors()}
green = unreal.load_asset('/Game/UI/M_GreenScreen')

STAGES = [
    dict(actor='BP_CharPreview_Male', backdrop='PreviewBackdrop', cam='BP_CharPreview_Capture',
         light='PreviewLightM', x=5000.0, y=5000.0, yaw=90.0),
    dict(actor='PreviewFemale', backdrop='PreviewBackdropF', cam='PreviewCaptureF',
         light='PreviewLightF', x=5000.0, y=6000.0, yaw=0.0),
]

for st in STAGES:
    a = actors.get(st['actor'])
    if a:
        a.set_actor_location(unreal.Vector(0.0, 0.0, 0.0), False, False)
        a.set_actor_scale3d(unreal.Vector(1.0, 1.0, 1.0))
        for comp in a.get_components_by_class(unreal.SkeletalMeshComponent):
            comp.set_editor_property('relative_location', unreal.Vector(st['x'], st['y'], 3000.0))
            comp.set_editor_property('relative_rotation', unreal.Rotator(0.0, 0.0, st['yaw']))
            comp.set_editor_property('relative_scale3d', unreal.Vector(1.75, 1.75, 1.75))
            comp.set_editor_property('animation_mode', unreal.AnimationMode.ANIMATION_SINGLE_NODE)
            comp.set_editor_property('anim_class', None)
        log('DSH| %s ok yaw=%.0f' % (st['actor'], st['yaw']))
    bd = actors.get(st['backdrop'])
    if bd:
        bd.set_actor_location(unreal.Vector(st['x'], st['y'] - 120.0, 3100.0), False, False)
        bd.set_actor_rotation(unreal.Rotator(90.0, 0.0, 0.0), False)
        bd.set_actor_scale3d(unreal.Vector(12.0, 12.0, 12.0))
        bd.get_editor_property('static_mesh_component').set_material(0, green)
    cap = actors.get(st['cam'])
    if cap:
        cap.set_actor_location(unreal.Vector(st['x'], st['y'] + 300.0, 3095.0), False, False)
        cap.set_actor_rotation(unreal.Rotator(0.0, -2.0, -90.0), False)
        for cc in cap.get_components_by_class(unreal.SceneCaptureComponent2D):
            cc.set_editor_property('fov_angle', 40.0)
            pps = cc.get_editor_property('post_process_settings')
            pps.set_editor_property('auto_exposure_method', unreal.AutoExposureMethod.AEM_MANUAL)
            pps.set_editor_property('auto_exposure_bias', 1.0)
            cc.set_editor_property('post_process_settings', pps)
        log('DSH| %s cam ok' % st['cam'])
    light = actors.get(st['light'])
    if light:
        light.set_actor_location(unreal.Vector(st['x'], st['y'] + 240.0, 3250.0), False, False)
        for lc in light.get_components_by_class(unreal.LightComponent):
            lc.set_editor_property('intensity', 250.0)
            lc.set_editor_property('attenuation_radius', 1500.0)
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| saved')
