import unreal

log = unreal.log


def mat(t):
    return t


def compose(chain, pose):
    """chain: list of bone names from root; returns world (hips-space) transform of the last bone."""
    acc = None
    for b in chain:
        t = pose.get_bone_pose(b)
        tr = unreal.MathLibrary.make_transform_from_rotation_translation_scale(t.rotation, t.translation, t.scale3d) if hasattr(unreal.MathLibrary, 'make_transform_from_rotation_translation_scale') else None
        if tr is None:
            # 手工构造
            tr = unreal.Transform()
            tr.set_editor_property('translation', t.translation)
            tr.set_editor_property('rotation', t.rotation)
            tr.set_editor_property('scale3d', t.scale3d)
        if acc is None:
            acc = tr
        else:
            acc = unreal.MathLibrary.compose_transforms(acc, tr)
    return acc


def foot_z(path, frame):
    anim = unreal.load_asset(path)
    pose = anim.get_anim_pose_at_frame(float(frame), unreal.AnimPoseEvaluationOptions())
    hips = pose.get_bone_pose('Hips')
    left = compose(['Hips', 'LeftUpLeg', 'LeftLeg', 'LeftFoot'], pose)
    right = compose(['Hips', 'RightUpLeg', 'RightLeg', 'RightFoot'], pose)
    return hips.translation.z, left.translation.z, right.translation.z


for name in ['Final4/MF_Unarmed_Walk_Fwd', 'Final4/MM_Land', 'Final4/MM_Idle']:
    for f in [0, 8, 15, 22]:
        try:
            h, l, r = foot_z('/Game/DaoRu/' + name, f)
            log('DSH| %s f%d hipsZ=%.2f Lfoot=%.2f Rfoot=%.2f' % (name, f, h, l, r))
        except Exception as e:
            log('DSH| %s f%d err %s' % (name, f, str(e)[:80]))
            break
