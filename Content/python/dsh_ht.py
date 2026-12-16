import unreal

log = unreal.log
P = '/Game/UI/WBP_StartMenu.WBP_StartMenu:WidgetTree.'
bg = unreal.load_object(None, P + 'BG')
lb = unreal.load_object(None, P + 'LetterboxBG')
for w, name in [(bg, 'BG'), (lb, 'LetterboxBG')]:
    try:
        w.set_editor_property('visibility', unreal.SlateVisibility.SELF_HIT_TEST_INVISIBLE)
        log('DSH| %s visibility=%s' % (name, w.get_editor_property('visibility')))
    except Exception as e:
        log('DSH| %s err %s' % (name, str(e)[:120]))
# 恢复保持比例
scale = unreal.load_object(None, P + 'RootScale')
scale.set_editor_property('stretch', unreal.Stretch.SCALE_TO_FIT)
log('DSH| stretch=%s' % scale.get_editor_property('stretch'))
wbp = unreal.load_asset('/Game/UI/WBP_StartMenu')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
log('DSH| saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(wbp, False))
