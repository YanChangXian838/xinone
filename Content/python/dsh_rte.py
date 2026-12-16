import unreal

log = unreal.log
try:
    task = unreal.AssetExportTask()
    task.set_editor_property('object', unreal.load_asset('/Game/UI/RT_CharPreview'))
    task.set_editor_property('filename', r'C:\Users\25108\Documents\deepseek-harness\default-workspace\rt_export.png')
    task.set_editor_property('automated', True)
    task.set_editor_property('replace_identical', True)
    ok = unreal.Exporter.run_asset_export_task(task)
    log('DSH| export ok=%s' % ok)
except Exception as e:
    log('DSH| export err %s' % str(e)[:200])
