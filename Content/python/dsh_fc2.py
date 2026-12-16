import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
actors = {a.get_actor_label(): a for a in sub.get_all_level_actors()}
cap = actors.get('PreviewCaptureF')
if cap:
    cap.set_actor_location(unreal.Vector(5000.0, 6380.0, 3085.0), False, False)
    cap.set_actor_rotation(unreal.Rotator(0.0, -2.0, -90.0), False)
    for cc in cap.get_components_by_class(unreal.SceneCaptureComponent2D):
        cc.set_editor_property('fov_angle', 44.0)
    log('DSH| female camera matched')
female = actors.get('PreviewFemale')
if female:
    for comp in female.get_components_by_class(unreal.SkeletalMeshComponent):
        comp.set_editor_property('relative_rotation', unreal.Rotator(0.0, 0.0, 0.0))
    log('DSH| female yaw 0')
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| saved')
