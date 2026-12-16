import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
actors = {a.get_actor_label(): a for a in sub.get_all_level_actors()}
log('DSH| labels: %s' % [l for l in actors if l.startswith('Preview') or l.startswith('BP_CharPreview')])

STAGES = [
    ('BP_CharPreview_Male', unreal.Vector(5000.0, 5000.0, 3000.0), unreal.Vector(5300.0, 3095.0), 'PreviewBackdrop', 'BP_CharPreview_Capture'),
    ('PreviewFemale', unreal.Vector(5000.0, 6000.0, 3000.0), unreal.Vector(6300.0, 3095.0), 'PreviewBackdropF', 'PreviewCaptureF'),
]

for actor_label, world_loc, cam_yz, backdrop_label, cam_label in STAGES:
    actor = actors.get(actor_label)
    if actor:
        comp = None
        for c2 in actor.get_components_by_class(unreal.SkeletalMeshComponent):
            comp = c2
        comp.set_editor_property('relative_location', world_loc)
        comp.set_editor_property('relative_rotation', unreal.Rotator(0.0, 0.0, 0.0))
        comp.set_editor_property('relative_scale3d', unreal.Vector(1.75, 1.75, 1.75))
        comp.set_editor_property('animation_mode', unreal.AnimationMode.ANIMATION_SINGLE_NODE)
        comp.set_editor_property('anim_class', None)
        log('DSH| %s mesh set' % actor_label)
    bd = actors.get(backdrop_label)
    if bd:
        bd.set_actor_location(unreal.Vector(world_loc.x, world_loc.y - 120.0, world_loc.z + 100.0), False, False)
        bd.set_actor_rotation(unreal.Rotator(90.0, 0.0, 0.0), False)
        bd.set_actor_scale3d(unreal.Vector(12.0, 12.0, 12.0))
        log('DSH| %s backdrop set' % backdrop_label)
    cap = actors.get(cam_label)
    if cap:
        cap.set_actor_location(unreal.Vector(world_loc.x, cam_yz.x, cam_yz.y), False, False)
        cap.set_actor_rotation(unreal.Rotator(0.0, -2.0, -90.0), False)
        for cc in cap.get_components_by_class(unreal.SceneCaptureComponent2D):
            cc.set_editor_property('fov_angle', 34.0)
            pps = cc.get_editor_property('post_process_settings')
            pps.set_editor_property('auto_exposure_method', unreal.AutoExposureMethod.AEM_MANUAL)
            pps.set_editor_property('auto_exposure_bias', 1.0)
            cc.set_editor_property('post_process_settings', pps)
        log('DSH| %s camera set' % cam_label)

# 灯光（两处各一盏）
for label, loc in [('PreviewLightM', unreal.Vector(5000.0, 5200.0, 3260.0)),
                   ('PreviewLightF', unreal.Vector(5000.0, 6200.0, 3260.0))]:
    if label not in actors:
        light = sub.spawn_actor_from_class(unreal.PointLight, loc, unreal.Rotator(0.0, 0.0, 0.0))
        light.set_actor_label(label)
        for lc in light.get_components_by_class(unreal.LightComponent):
            lc.set_editor_property('intensity', 900.0)
            lc.set_editor_property('attenuation_radius', 1500.0)
            lc.set_editor_property('mobility', unreal.ComponentMobility.MOVABLE)
        log('DSH| %s spawned' % label)
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| saved')
