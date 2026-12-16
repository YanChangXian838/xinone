import unreal

log = unreal.log
reg = unreal.AssetRegistryHelpers.get_asset_registry()
# 女性角色资产
for folder in ['/Game/DaoRu/Final4', '/Game/DaoRu/model', '/Game/DaoRu/Final']:
    assets = reg.get_assets_by_path(folder, recursive=True)
    log('DSH| %s -> %d' % (folder, len(assets)))
    for a in assets[:6]:
        log('DSH|   %s (%s)' % (a.asset_name, a.asset_class_path.asset_name))

gm = unreal.load_asset('/Game/ThirdPerson/Blueprints/BP_ThirdPersonGameMode')
cdo = unreal.load_object(None, '/Game/ThirdPerson/Blueprints/BP_ThirdPersonGameMode.Default__BP_ThirdPersonGameMode_C')
log('DSH| gamemode default pawn=%s' % cdo.get_editor_property('default_pawn_class'))

# 预览舞台上的演员
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for act in sub.get_all_level_actors():
    label = act.get_actor_label()
    if 'Preview' in label or 'CharPreview' in label:
        comps = act.get_components_by_class(unreal.SkeletalMeshComponent)
        info = []
        for comp in comps:
            m = comp.get_editor_property('skeletal_mesh_asset')
            info.append(str(m.get_path_name()) if m else None)
        log('DSH| actor %s -> %s' % (label, info))
