import unreal

log = unreal.log
P = '/Game/UI/WBP_SelectChar.WBP_SelectChar:WidgetTree.'
img = unreal.load_object(None, P + 'Image_5')
if img:
    img.set_editor_property('visibility', unreal.SlateVisibility.COLLAPSED)
    log('DSH| visibility=%s' % img.get_editor_property('visibility'))
wbp = unreal.load_asset('/Game/UI/WBP_SelectChar')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
unreal.EditorAssetLibrary.save_loaded_asset(wbp, False)
try:
    unreal.LevelEditorSubsystem = getattr(unreal, 'LevelEditorSubsystem', None)
    les = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
    les.save_current_level()
    log('DSH| level saved')
except Exception as e:
    log('DSH| level save err %s' % str(e)[:120])
