import unreal

log = unreal.log
anim = unreal.load_asset('/Game/DaoRu/Retargeted5/MM_Idle')
names = [n for n in dir(anim) if not n.startswith('_')]
keys = [n for n in names if any(k in n.lower() for k in ['data', 'track', 'scale', 'model', 'curve', 'frame', 'bone'])]
log('DSH| anim methods: %s' % keys[:40])
log('DSH| has AnimationDataController=%s' % hasattr(unreal, 'AnimationDataController'))
log('DSH| has AnimationModifier=%s' % hasattr(unreal, 'AnimationModifier'))
gl = [n for n in dir(unreal.AnimationLibrary)] if hasattr(unreal, 'AnimationLibrary') else []
log('DSH| AnimationLibrary=%s' % gl[:20])
for cand in ['AnimationDataModel', 'AnimDataModel', 'AnimSequenceBase', 'AnimationBlueprintLibrary']:
    log('DSH| %s exists=%s' % (cand, hasattr(unreal, cand)))
