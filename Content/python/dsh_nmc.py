import unreal

log = unreal.log
mesh = unreal.load_asset('/Game/DaoRu/nan/nanIdle')
mats = mesh.get_editor_property('materials') if mesh else []
for m in mats:
    log('DSH| mat=%s' % m.get_editor_property('material_interface'))
log('DSH| mi exists=%s' % unreal.EditorAssetLibrary.does_asset_exist('/Game/DaoRu/nan/tripo_mat_12d0147e'))
bp = unreal.load_asset('/Game/DaoRu/BP_Player')
log('DSH| bp ok=%s' % bp)
