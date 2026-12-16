import unreal

log = unreal.log
gm = unreal.load_asset('/Game/ThirdPerson/Blueprints/BP_ThirdPersonGameMode')
unreal.BlueprintEditorLibrary.compile_blueprint(gm)
log('DSH| saved gm=%s' % unreal.EditorAssetLibrary.save_loaded_asset(gm, False))
wbp = unreal.load_asset('/Game/UI/WBP_SelectChar')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
log('DSH| saved wbp=%s' % unreal.EditorAssetLibrary.save_loaded_asset(wbp, False))
