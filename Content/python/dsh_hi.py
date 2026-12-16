import unreal

log = unreal.log
log('DSH| hello')
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_editor_world()
log('DSH| world=%s' % w.get_name())
actors = [a.get_actor_label() for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors()]
log('DSH| actors=%d' % len(actors))
log('DSH| sample=%s' % actors[:10])
