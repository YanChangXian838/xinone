import unreal, json, os, shutil

log = unreal.log
data = unreal.EditorAssetLibrary.find_asset_data('/Game/UI/fanhui')
tag = data.get_tag_value('AssetImportData')
src = None
try:
    info = json.loads(tag)
    src = info[0]['RelativeFilename']
except Exception as e:
    log('DSH| parse err %s' % str(e)[:120])
log('DSH| src=%s' % src)
dst = r'C:\Users\25108\Documents\deepseek-harness\default-workspace\fanhui_src.png'
try:
    shutil.copy2(src, dst)
    log('DSH| copied %d bytes' % os.path.getsize(dst))
except Exception as e:
    log('DSH| copy err %s' % str(e)[:150])
