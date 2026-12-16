import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w = sub.get_game_world()
names = [n for n in dir(unreal.WidgetBlueprintLibrary) if 'widget' in n.lower()]
log('DSH| WidgetBlueprintLibrary: %s' % names[:20])
try:
    cls = unreal.load_class(None, '/Game/UI/WBP_StartMenu.WBP_StartMenu_C')
    widgets = unreal.WidgetBlueprintLibrary.get_all_widgets_of_class(w, cls, False)
    log('DSH| widgets=%s' % widgets)
    for x in widgets:
        x.set_visibility(unreal.SlateVisibility.COLLAPSED)
    log('DSH| collapsed')
except Exception as e:
    log('DSH| err %s' % str(e)[:200])
unreal.AutomationLibrary.take_high_res_screenshot(1280, 720, 'zhafa_check', mask_enabled=False, delay=1.0)
log('DSH| shot queued')
