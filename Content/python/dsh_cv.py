import unreal

P = '/Game/UI/WBP_CharPreview.WBP_CharPreview:WidgetTree.'
root = unreal.load_object(None, P + 'RootCanvas')
img = unreal.load_object(None, P + 'PreviewImg')
unreal.log('DSH| root vis=%s img vis=%s' % (root.get_editor_property('visibility'), img.get_editor_property('visibility')))
