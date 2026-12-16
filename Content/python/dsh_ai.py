import unreal, json

log = unreal.log

# 1) 男 ABP 的 Idle 换成真正的待机动画（循环播放）
bp = '/Game/DaoRu/Male/ABP_Unarmed.ABP_Unarmed'
node = bp + ':AnimGraph.AnimGraphNode_StateMachine_0.Locomotion.AnimStateNode_1.Idle.AnimGraphNode_SequencePlayer_1'
seq = unreal.load_object(None, node)
if seq:
    player = seq.get_editor_property('node')
    player.set_editor_property('sequence', unreal.load_asset('/Game/DaoRu/Male/MM_Idle'))
    player.set_editor_property('play_rate', 1.0)
    player.set_editor_property('start_position', 0.0)
    player.set_editor_property('b_loop_animation', True)
    seq.set_editor_property('node', player)
    log('DSH| idle -> MM_Idle loop')
else:
    log('DSH| idle node not found')

abp = unreal.load_asset(bp)
unreal.BlueprintEditorLibrary.compile_blueprint(abp)
unreal.EditorAssetLibrary.save_loaded_asset(abp, False)

# 2) 展示演员恢复 Animbp + 关掉点光源
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for a in sub.get_all_level_actors():
    label = a.get_actor_label()
    if a.get_class().get_name() == 'SkeletalMeshActor':
        comp = None
        for c2 in a.get_components_by_class(unreal.SkeletalMeshComponent):
            comp = c2
        comp.set_editor_property('animation_mode', unreal.AnimationMode.ANIMATION_BLUEPRINT)
        comp.set_editor_property('anim_class', unreal.load_class(None, '/Game/DaoRu/Male/ABP_Unarmed.ABP_Unarmed_C'))
        log('DSH| stage anim mode=%s' % comp.get_editor_property('animation_mode'))
    if label == 'PreviewLight':
        light = None
        for c3 in a.get_components_by_class(unreal.LightComponent):
            light = c3
        try:
            light.set_editor_property('intensity', 150.0)
            log('DSH| light intensity 150')
        except Exception as e:
            log('DSH| light err %s' % str(e)[:100])
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| done')
