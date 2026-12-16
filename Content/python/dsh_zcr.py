import unreal

log = unreal.log
reg = unreal.AssetRegistryHelpers.get_asset_registry()
for folder in ['/Game/DaoRu/zhafanv', '/Game/DaoRu/Zhafa']:
    assets = reg.get_assets_by_path(folder, recursive=True)
    log('DSH| %s -> %d assets' % (folder, len(assets)))
    for a in assets[:40]:
        log('DSH|   %s (%s)' % (a.asset_name, a.asset_class_path.asset_name))

# 检查关卡里有没有用到 zhaf* 的网格
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
used = []
for act in sub.get_all_level_actors():
    for comp in act.get_components_by_class(unreal.SkeletalMeshComponent):
        m = comp.get_editor_property('skeletal_mesh_asset')
        if m and 'zhaf' in m.get_path_name().lower():
            used.append((act.get_actor_label(), m.get_path_name()))
log('DSH| level actors using zhaf meshes: %s' % used)

bp = unreal.load_asset('/Game/DaoRu/BP_Player')
cdo = unreal.load_object(None, '/Game/DaoRu/BP_Player.Default__BP_Player_C:CharacterMesh0')
log('DSH| player mesh=%s' % cdo.get_editor_property('skeletal_mesh_asset'))
