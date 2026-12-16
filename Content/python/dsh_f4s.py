import unreal

log = unreal.log
BASE = '/Game/DaoRu/Final4'
# 1) 坏待机资产替换成走路动画副本
src = BASE + '/MF_Unarmed_Walk_Fwd'
tmp = BASE + '/MM_Idle_new'
old = BASE + '/MM_Idle'
if unreal.EditorAssetLibrary.does_asset_exist(tmp):
    unreal.EditorAssetLibrary.delete_asset(tmp)
unreal.EditorAssetLibrary.duplicate_asset(src, tmp)
unreal.EditorAssetLibrary.delete_asset(old)
unreal.EditorAssetLibrary.rename_asset(tmp, old)
log('DSH| MM_Idle replaced')

# 2) 角色蓝图指向 Final4 动画蓝图
p = '/Game/DaoRu/BP_Player'
bp = unreal.load_asset(p)
cls = unreal.load_class(None, p + '.BP_Player_C')
cdo = unreal.get_default_object(cls)
cdo.get_editor_property('mesh').set_editor_property('anim_class', unreal.load_class(None, BASE + '/ABP_Unarmed.ABP_Unarmed_C'))
unreal.BlueprintEditorLibrary.compile_blueprint(bp)
log('DSH| bp saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(bp, False))

abp = unreal.load_asset(BASE + '/ABP_Unarmed')
if abp:
    unreal.BlueprintEditorLibrary.compile_blueprint(abp)
    unreal.EditorAssetLibrary.save_loaded_asset(abp, False)
bs = unreal.load_asset(BASE + '/BS_Idle_Walk_Run')
if bs:
    unreal.EditorAssetLibrary.save_loaded_asset(bs, False)
log('DSH| done')
