import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
gm = unreal.GameplayStatics.get_game_mode(w)
log('DSH| gamemode=%s class=%s' % (gm, gm.get_class().get_name() if gm else None))
if gm:
    comp = gm.get_editor_property('MenuMusic')
    log('DSH| MenuMusic=%s' % comp)
    if comp:
        for fn in ['is_playing', 'is_paused']:
            try:
                log('DSH| %s=%s' % (fn, getattr(comp, fn)()))
            except Exception as e:
                log('DSH| %s err %s' % (fn, str(e)[:80]))
