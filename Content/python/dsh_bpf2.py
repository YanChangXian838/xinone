import unreal

log = unreal.log
p = '/Game/DaoRu/BP_Player'
bp = unreal.load_asset(p)
cls = unreal.load_class(None, p + '.BP_Player_C')
cdo = unreal.get_default_object(cls)
mesh = cdo.get_editor_property('mesh')
log('DSH| old anim=%s' % mesh.get_editor_property('anim_class'))
mesh.set_editor_property('anim_class', unreal.load_class(None, '/Game/DaoRu/Final2/ABP_Unarmed.ABP_Unarmed_C'))
unreal.BlueprintEditorLibrary.compile_blueprint(bp)
log('DSH| saved=%s new=%s' % (unreal.EditorAssetLibrary.save_loaded_asset(bp, False),
                               unreal.get_default_object(cls).get_editor_property('mesh').get_editor_property('anim_class')))
for q in ['/Game/DaoRu/Final2/BS_Idle_Walk_Run', '/Game/DaoRu/Final2/ABP_Unarmed']:
    a = unreal.load_asset(q)
    log('DSH| save %s -> %s' % (q, unreal.EditorAssetLibrary.save_loaded_asset(a, False)))
