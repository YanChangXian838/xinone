import unreal

log = unreal.log
for bp in ['/Game/DaoRu/BP_Player.Default__BP_Player_C', '/Game/DaoRu/BP_Player_Nan.Default__BP_Player_Nan_C']:
    m = unreal.load_object(None, bp + ':CharacterMesh0')
    log('DSH| %s mesh=%s loc=%s rot=%s scale=%s' % (bp.split('.')[-1], m.get_editor_property('skeletal_mesh_asset'),
                                                    m.get_editor_property('relative_location'),
                                                    m.get_editor_property('relative_rotation'),
                                                    m.get_editor_property('relative_scale3d')))
