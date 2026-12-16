import unreal, json

log = unreal.log
BP = 'editor_toolset.toolsets.blueprint.BlueprintTools'

# 1) 建一个展示用角色蓝图
path = '/Game/DaoRu/BP_PreviewChar'
if not unreal.EditorAssetLibrary.does_asset_exist(path):
    tools = unreal.AssetToolsHelpers.get_asset_tools()
    factory = unreal.BlueprintFactory()
    factory.set_editor_property('parent_class', unreal.Character)
    bp = tools.create_asset('BP_PreviewChar', '/Game/DaoRu', None, factory)
    log('DSH| bp created=%s' % bp)
    unreal.EditorAssetLibrary.save_loaded_asset(bp, False)
else:
    log('DSH| bp exists')

bp = unreal.load_asset(path)
log('DSH| bp=%s' % bp)
mesh = None
for cand in [path + '.' + 'BP_PreviewChar:CharacterMesh0', path + '.BP_PreviewChar:CharacterMesh0']:
    try:
        mesh = unreal.load_object(None, cand)
    except Exception:
        mesh = None
    if mesh:
        log('DSH| mesh subobject=%s' % cand)
        break
log('DSH| mesh=%s' % mesh)
if mesh:
    mesh.set_editor_property('skeletal_mesh_asset', unreal.load_asset('/Game/DaoRu/model/8knan'))
    mesh.set_editor_property('anim_class', unreal.load_class(None, '/Game/DaoRu/Male/ABP_Unarmed.ABP_Unarmed_C'))
    mesh.set_editor_property('animation_mode', unreal.AnimationMode.ANIMATION_BLUEPRINT)
    mesh.set_editor_property('relative_location', unreal.Vector(0.0, 0.0, -2.5))
    mesh.set_editor_property('relative_scale3d', unreal.Vector(1.75, 1.75, 1.75))
    mesh.set_editor_property('relative_rotation', unreal.Rotator(0.0, 0.0, 270.0))
    log('DSH| mesh configured')
unreal.BlueprintEditorLibrary.compile_blueprint(bp)
unreal.EditorAssetLibrary.save_loaded_asset(bp, False)

# 2) 替换关卡里的展示演员
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for a in sub.get_all_level_actors():
    if a.get_class().get_name() == 'SkeletalMeshActor':
        a.destroy(False)
        log('DSH| old skeletal actor destroyed')
if 'BP_PreviewChar' not in [x.get_actor_label() for x in sub.get_all_level_actors()]:
    cls = unreal.load_class(None, '/Game/DaoRu/BP_PreviewChar.BP_PreviewChar_C')
    actor = sub.spawn_actor_from_class(cls, unreal.Vector(5000.0, 5000.0, 3000.0), unreal.Rotator(0.0, 0.0, 90.0))
    actor.set_actor_label('BP_PreviewChar')
    log('DSH| spawned %s' % actor)
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| saved')
