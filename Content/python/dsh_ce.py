import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
cap = None
male = None
for a in sub.get_all_level_actors():
    n = a.get_class().get_name()
    if n == 'SceneCapture2D':
        cap = a
    if n == 'SkeletalMeshActor':
        male = a

# 1) 关闭自动曝光
cc = None
for comp in cap.get_components_by_class(unreal.SceneCaptureComponent2D):
    cc = comp
pps = cc.get_editor_property('post_process_settings')
try:
    pps.set_editor_property('auto_exposure_method', unreal.AutoExposureMethod.AEM_MANUAL)
    log('DSH| auto exposure manual')
except Exception as e:
    log('DSH| exposure err %s' % str(e)[:120])
try:
    pps.set_editor_property('auto_exposure_bias', 11.0)
except Exception:
    pass
cc.set_editor_property('post_process_settings', pps)
log('DSH| pps applied')

# 2) 骨架网格改成单节点动画（避开 AnimBP）
comp = None
for c2 in male.get_components_by_class(unreal.SkeletalMeshComponent):
    comp = c2
try:
    comp.set_editor_property('animation_mode', unreal.AnimationMode.ANIMATION_SINGLE_NODE)
    single = comp.get_editor_property('animation_data')
    node = single.get_editor_property('anim_to_play')
    node.set_editor_property('anim_sequence', unreal.load_asset('/Game/DaoRu/Male/MM_Idle'))
    single.set_editor_property('anim_to_play', node)
    comp.set_editor_property('animation_data', single)
    log('DSH| single node anim=%s mode=%s' % (comp.get_editor_property('animation_data').get_editor_property('anim_to_play').get_editor_property('anim_sequence'),
                                              comp.get_editor_property('animation_mode')))
except Exception as e:
    log('DSH| anim err %s' % str(e)[:200])

unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| saved')
