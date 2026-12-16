import unreal

log = unreal.log
src = r'C:\Users\25108\Documents\deepseek-harness\default-workspace\fanhui_alpha.png'
task = unreal.AssetImportTask()
task.set_editor_property('filename', src)
task.set_editor_property('destination_path', '/Game/UI')
task.set_editor_property('destination_name', 'T_FanhuiBack')
task.set_editor_property('automated', True)
task.set_editor_property('replace_existing', True)
task.set_editor_property('save', True)
unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([task])
tex = unreal.load_asset('/Game/UI/T_FanhuiBack')
log('DSH| imported=%s' % tex)
if tex:
    try:
        tex.set_editor_property('compression_settings', unreal.TextureCompressionSettings.TC_EDITOR_ICON)
        tex.set_editor_property('srgb', True)
        unreal.EditorAssetLibrary.save_loaded_asset(tex, False)
        log('DSH| compression set')
    except Exception as e:
        log('DSH| tex props err %s' % str(e)[:120])

icon = unreal.load_object(None, '/Game/UI/WBP_SelectChar.WBP_SelectChar:WidgetTree.BackIcon')
if icon and tex:
    brush = icon.get_editor_property('brush')
    brush.set_editor_property('resource_object', tex)
    icon.set_editor_property('brush', brush)
    log('DSH| icon brush -> %s' % icon.get_editor_property('brush').get_editor_property('resource_object'))
    wbp = unreal.load_asset('/Game/UI/WBP_SelectChar')
    unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
    unreal.EditorAssetLibrary.save_loaded_asset(wbp, False)
    log('DSH| saved')
