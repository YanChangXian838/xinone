import unreal, json, os
from PIL import Image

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
if src and os.path.exists(src):
    im = Image.open(src)
    log('DSH| size=%s' % (im.size,))
