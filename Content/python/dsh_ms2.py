import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
actors = {a.get_actor_label(): a for a in sub.get_all_level_actors()}
green = unreal.load_asset('/Game/UI/M_GreenScreen')

male = actors.get('BP_CharPreview_Male')
if male:
    male.set_actor_location(unreal.Vector(0.0, 0.0, 0.0), False, False)
    for comp in male.get_components_by_class(unreal.SkeletalMeshComponent):
        comp.set_editor_property('relative_location', unreal.Vector(5000.0, 5000.0, 3000.0))
        comp.set_editor_property('relative_rotation', unreal.Rotator(0.0, 0.0, 0.0))
        comp.set_editor_property('relative_scale3d', unreal.Vector(1.75, 1.75, 1.75))
    log('DSH| male actor 0 rel=stage')

bd = actors.get('PreviewBackdrop')
if bd:
    bd.set_actor_location(unreal.Vector(5000.0, 4880.0, 3100.0), False, False)
    bd.set_actor_rotation(unreal.Rotator(90.0, 0.0, 0.0), False)
    bd.set_actor_scale3d(unreal.Vector(12.0, 12.0, 12.0))
    bd.get_editor_property('static_mesh_component').set_material(0, green)
    log('DSH| male backdrop green')

cap = actors.get('BP_CharPreview_Capture')
if cap:
    cap.set_actor_location(unreal.Vector(5000.0, 5300.0, 3095.0), False, False)
    cap.set_actor_rotation(unreal.Rotator(0.0, -2.0, -90.0), False)
    for cc in cap.get_components_by_class(unreal.SceneCaptureComponent2D):
        cc.set_editor_property('fov_angle', 40.0)
    log('DSH| male camera set')

for label, loc in [('PreviewLightM', unreal.Vector(5000.0, 5200.0, 3260.0))]:
    light = actors.get(label)
    if light:
        for lc in light.get_components_by_class(unreal.LightComponent):
            lc.set_editor_property('intensity', 400.0)
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| saved')
