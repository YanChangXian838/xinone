import unreal

log = unreal.log
mesh = unreal.load_object(None, '/Game/DaoRu/BP_Player.Default__BP_Player_C:CharacterMesh0')
log('DSH| mesh asset=%s' % mesh.get_editor_property('skeletal_mesh_asset'))
log('DSH| anim class=%s' % mesh.get_editor_property('anim_class'))
log('DSH| mode=%s' % mesh.get_editor_property('animation_mode'))
log('DSH| rel loc=%s rot=%s scale=%s' % (mesh.get_editor_property('relative_location'),
                                         mesh.get_editor_property('relative_rotation'),
                                         mesh.get_editor_property('relative_scale3d')))
log('DSH| visible=%s' % (mesh.get_editor_property('visible') if hasattr(mesh, 'get_editor_property') else '?'))
mi = unreal.load_asset('/Game/DaoRu/nan/nanIdle')
log('DSH| nanIdle loads=%s' % mi)
abp = unreal.load_class(None, '/Game/DaoRu/Nan/ABP_Unarmed.ABP_Unarmed_C')
log('DSH| abp class=%s' % abp)
