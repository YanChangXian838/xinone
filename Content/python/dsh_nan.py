import unreal, math

log = unreal.log
anim = unreal.load_asset('/Game/DaoRu/Retargeted5/MM_Idle')
names = anim.get_anim_pose_at_frame(0.0, unreal.AnimPoseEvaluationOptions()).get_bone_names()
log('DSH| bones=%d' % len(names))
for f in [0.0, 60.0, 120.0, 180.0, 226.0]:
    pose = anim.get_anim_pose_at_frame(f, unreal.AnimPoseEvaluationOptions())
    bad = []
    for b in names:
        t = pose.get_bone_pose(b)
        vals = [t.translation.x, t.translation.y, t.translation.z,
                t.scale3d.x, t.scale3d.y, t.scale3d.z,
                t.rotation.x, t.rotation.y, t.rotation.z, t.rotation.w]
        if any((v != v) or (abs(v) > 1e6) for v in vals):
            bad.append(b)
    log('DSH| frame %.0f bad bones=%d %s' % (f, len(bad), bad[:8]))
