import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
pawn = unreal.GameplayStatics.get_player_pawn(w, 0)
mesh = None
for m in pawn.get_components_by_class(unreal.SkeletalMeshComponent):
    mesh = m
cm = pawn.get_editor_property('character_movement')
cm.set_editor_property('braking_deceleration', 0.0)
cm.velocity = unreal.Vector(0.0, -300.0, 0.0)
inst = mesh.get_anim_instance()
log('DSH| anim instance=%s' % inst)
for prop in ['ground_speed', 'direction', 'velocity', 'should_move']:
    try:
        log('DSH| %s = %s' % (prop, inst.get_editor_property(prop)))
    except Exception as e:
        log('DSH| %s err' % prop)
