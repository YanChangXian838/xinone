import unreal

log = unreal.log
for p in ['/Game/DaoRu/Retargeted5/MM_Idle', '/Game/DaoRu/Retargeted5/MF_Unarmed_Walk_Fwd']:
    anim = unreal.load_asset(p)
    pose = anim.get_anim_pose_at_frame(0, unreal.AnimPoseEvaluationOptions())
    log('DSH| %s pose=%s type=%s' % (p, pose, type(pose)))
    meths = [n for n in dir(pose) if not n.startswith('_')]
    log('DSH|   methods=%s' % meths[:25])
    for bone in ['Hips', 'Spine', 'Head', 'LeftUpLeg']:
        try:
            t = pose.get_bone_transform(bone, unreal.RelativeTransformSpace.RTS_LOCAL)
            log('DSH|   %s scale=%s trans=%s' % (bone, t.scale3d, t.translation))
        except Exception as e:
            log('DSH|   %s err %s' % (bone, str(e)[:80]))

