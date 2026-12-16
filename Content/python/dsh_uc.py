import unreal

unreal.AutomationLibrary.take_high_res_screenshot(1280, 720, 'ui_check', mask_enabled=False)
unreal.log('DSH| ui_check queued')
