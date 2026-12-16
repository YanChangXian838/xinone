import unreal

log = unreal.log
names = [n for n in dir(unreal) if 'Stretch' in n or 'stretch' in n]
log('DSH| stretch names: %s' % names[:20])

P = '/Game/UI/WBP_StartMenu.WBP_StartMenu'
scale = unreal.load_object(None, P + ':WidgetTree.RootScale')
log('DSH| scale=%s' % scale)
for cand in names:
    obj = getattr(unreal, cand, None)
    if obj is None:
        continue
    try:
        val = getattr(obj, 'SCALE_TO_FIT', None) or getattr(obj, 'ScaleToFit', None)
        if val is not None:
            scale.set_editor_property('stretch', val)
            log('DSH| set stretch via %s -> %s' % (cand, scale.get_editor_property('stretch')))
            break
    except Exception as e:
        log('DSH| %s err %s' % (cand, str(e)[:80]))
