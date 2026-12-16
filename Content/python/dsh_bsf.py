import unreal

log = unreal.log
bs = unreal.load_asset('/Game/DaoRu/Retargeted5/BS_Idle_Walk_Run')
samples = bs.get_editor_property('sample_data')
idle_bad = unreal.load_asset('/Game/DaoRu/Retargeted5/MM_Idle')
land = unreal.load_asset('/Game/DaoRu/Retargeted5/MM_Land')
changed = 0
for s in samples:
    try:
        anim = s.get_editor_property('animation')
    except Exception:
        continue
    if anim and anim.get_name() == 'MM_Idle':
        s.set_editor_property('animation', land)
        changed += 1
log('DSH| replaced %d samples' % changed)
try:
    bs.set_editor_property('sample_data', samples)
    log('DSH| sample_data written')
except Exception as e:
    log('DSH| write err %s' % str(e)[:200])
log('DSH| saved=%s' % unreal.EditorAssetLibrary.save_loaded_asset(bs, False))
