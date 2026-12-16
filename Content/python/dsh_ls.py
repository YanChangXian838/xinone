import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
center = unreal.Vector(5000.0, 5000.0, 3000.0)
for a in sub.get_all_level_actors():
    loc = a.get_actor_location()
    d = (loc - center).size()
    if d < 2000:
        try:
            label = a.get_actor_label()
        except Exception:
            label = '?'
        log('DSH| near: %s %s @%s' % (a.get_class().get_name(), label, loc))
