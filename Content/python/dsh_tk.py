import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
pawn = unreal.GameplayStatics.get_player_pawn(w, 0)
log('DSH| world=%s pawn=%s' % (w, pawn))
state = {'n': 0}


def tick(delta):
    try:
        state['n'] += 1
        if state['n'] == 1:
            log('DSH| tick fired')
        if pawn:
            pawn.add_movement_input(unreal.Vector(1.0, 0.0, 0.0), 1.0)
        if state['n'] == 60:
            unreal.AutomationLibrary.take_high_res_screenshot(1280, 720, 'x_walk_abp', mask_enabled=False)
            log('DSH| shot queued at n=60, vel=%s' % (pawn.get_velocity() if pawn else None))
    except Exception as e:
        log('DSH| tick err %s' % str(e)[:120])


unreal.register_slate_post_tick_callback(tick)
log('DSH| registered')
