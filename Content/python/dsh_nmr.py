import unreal

log = unreal.log
mif = unreal.MaterialInstanceConstantFactoryNew()
pkg = '/Game/DaoRu/nan/nan_mat'
parent = unreal.load_asset('/InterchangeAssets/Materials/FBXLegacyPhongSurfaceMaterial')
if not unreal.EditorAssetLibrary.does_asset_exist(pkg):
    tools = unreal.AssetToolsHelpers.get_asset_tools()
    mi = tools.create_asset('nan_mat', '/Game/DaoRu/nan', unreal.MaterialInstanceConstant, mif)
    log('DSH| created %s' % mi)
else:
    mi = unreal.load_asset(pkg)
    log('DSH| exists %s' % mi)
mi.set_editor_property('parent', parent)
tex = unreal.load_asset('/Game/DaoRu/nan/tripo_rgb_341b216a-84ac-42ca-b004-88b62520cdd5')
unreal.MaterialEditingLibrary.set_material_instance_texture_parameter_value(mi, 'DiffuseColorMap', tex)
unreal.EditorAssetLibrary.save_loaded_asset(mi, False)
log('DSH| mi set parent=%s tex=%s' % (mi.get_editor_property('parent'), tex))

for n in ['nanIdle', 'nanWalking', 'nanJumping', 'nanAction_Idle_To_Standing_Idle']:
    mesh = unreal.load_asset('/Game/DaoRu/nan/' + n)
    if not mesh:
        log('DSH| missing %s' % n)
        continue
    mats = mesh.get_editor_property('materials')
    for m in mats:
        m.set_editor_property('material_interface', mi)
    mesh.set_editor_property('materials', mats)
    unreal.EditorAssetLibrary.save_loaded_asset(mesh, False)
    log('DSH| assigned to %s' % n)
