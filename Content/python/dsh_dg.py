import unreal

log = unreal.log
les = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
log('DSH| world=%s' % unreal.EditorLevelLibrary.get_editor_world() if hasattr(unreal, 'EditorLevelLibrary') else 'n/a')
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
actors = sub.get_all_level_actors()
log('DSH| total actors=%d' % len(actors))
for a in actors:
    loc = a.get_actor_location()
    try:
        label = a.get_actor_label()
    except Exception:
        label = '?'
    if 'Preview' in str(label) or a.get_class().get_name() in ('SceneCapture2D', 'SkeletalMeshActor') or str(a.get_class().get_name()).startswith('BP_PreviewChar'):
        log('DSH| found: %s | %s | (%.0f, %.0f, %.0f)' % (a.get_class().get_name(), label, loc.x, loc.y, loc.z))
        if str(a.get_class().get_name()).startswith('BP_PreviewChar'):
            m = a.get_editor_property('Mesh')
            log('DSH|    mesh=%s anim=%s loc=%s scale=%s' % (m.get_editor_property('skeletal_mesh_asset'),
                                                             m.get_editor_property('anim_class'),
                                                             m.get_editor_property('relative_location'),
                                                             m.get_editor_property('relative_scale3d')))
            ai = m.get_anim_instance()
            log('DSH|    animInstance=%s' % ai)
