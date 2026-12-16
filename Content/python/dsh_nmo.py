import unreal

log = unreal.log
anim = unreal.load_asset('/Game/DaoRu/nan/nanJumping_Anim')
log('DSH| anim=%s len=%.2f' % (anim, anim.get_editor_property('sequence_length')))
path = '/Game/DaoRu/nan/nan_jump_montage'
if unreal.EditorAssetLibrary.does_asset_exist(path):
    mont = unreal.load_asset(path)
    log('DSH| exists %s' % mont)
else:
    factory = unreal.AnimMontageFactory()
    try:
        factory.set_editor_property('source_animation', anim)
    except Exception as e:
        log('DSH| src anim err %s' % str(e)[:120])
    try:
        factory.set_editor_property('preview_skeletal_mesh', unreal.load_asset('/Game/DaoRu/nan/nanIdle'))
    except Exception as e:
        log('DSH| preview err %s' % str(e)[:120])
    tools = unreal.AssetToolsHelpers.get_asset_tools()
    mont = tools.create_asset('nan_jump_montage', '/Game/DaoRu/nan', unreal.AnimMontage, factory)
    log('DSH| created %s' % mont)
if mont:
    unreal.EditorAssetLibrary.save_loaded_asset(mont, False)
    log('DSH| saved montage len=%.2f' % mont.get_editor_property('sequence_length'))
