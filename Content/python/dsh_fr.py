import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
cap = None
male = None
for a in sub.get_all_level_actors():
    n = a.get_class().get_name()
    if n == 'SceneCapture2D':
        cap = a
    if n == 'SkeletalMeshActor':
        male = a

if male:
    male.set_actor_rotation(unreal.Rotator(0.0, 0.0, 90.0), False)
    log('DSH| male rot=%s' % male.get_actor_rotation())
if cap:
    cap.set_actor_location(unreal.Vector(5000.0, 5250.0, 3100.0), False, False)
    cap.set_actor_rotation(unreal.Rotator(0.0, -3.0, -90.0), False)
    log('DSH| cap loc=%s rot=%s' % (cap.get_actor_location(), cap.get_actor_rotation()))

unreal.EditorLevelLibrary.save_current_level() if hasattr(unreal, 'EditorLevelLibrary') else None
