import unreal

log = unreal.log
src = r'D:\blenderD盘我存我存\zuoUE\初始音乐.wav'
dst = '/Game/music'
name = 'StartMusic'

ar = unreal.AssetRegistryHelpers.get_asset_registry()
existing = ar.get_assets_by_path(dst, recursive=False)
log('DSH| existing in /Game/music: %s' % [str(a.asset_name) for a in existing])

if not any(str(a.asset_name) == name for a in existing):
    task = unreal.AssetImportTask()
    task.set_editor_property('filename', src)
    task.set_editor_property('destination_path', dst)
    task.set_editor_property('destination_name', name)
    task.set_editor_property('automated', True)
    task.set_editor_property('replace_existing', True)
    task.set_editor_property('save', True)
    unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([task])
    log('DSH| import done')

snd = unreal.load_asset(dst + '/' + name)
log('DSH| sound=%s class=%s' % (snd, snd.get_class().get_name() if snd else None))
if snd:
    try:
        log('DSH| duration=%.2f' % snd.get_editor_property('duration'))
    except Exception:
        pass
    try:
        snd.set_editor_property('looping', True)
        log('DSH| looping set')
    except Exception as e:
        log('DSH| loop err %s' % str(e)[:120])
    log('DSH| saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(snd, False))
