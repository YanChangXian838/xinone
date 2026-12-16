import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
cap = None
for a in sub.get_all_level_actors():
    if a.get_class().get_name() == 'SceneCapture2D':
        cap = a
cc = None
for comp in cap.get_components_by_class(unreal.SceneCaptureComponent2D):
    cc = comp
log('DSH| mode before=%s' % cc.get_editor_property('primitive_render_mode'))
try:
    cc.set_editor_property('primitive_render_mode', unreal.SceneCapturePrimitiveRenderMode.PRM_RENDER_SCENE_PRIMITIVES)
    log('DSH| mode after=%s' % cc.get_editor_property('primitive_render_mode'))
except Exception as e:
    log('DSH| err %s' % str(e)[:150])
