import unreal

log = unreal.log
cdo = unreal.load_object(None, '/Game/DaoRu/Nan/ABP_Unarmed.Default__ABP_Unarmed_C')
log('DSH| cdo=%s' % cdo)
if cdo:
    try:
        log('DSH| rm before=%s' % cdo.get_editor_property('root_motion_mode'))
        cdo.set_editor_property('root_motion_mode', unreal.RootMotionMode.IGNORE_ROOT_MOTION)
        log('DSH| rm after=%s' % cdo.get_editor_property('root_motion_mode'))
    except Exception as e:
        log('DSH| rm err %s' % str(e)[:150])
abp = unreal.load_asset('/Game/DaoRu/Nan/ABP_Unarmed')
unreal.BlueprintEditorLibrary.compile_blueprint(abp)
unreal.EditorAssetLibrary.save_loaded_asset(abp, False)
log('DSH| saved')

# 检查 nanIdle_Anim 是否带 root motion
anim = unreal.load_asset('/Game/DaoRu/nan/nanIdle_Anim')
try:
    log('DSH| idle enable_root_motion=%s' % anim.get_editor_property('enable_root_motion'))
except Exception as e:
    log('DSH| prop err %s' % str(e)[:80])
