import unreal

log = unreal.log
P = '/Game/UI/WBP_StartMenu.WBP_StartMenu:WidgetTree.'
size = unreal.load_object(None, P + 'Frame16x9')
cands = ['b_override__width_override', 'bOverride_WidthOverride', 'b_override_width',
         'b_override__height_override', 'override_width', 'bOverride_WidthOverride_']
for c in cands:
    try:
        v = size.get_editor_property(c)
        log('DSH| %s -> %s' % (c, v))
    except Exception as e:
        log('DSH| %s err' % c)
