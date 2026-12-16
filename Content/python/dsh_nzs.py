import unreal

log = unreal.log
mesh = unreal.load_object(None, '/Game/DaoRu/BP_Player.Default__BP_Player_C:CharacterMesh0')
mesh.set_editor_property('relative_location', unreal.Vector(0.0, 0.0, -90.0))
bp = unreal.load_asset('/Game/DaoRu/BP_Player')
unreal.BlueprintEditorLibrary.compile_blueprint(bp)
unreal.EditorAssetLibrary.save_loaded_asset(bp, False)
log('DSH| z=-90 saved')

base = '/Game/DaoRu/Nan/ABP_Unarmed.ABP_Unarmed:AnimGraph.AnimGraphNode_StateMachine_1.Locomotion.'
states = ['Idle', 'Jump', 'Fall', 'Land', 'Walk_Run', 'WalkRun', 'InAir', 'JumpStart', 'Loop']
found = []
for si in range(0, 8):
    for st in states:
        for kind in ['AnimGraphNode_SequencePlayer', 'AnimGraphNode_BlendSpacePlayer']:
            for ni in range(0, 6):
                p = base + 'AnimStateNode_%d.%s.%s_%d' % (si, st, kind, ni)
                o = unreal.load_object(None, p)
                if o:
                    name = '?'
                    try:
                        node = o.get_editor_property('node')
                        a = node.get_editor_property('sequence') if 'Sequence' in kind else node.get_editor_property('blend_space')
                        name = a.get_name() if a else None
                    except Exception:
                        name = 'ERR'
                    found.append(p)
                    log('DSH| SM1 %s -> %s' % (p.split('Locomotion.')[1], name))
log('DSH| sm1 total %d' % len(found))
