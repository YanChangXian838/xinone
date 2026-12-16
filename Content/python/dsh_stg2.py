import unreal

log = unreal.log
rt = unreal.load_asset('/Game/UI/RT_CharPreview')
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
actors = sub.get_all_level_actors()
cap = None
male_actor = None
for a in actors:
    n = a.get_class().get_name()
    if n == 'SceneCapture2D':
        cap = a
    if n == 'SkeletalMeshActor':
        male_actor = a
log('DSH| cap=%s male=%s' % (cap, male_actor))

cc = None
for comp in cap.get_components_by_class(unreal.SceneCaptureComponent2D):
    cc = comp
log('DSH| cc=%s' % cc)
if cc:
    cc.set_editor_property('texture_target', rt)
    cc.set_editor_property('fov_angle', 40.0)
    for src_name in ['SCS_FINAL_COLOR_LDR', 'SCS_FINAL_COLOR_HDR']:
        try:
            cc.set_editor_property('capture_source', getattr(unreal.SceneCaptureSource, src_name))
            log('DSH| src=%s' % src_name)
            break
        except Exception as e:
            log('DSH| src %s err %s' % (src_name, str(e)[:80]))
    try:
        cc.set_editor_property('primitive_render_mode', unreal.SceneCapturePrimitiveRenderMode.PRM_USE_SHOW_ONLY_LIST)
        log('DSH| mode set')
    except Exception as e:
        log('DSH| mode err %s' % str(e)[:100])
    try:
        cc.set_editor_property('show_only_actors', [male_actor])
        log('DSH| show only set')
    except Exception as e:
        log('DSH| showonly err %s' % str(e)[:100])
    log('DSH| rt=%s fov=%s' % (cc.get_editor_property('texture_target'), cc.get_editor_property('fov_angle')))
