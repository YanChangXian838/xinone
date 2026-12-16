import unreal, time

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
pawn = unreal.GameplayStatics.get_player_pawn(w, 0)
state = {'n': 0, 'done': False}


def tick(delta):
    if state['done']:
        return
    state['n'] += 1
    try:
        pawn.add_movement_input(unreal.Vector(1.0, 0.0, 0.0), 1.0)
    except Exception:
        pass
    if state['n'] == 90:
        state['done'] = True
        log('DSH| vel=%s loc=%s' % (pawn.get_velocity(), pawn.get_actor_location()))
        unreal.AutomationLibrary.take_high_res_screenshot(1280, 720, 'x_walk_test', mask_enabled=False)
        log('DSH| shot queued')


handle = unreal.register_slate_post_tick_callback(tick)
log('DSH| tick registered')
