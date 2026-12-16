import unreal

log = unreal.log
path = '/Game/DaoRu/ABP_NanWalk'
if not unreal.EditorAssetLibrary.does_asset_exist(path):
    tools = unreal.AssetToolsHelpers.get_asset_tools()
    factory = unreal.AnimBlueprintFactory()
    factory.set_editor_property('target_skeleton', unreal.load_asset('/Game/DaoRu/NanWalking_Skeleton'))
    bp = tools.create_asset('ABP_NanWalk', '/Game/DaoRu', None, factory)
    log('DSH| created=%s' % bp)
    unreal.EditorAssetLibrary.save_loaded_asset(bp, False)
else:
    log('DSH| exists')
bp = unreal.load_asset(path)
log('DSH| bp=%s target=%s' % (bp, bp.get_editor_property('target_skeleton') if bp else None))
