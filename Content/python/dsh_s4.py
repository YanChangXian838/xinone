import unreal

log = unreal.log
SRC_BP = '/Game/ThirdPerson/Blueprints/BP_ThirdPersonCharacter'
DST_BP = '/Game/DaoRu/BP_Player'
if not unreal.EditorAssetLibrary.does_asset_exist(DST_BP):
    ok = unreal.EditorAssetLibrary.duplicate_asset(SRC_BP, DST_BP)
    log('DSH| duplicated=%s' % ok)
bp = unreal.load_asset(DST_BP)
cls = unreal.load_class(None, DST_BP + '.BP_Player_C')
cdo = unreal.get_default_object(cls)
mesh_comp = cdo.get_editor_property('mesh')
cap = cdo.get_editor_property('capsule_component')
hh = cap.get_editor_property('capsule_half_height')
log('DSH| capsule hh=%s' % hh)

mesh = unreal.load_asset('/Game/DaoRu/model/8k。短发mixamo_')
anim_cls = unreal.load_class(None, '/Game/DaoRu/Retargeted/ABP_Unarmed.ABP_Unarmed_C')
mesh_comp.set_editor_property('skeletal_mesh_asset', mesh)
mesh_comp.set_editor_property('anim_class', anim_cls)
mesh_comp.set_editor_property('animation_mode', unreal.AnimationMode.ANIMATION_BLUEPRINT)
mesh_comp.set_editor_property('relative_location', unreal.Vector(0.0, 0.0, -float(hh)))
mesh_comp.set_editor_property('relative_rotation', unreal.Rotator(pitch=0.0, yaw=270.0, roll=0.0))
mesh_comp.set_editor_property('relative_scale3d', unreal.Vector(1.75, 1.75, 1.75))

mv = None
for comp in cdo.get_components_by_class(unreal.CharacterMovementComponent):
    mv = comp
mv.set_editor_property('max_walk_speed', 320.0)

unreal.BlueprintEditorLibrary.compile_blueprint(bp)
log('DSH| bp saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(bp, False))

gm_path = '/Game/ThirdPerson/Blueprints/BP_ThirdPersonGameMode'
gm = unreal.load_asset(gm_path)
gm_cls = unreal.load_class(None, gm_path + '.BP_ThirdPersonGameMode_C')
gm_cdo = unreal.get_default_object(gm_cls)
log('DSH| gm old pawn=%s' % gm_cdo.get_editor_property('default_pawn_class'))
gm_cdo.set_editor_property('default_pawn_class', cls)
unreal.BlueprintEditorLibrary.compile_blueprint(gm)
log('DSH| gm saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(gm, False))
log('DSH| gm new pawn=%s' % unreal.get_default_object(gm_cls).get_editor_property('default_pawn_class'))
