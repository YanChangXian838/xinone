import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
male_actor = None
cap = None
light = None
for a in sub.get_all_level_actors():
    n = a.get_class().get_name()
    if n == 'SkeletalMeshActor':
        male_actor = a
    if n == 'SceneCapture2D':
        cap = a
    if n == 'PointLight':
        light = a

# 1) 展示演员恢复动画蓝图
if male_actor:
    comp = None
    for c2 in male_actor.get_components_by_class(unreal.SkeletalMeshComponent):
        comp = c2
    comp.set_editor_property('skeletal_mesh_asset', unreal.load_asset('/Game/DaoRu/model/8knan'))
    comp.set_editor_property('anim_class', unreal.load_class(None, '/Game/DaoRu/Male/ABP_Unarmed.ABP_Unarmed_C'))
    comp.set_editor_property('animation_mode', unreal.AnimationMode.ANIMATION_BLUEPRINT)
    log('DSH| actor anim mode=%s anim=%s' % (comp.get_editor_property('animation_mode'),
                                             comp.get_editor_property('anim_class')))

# 2) 灯光调低
if light:
    for lc in light.get_components_by_class(unreal.LightComponent):
        try:
            lc.set_editor_property('intensity', 300.0)
            log('DSH| light 300')
        except Exception as e:
            log('DSH| light err %s' % str(e)[:80])

# 3) 捕获相机固定曝光
if cap:
    for cc in cap.get_components_by_class(unreal.SceneCaptureComponent2D):
        pps = cc.get_editor_property('post_process_settings')
        try:
            pps.set_editor_property('auto_exposure_method', unreal.AutoExposureMethod.AEM_MANUAL)
            pps.set_editor_property('auto_exposure_bias', 10.0)
            cc.set_editor_property('post_process_settings', pps)
            log('DSH| exposure manual bias 10')
        except Exception as e:
            log('DSH| pps err %s' % str(e)[:120])

unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| saved')
