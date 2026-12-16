import unreal

log = unreal.log

rt = unreal.load_asset('/Game/UI/RT_CharPreview')
rt.set_editor_property('size_x', 1024)
rt.set_editor_property('size_y', 1024)
unreal.EditorAssetLibrary.save_loaded_asset(rt, False)
log('DSH| rt size %s x %s' % (rt.get_editor_property('size_x'), rt.get_editor_property('size_y')))

sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
stage = unreal.Vector(5000.0, 5000.0, 3000.0)

# 1) 男模型展示演员
male = unreal.load_asset('/Game/DaoRu/model/8knan')
male_abp = unreal.load_class(None, '/Game/DaoRu/Male/ABP_Unarmed.ABP_Unarmed_C')
actor = sub.spawn_actor_from_class(unreal.SkeletalMeshActor, unreal.Vector(5000.0, 5000.0, 3087.5), unreal.Rotator(0.0, 90.0, 0.0))
log('DSH| actor=%s' % actor)
try:
    actor.set_actor_label('BP_CharPreview_Male')
except Exception as e:
    log('DSH| label err %s' % str(e)[:80])
comp = actor.get_editor_property('skeletal_mesh_component')
comp.set_editor_property('skeletal_mesh_asset', male)
comp.set_editor_property('anim_class', male_abp)
comp.set_editor_property('animation_mode', unreal.AnimationMode.ANIMATION_BLUEPRINT)
log('DSH| mesh set on actor')

# 2) 捕获摄像机
cap = sub.spawn_actor_from_class(unreal.SceneCapture2D, unreal.Vector(5000.0, 5250.0, 3095.0), unreal.Rotator(0.0, -90.0, 0.0))
log('DSH| capture=%s' % cap)
try:
    cap.set_actor_label('BP_CharPreview_Capture')
except Exception:
    pass
cc = cap.get_editor_property('capture_component_2d')
cc.set_editor_property('texture_target', rt)
cc.set_editor_property('fov_angle', 40.0)
try:
    cc.set_editor_property('capture_source', unreal.SceneCaptureSource.SCS_FINAL_COLOR_LDR)
except Exception as e:
    log('DSH| src err %s' % str(e)[:100])
try:
    cc.set_editor_property('primitive_render_mode', unreal.SceneCapturePrimitiveRenderMode.PRM_USE_SHOW_ONLY_LIST)
    cc.set_editor_property('show_only_actors', [actor])
    log('DSH| show only actor')
except Exception as e:
    log('DSH| showonly err %s' % str(e)[:120])
log('DSH| done')
