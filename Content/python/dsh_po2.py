import unreal

log = unreal.log
for p in ['/Game/DaoRu/Retargeted5/MM_Idle', '/Game/DaoRu/Retargeted5/MF_Unarmed_Walk_Fwd']:
    anim = unreal.load_asset(p)
    pose = anim.get_anim_pose_at_frame(0, unreal.AnimPoseEvaluationOptions())
    log('DSH| %s bones=%d' % (p, len(pose.get_bone_names())))
    for bone in ['Hips', 'Spine', 'Head', 'LeftUpLeg']:
        try:
            t = pose.get_bone_pose(bone)
            log('DSH|   %s -> %s' % (bone, t))
        except Exception as e:
            log('DSH|   %s err %s' % (bone, str(e)[:100]))
    try:
        rel = pose.get_relative_to_ref_pose_transform('Hips', unreal.RelativeTransformSpace.RTS_LOCAL)
        log('DSH|   hips rel-to-ref=%s' % rel)
    except Exception as e:
        log('DSH|   rel err %s' % str(e)[:100])
