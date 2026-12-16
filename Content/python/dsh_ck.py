import unreal

unreal.AutomationLibrary.take_high_res_screenshot(1280, 720, 'ui_clicked', mask_enabled=False)
unreal.log('DSH| ui_clicked queued')
