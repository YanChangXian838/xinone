import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for act in sub.get_all_level_actors():
    if act.get_actor_label() == 'PreviewBackdrop':
        act.set_actor_rotation(unreal.Rotator(0.0, 0.0, 90.0), False)
        log('DSH| backdrop rot -> %s' % act.get_actor_rotation())
les = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
les.save_current_level()
log('DSH| level saved')
