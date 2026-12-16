import unreal

log = unreal.log
names = [n for n in dir(unreal) if 'RenderTarget' in n or 'RenderTargetFactory' in n]
log('DSH| rt classes: %s' % names[:20])
path = '/Game/UI'
name = 'RT_CharPreview'
if unreal.EditorAssetLibrary.does_asset_exist(path + '/' + name):
    log('DSH| already exists')
else:
    factory = None
    for cand in ['TextureRenderTargetFactoryNew', 'RenderTargetFactoryNew', 'TextureRenderTarget2DFactoryNew']:
        cls = getattr(unreal, cand, None)
        if cls:
            try:
                factory = cls()
                log('DSH| factory=%s' % cand)
                break
            except Exception as e:
                log('DSH| %s err %s' % (cand, str(e)[:80]))
    if factory is None:
        log('DSH| NO FACTORY')
    else:
        tools = unreal.AssetToolsHelpers.get_asset_tools()
        try:
            rt = tools.create_asset(name, path, unreal.TextureRenderTarget2D, factory)
            log('DSH| created rt=%s' % rt)
            if rt:
                log('DSH| saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(rt, False))
        except Exception as e:
            log('DSH| create err %s' % str(e)[:200])
