import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
pawn = unreal.GameplayStatics.get_player_pawn(w, 0)
mesh = None
for m in pawn.get_components_by_class(unreal.SkeletalMeshComponent):
    mesh = m
male = unreal.load_asset('/Game/DaoRu/model/8knan')
anim_cls = unreal.load_class(None, '/Game/DaoRu/Male/ABP_Unarmed.ABP_Unarmed_C')
mesh.set_editor_property('skeletal_mesh_asset', male)
mesh.set_editor_property('anim_class', anim_cls)
mesh.set_editor_property('animation_mode', unreal.AnimationMode.ANIMATION_BLUEPRINT)
log('DSH| male mesh set: %s anim=%s' % (mesh.get_editor_property('skeletal_mesh_asset'), mesh.get_editor_property('anim_class')))
unreal.AutomationLibrary.take_high_res_screenshot(1280, 720, 'male_test', mask_enabled=False, delay=1.5)
log('DSH| shot queued')
