import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
pc = unreal.GameplayStatics.get_player_controller(w, 0)
old = unreal.GameplayStatics.get_player_pawn(w, 0)
loc = old.get_actor_location()
rot = old.get_actor_rotation()
cls = unreal.load_class(None, '/Game/DaoRu/BP_Player_Nan.BP_Player_Nan_C')
new = None
try:
    new = unreal.GameplayStatics.spawn_actor_from_class  # 探测
except AttributeError:
    new = None
log('DSH| has spawn func=%s' % (new is not None))
names = [n for n in dir(unreal.GameplayStatics) if 'spawn' in n.lower()]
log('DSH| gameplaystatics spawn funcs=%s' % names)
names2 = [n for n in dir(unreal.EditorActorSubsystem) if 'spawn' in n.lower()]
log('DSH| actor subsystem spawn funcs=%s' % names2)
