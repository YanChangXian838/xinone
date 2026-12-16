import unreal

log = unreal.log
mesh = unreal.load_asset('/Game/DaoRu/nan/nanIdle')
mats = mesh.get_editor_property('materials')
log('DSH| slots=%d' % len(mats))
for m in mats:
    log('DSH|  slot=%s mat=%s' % (m.get_editor_property('material_interface'), m.get_editor_property('material_slot_name')))
mi = unreal.load_asset('/Game/DaoRu/nan/tripo_mat_12d0147e')
log('DSH| mi=%s parent=%s' % (mi, mi.get_editor_property('parent') if mi else None))
if mi:
    for p in mi.get_editor_property('texture_parameter_values'):
        log('DSH|  texparam %s = %s' % (p.get_editor_property('parameter_info').get_editor_property('name'),
                                        p.get_editor_property('parameter_value')))
