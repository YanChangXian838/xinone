import unreal

log = unreal.log
mi = unreal.load_asset('/Game/DaoRu/nan/nan_mat')
log('DSH| mi parent=%s' % mi.get_editor_property('parent'))
for p in mi.get_editor_property('texture_parameter_values'):
    log('DSH| tex %s = %s' % (p.get_editor_property('parameter_info').get_editor_property('name'),
                              p.get_editor_property('parameter_value')))
mesh = unreal.load_asset('/Game/DaoRu/nan/nanIdle')
for m in mesh.get_editor_property('materials'):
    log('DSH| mesh mat=%s' % m.get_editor_property('material_interface'))
log('DSH| parent material params:')
par = mi.get_editor_property('parent')
try:
    log('DSH| parent=%s' % par)
except Exception as e:
    log('DSH| err')
