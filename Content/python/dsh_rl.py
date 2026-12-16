import unreal

log = unreal.log
les = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
log('DSH| current=%s' % les.get_current_level().get_name())
ok = les.load_level('/Game/ThirdPerson/Lvl_ThirdPerson')
log('DSH| load_level=%s' % ok)
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
actors = [a.get_actor_label() for a in sub.get_all_level_actors()]
log('DSH| actors=%d sample=%s' % (len(actors), actors[:12]))
