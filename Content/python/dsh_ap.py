import unreal

log = unreal.log
P = '/Game/UI/WBP_SelectChar.WBP_SelectChar:WidgetTree.'
root = unreal.load_object(None, P + 'RootCanvas')
log('DSH| root=%s class=%s' % (root, root.get_class().get_name() if root else None))
log('DSH| has add_child=%s' % hasattr(root, 'add_child'))
try:
    img = unreal.new_object(unreal.Image, root)
    img.set_editor_property('visibility', unreal.SlateVisibility.COLLAPSED)
    log('DSH| new image=%s' % img)
    root.add_child(img)
    log('DSH| added')
except Exception as e:
    log('DSH| err %s' % str(e)[:200])
