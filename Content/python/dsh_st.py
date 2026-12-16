import unreal, os, time

log = unreal.log
p = r'D:\UUUEEE\xinone\Content\Input\IMC_Default.uasset'
before = os.path.getmtime(p)
a = unreal.load_asset('/Game/Input/IMC_Default')
ok = unreal.EditorAssetLibrary.save_asset('/Game/Input/IMC_Default', only_if_is_dirty=False)
time.sleep(0.5)
after = os.path.getmtime(p)
log('DSH| save=%s mtime_changed=%s' % (ok, before != after))
