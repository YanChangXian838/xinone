import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for a in sub.get_all_level_actors():
    if a.get_class().get_name() == 'SkeletalMeshActor':
        for comp in a.get_components_by_class(unreal.SkeletalMeshComponent):
            comp.set_editor_property('animation_mode', unreal.AnimationMode.ANIMATION_SINGLE_NODE)
            comp.set_editor_property('anim_class', None)
            log('DSH| actor anim mode=%s (T-pose)' % comp.get_editor_property('animation_mode'))

img = unreal.load_object(None, '/Game/UI/WBP_SelectChar.WBP_SelectChar:WidgetTree.Image_5')
try:
    img.set_editor_property('b_is_variable', True)
    log('DSH| image is variable=%s' % img.get_editor_property('b_is_variable'))
except Exception as e:
    log('DSH| var err %s' % str(e)[:120])

wbp = unreal.load_asset('/Game/UI/WBP_SelectChar')
unreal.BlueprintEditorLibrary.compile_blueprint(wbp)
unreal.EditorAssetLibrary.save_loaded_asset(wbp, False)
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| saved')
