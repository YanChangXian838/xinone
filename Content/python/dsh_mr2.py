import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
actors = {a.get_actor_label(): a for a in sub.get_all_level_actors()}
male = actors.get('BP_CharPreview_Male')
if male:
    for comp in male.get_components_by_class(unreal.SkeletalMeshComponent):
        comp.set_editor_property('relative_rotation', unreal.Rotator(0.0, 0.0, 90.0))
    log('DSH| male yaw 90')
cap = actors.get('BP_CharPreview_Capture')
if cap:
    cap.set_actor_location(unreal.Vector(5000.0, 5380.0, 3085.0), False, False)
    for cc in cap.get_components_by_class(unreal.SceneCaptureComponent2D):
        cc.set_editor_property('fov_angle', 44.0)
    log('DSH| male camera back to 380, fov 44')
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| saved')
