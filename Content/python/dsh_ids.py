import sys, json
sys.path.insert(0, r'C:\Users\25108\Documents\deepseek-harness\default-workspace')
import ue_mcp_client as c

c.init()
BP = 'editor_toolset.toolsets.blueprint.BlueprintTools'
G = '/Game/UI/WBP_StartMenu.WBP_StartMenu:EventGraph'


def j(r):
    t = c.text_of(r)
    try:
        return json.loads(t)
    except Exception:
        return t


ids = j(c.call(BP, 'find_node_types', {'graph': {'refPath': G}, 'type_id_filter': '', 'context_pins': []}))
ids = ids.get('returnValue', []) if isinstance(ids, dict) else []
print('total ids', len(ids))


def pick(*keywords):
    out = []
    for i in ids:
        low = i.lower()
        if all(k.lower() in low for k in keywords):
            out.append(i)
    return out


for kw in [('removefromparent',), ('setinputmodegameonly',), ('showmousecursor',), ('getowningplayer',)]:
    found = pick(*kw)
    print(kw, '->', [f.encode('unicode_escape').decode() for f in found[:6]])
