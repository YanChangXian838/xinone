import unreal

log = unreal.log
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
actors = {a.get_actor_label(): a for a in sub.get_all_level_actors()}
for label, z in [('BP_CharPreview_Male', 3087.5), ('PreviewFemale', 3000.0)]:
    a = actors.get(label)
    if a:
        for comp in a.get_components_by_class(unreal.SkeletalMeshComponent):
            loc = comp.get_editor_property('relative_location')
            comp.set_editor_property('relative_location', unreal.Vector(loc.x, loc.y, z))
            log('DSH| %s mesh z=%.1f' % (label, z))
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
log('DSH| saved')
